#!/usr/bin/env python3
"""推公開格式 lint：規則集必須來自剛 sync 回來的 SCHEMA.md，禁止寫死舊規則。

用法:
  lint_notes.py --schema <sync後SCHEMA.md路徑> <目錄或檔案...>
  lint_notes.py --rules <由SCHEMA抽出的規則JSON> <目錄或檔案...>

順序（不可顛倒）: 先 sync fork 讀回 head 與版本 -> 從該版 SCHEMA.md 現抽規則
-> 才逐篇 lint + 推前自驗 L2。未給 --schema/--rules、SCHEMA 版本讀不到、或規則抽取失敗:
印警告、exit 2 擋下，絕不用寫死舊詞彙放行（PR #9 用舊格式推公開的教訓）。
推前自驗 L2 (2026-12-17 使用者硬門檻): 串接 knowledge_quality_gate 的
self_check_l2 同一檢查 (strict), 七類全部 FAIL 擋下 (F2來源數/status-quality
一致/FB個人連結/prep佇列用語/independent同機構/fact_level最弱主張/claim措辭
+ 缺 quality/claim 表), 粉專/社團回訪連結 WARN 登記。自驗模組缺失 exit 2
擋下不放行。自驗未過禁止 push, 無 --no-self-check 繞道。
報告開頭印所用 SCHEMA 版本與來源路徑。任一 FAIL exit 1。"""
import argparse, datetime, importlib.util, json, pathlib, re, sys
from pathlib import Path

def _load_self_check():
    """共用 knowledge_quality_gate/scripts/self_check_l2.py; 缺失回 None (擋下)。"""
    p = Path(__file__).resolve().parents[2] / "knowledge_quality_gate" / "scripts" / "self_check_l2.py"
    if not p.exists():
        return None
    spec = importlib.util.spec_from_file_location("self_check_l2", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

SELF_CHECK = _load_self_check()

# reviewed.by 口徑（2026-12-17 PR #30 定案，與 knowledge_quality_gate 同步）:
# 合格二選一 (a) 交叉查核寫明哪幾家（列家名）；(b) 編譯者簽核（誰+日期+
# 開原文/編譯查核），不要求家數，家數查不到不編造。舊泛稱 = WARN 待補記不擋。
HOUSES = ("Claude", "ChatGPT", "Gemini", "Grok", "Perplexity")
def classify_reviewed(by, at=""):
    by = (by or "").strip()
    named = [h for h in HOUSES if h in by]
    if named and re.search(r"交叉|查核|核對", by):
        return "ok-a", f"(a) 交叉查核寫明 {len(named)} 家: {'、'.join(named)}"
    who = re.search(r"阿文|麻糬|使用者|YEN|Muse", by)
    date = re.search(r"\d{4}-\d{2}-\d{2}", by) or re.search(r"\d{4}-\d{2}-\d{2}", at or "")
    act = re.search(r"開原文|編譯查核|原文查核|開原文核對", by)
    if who and date and act:
        return "ok-b", f"(b) 編譯者簽核: {who.group(0)} {date.group(0)} {act.group(0)}"
    return "warn", "reviewed.by 未符 (a) 寫明哪幾家 / (b) 誰+日期+開原文或編譯查核，列 WARN 待補記（不擋，家數查不到不編造）"

def extract_rules_from_schema(text, source):
    """從 SCHEMA.md 現抽規則；抽不到關鍵項回傳 None（擋下，不 fallback 放行）。"""
    # 版本：檔頭「再修訂（vX.Y.Z）」取最後一個；無則取全文最大版本號
    vers = re.findall(r"v(\d+)\.(\d+)\.(\d+)", text[:2000])
    if not vers:
        return None, "SCHEMA 版本讀不到"
    version = "v" + ".".join(max(vers, key=lambda t: tuple(map(int, t))))
    # categories 受控詞彙：categories 詞彙表段落表格中的反引號詞
    sec = re.search(r"## categories 受控詞彙表.*?\n(.*?)(?=\n## )", text, re.S)
    if not sec:
        return None, "SCHEMA 無 categories 受控詞彙表段落"
    cats = sorted(set(re.findall(r"`([a-z0-9][a-z0-9-]*)`", sec.group(1))))
    if len(cats) < 5:
        return None, f"categories 詞彙抽取異常（只抽到 {cats}）"
    # frontmatter 必填：frontmatter 最小集 yaml 範例的頂層欄位（stale_after 為選填，排除）
    fm_sec = re.search(r"## 每頁 frontmatter 最小集.*?```yaml\n---\n(.*?)---\n```", text, re.S)
    if not fm_sec:
        return None, "SCHEMA 無 frontmatter 最小集範例"
    required = [k for k in re.findall(r"^([a-z_]+):", fm_sec.group(1), re.M)
                if k != "stale_after"]
    # sources 物件欄位：範例 sources 底下的子欄位
    src_fields = re.findall(r"^(?:    |  - )([a-z_]+):", fm_sec.group(1), re.M)
    if not required or not src_fields:
        return None, "frontmatter/sources 欄位抽取失敗"
    # 出處與回訪段名、遮名規則存在性
    if "出處與回訪" not in text:
        return None, "SCHEMA 無出處與回訪要求"
    return {
        "schema_version": version, "source": source,
        "categories": cats, "required_fields": required,
        "source_fields": src_fields, "provenance_section": "出處與回訪",
    }, None

def load_rules(args):
    if args.schema:
        p = pathlib.Path(args.schema)
        if not p.exists():
            return None, f"--schema 檔案不存在: {p}（未 sync 或路徑錯，擋下）"
        return extract_rules_from_schema(p.read_text(encoding="utf-8"), str(p))
    if args.rules:
        p = pathlib.Path(args.rules)
        if not p.exists():
            return None, f"--rules 檔案不存在: {p}（擋下）"
        try:
            r = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            return None, f"--rules JSON 解析失敗: {e}（擋下）"
        for k in ("schema_version", "source", "categories", "required_fields", "source_fields"):
            if not r.get(k):
                return None, f"--rules 缺 {k}（版本/來源不明，擋下不用舊規則）"
        r.setdefault("provenance_section", "出處與回訪")
        return r, None
    return None, "未給 --schema/--rules：禁止用寫死舊規則 lint，先 sync fork 再抽規則（擋下）"

# --- wikilink 解析檢查（2026-12-17 使用者規則：雙向連結須真的連到檔案位置）---
# Obsidian 解析順序：路徑 > 唯一檔名(stem) > frontmatter aliases。title 不參與解析。
# 斷鏈/同名歧義/自連 = FAIL；解析到但目標無反向連結 = WARN（反向須改目標檔，
# 列批次清單、簽核 publishable 前清零，不擋單篇 staging）；alias-only 或裸 stem
# 解析 = WARN（新寫/改寫連結一律路徑式 [[notes/.../slug|顯示名]]）。
def _aliases_of(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m: return []
    fm = m.group(1)
    am = re.search(r"^aliases:\s*\[(.*?)\]\s*$", fm, re.M)
    if am:
        return [a.strip().strip("'\"") for a in am.group(1).split(",") if a.strip()]
    am = re.search(r"^aliases:\s*\n((?:\s+-\s+.+\n?)+)", fm, re.M)
    if am:
        return [re.sub(r"^\s+-\s+", "", l).strip().strip("'\"") for l in am.group(1).splitlines() if l.strip()]
    return []

def build_link_index(repo_root, overlay_files=()):
    """掃 repo_root 全部 .md 建索引；overlay_files 為 staging 檔，
    以其路徑中 notes/ 起的相對路徑覆蓋同位置舊檔（staging 版為準）。"""
    root = Path(repo_root)
    files = {}  # relpath(no .md) -> {path, text, links}
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root).with_suffix("").as_posix()
        files[rel] = {"path": str(p), "text": p.read_text(encoding="utf-8", errors="replace")}
    for p in overlay_files:
        pp = Path(p); parts = pp.parts
        rel = None
        seg = next((x for x in ("notes", "guides") if x in parts), None)
        if seg:
            rel = Path(*parts[parts.index(seg):]).with_suffix("").as_posix()
        else:
            rel = pp.with_suffix("").name
        files[rel] = {"path": str(pp), "text": pp.read_text(encoding="utf-8", errors="replace")}
    for rel, f in files.items():
        f["stem"] = Path(rel).name
        f["aliases"] = _aliases_of(f["text"])
        f["links"] = [t.split("|")[0].split("#")[0].strip()
                      for t in re.findall(r"\[\[([^\]]+)\]\]", f["text"])]
    return files

def _resolve(target, files):
    """回 (狀態, [relpath...], 方式)；狀態 ok/unresolved/ambiguous。"""
    t = target.strip().removesuffix(".md")
    if "/" in t:
        hits = [r for r in files if r == t or r.endswith("/" + t)]
        return ("ok" if len(hits) == 1 else "ambiguous" if hits else "unresolved"), hits, "path"
    hits = [r for r, f in files.items() if f["stem"] == t]
    if hits:
        return ("ok" if len(hits) == 1 else "ambiguous"), hits, "stem"
    hits = [r for r, f in files.items() if t in f["aliases"]]
    if hits:
        return ("ok" if len(hits) == 1 else "ambiguous"), hits, "alias"
    return "unresolved", [], None

def check_wikilinks(source_rel, files):
    """檢查 source_rel 一篇的全部 wikilink，回 (fails, warns)。"""
    fails, warns = [], []
    src = files.get(source_rel)
    if src is None:
        return [f"wikilink 檢查: 來源檔不在 repo 索引 ({source_rel})"], warns
    seen = set()
    for target in src["links"]:
        if target in seen: continue
        seen.add(target)
        status, hits, how = _resolve(target, files)
        if status == "unresolved":
            fails.append(f"wikilink 斷鏈 [[{target}]]: repo 內無此路徑/檔名/alias，只寫名稱不算連到檔案位置")
            continue
        if status == "ambiguous":
            fails.append(f"wikilink 歧義 [[{target}]]: 同名多檔 {hits}，須改路徑式連結")
            continue
        dest = hits[0]
        if dest == source_rel:
            fails.append(f"wikilink 自連 [[{target}]]")
            continue
        if how == "alias":
            warns.append(f"wikilink [[{target}]] 只靠 alias 解析到 {dest}.md，alias 可被改掉，改路徑式 [[{dest}|{target}]]")
        elif how == "stem":
            warns.append(f"wikilink [[{target}]] 裸檔名解析到 {dest}.md，新寫/改寫連結改路徑式 [[{dest}|顯示名]]")
        back = any(_resolve(l, files)[1] == [source_rel] for l in files[dest]["links"])
        if not back:
            warns.append(f"wikilink 單向 [[{target}]] -> {dest}.md 無反向連結回 {source_rel}.md，列批次清單補反向（簽核 publishable 前清零）")
    return fails, warns

def source_rel_of(path, files):
    parts = Path(path).parts
    seg = next((x for x in ("notes", "guides") if x in parts), None)
    if seg:
        rel = Path(*parts[parts.index(seg):]).with_suffix("").as_posix()
        if rel in files: return rel
    stem = Path(path).stem
    hits = [r for r, f in files.items() if f["stem"] == stem]
    return hits[0] if len(hits) == 1 else None

def lint(path, rules, link_files=None):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    errs, warns = [], []
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return [f"{path}: 無 frontmatter"], warns
    fm, body = m.group(1), m.group(2)
    for k in rules["required_fields"]:
        if not re.search(rf"^{k}:", fm, re.M):
            errs.append(f"{path}: frontmatter 缺 {k}")
    cm = re.search(r"^categories:\s*\[(.*?)\]", fm, re.M)
    if cm:
        cats = [c.strip().strip("'\"") for c in cm.group(1).split(",") if c.strip()]
        bad = [c for c in cats if c not in rules["categories"]]
        if bad: errs.append(f"{path}: categories 非受控詞彙 {bad}（依 {rules['schema_version']} 詞彙表）")
        if not cats: errs.append(f"{path}: categories 空")
    src_block = re.search(r"^sources:\n((?:[ \t]+.*\n?)+)", fm, re.M)
    if src_block:
        for e in re.split(r"\n\s*-\s+", "\n" + src_block.group(1)):
            if "url:" not in e: continue
            for field in rules["source_fields"]:
                if f"{field}:" not in e:
                    errs.append(f"{path}: sources 一筆缺 {field} -> {e.strip()[:60]}")
    elif re.search(r"^sources:\s*\[\]", fm, re.M):
        errs.append(f"{path}: sources 空 []")
    rm = re.search(r"reviewed:\s*\n\s+by:\s*(.+)", fm)
    if rm:
        at_m = re.search(r"reviewed:\s*\n(?:\s+.+\n)*?\s+at:\s*(.+)", fm)
        status, note = classify_reviewed(rm.group(1), at_m.group(1) if at_m else "")
        if status == "warn":
            warns.append(f"{path}: {note}: {rm.group(1)[:50]}")
    # SCHEMA v2.8.9: L1/publishable:false => status draft; active only publishable
    _pub = re.search(r"publishable:\s*(true|false)", fm)
    _st = re.search(r"^status:\s*(\S+)\s*$", fm, re.M)
    if _pub and _pub.group(1) == "true":
        if not _st or _st.group(1) != "active":
            errs.append(f"{path}: publishable true 但 status 非 active")
    elif not _st or _st.group(1) not in ("draft", "active"):
        errs.append(f"{path}: status 非 draft/active")
    um = re.search(r"^updated:\s*(\d{4}-\d{2}-\d{2})", fm, re.M)
    if um and um.group(1) != datetime.date.today().isoformat():
        warns.append(f"{path}: updated {um.group(1)} 非當日")
    sec_name = rules["provenance_section"]
    if f"## {sec_name}" not in body:
        errs.append(f"{path}: 正文缺「{sec_name}」段")
    else:
        sec = body.split(f"## {sec_name}", 1)[1]
        if "http" not in sec and "連結見 sources" not in sec:
            errs.append(f"{path}: {sec_name}段無連結")
        elif "http" not in sec:
            warns.append(f"{path}: {sec_name}段只寫連結見 sources，建議補作者頁/來源頁連結")
    # 推前自驗 L2 (strict, 與 validate_quality --self-check-l2 同一檢查):
    # 七類 FAIL 擋推, 粉專/社團回訪 WARN 登記。模組缺失在 main 擋下。
    if SELF_CHECK is not None:
        sc_fails, sc_warns, _ = SELF_CHECK.check_text(text, strict=True, filename=str(path))
        errs += [f"{path}: {x}" for x in sc_fails]
        warns += [f"{path}: {x}" for x in sc_warns]
    if f"[[{pathlib.Path(path).stem}]]" in body:
        errs.append(f"{path}: wikilink 自連")
    # wikilink 真解析 (2026-12-17 使用者規則, 與 knowledge_quality_gate 同一檢查)
    if link_files is not None:
        rel = source_rel_of(path, link_files)
        if rel is None:
            errs.append(f"{path}: wikilink 檢查定位不到本篇 (路徑/stem 對不上 repo 索引)")
        else:
            lf, lw = check_wikilinks(rel, link_files)
            errs += [f"{path}: {x}" for x in lf]
            warns += [f"{path}: {x}" for x in lw]
    elif "[[" in body:
        warns.append(f"{path}: wikilinks 未驗證解析 (未給 --repo-root), 只寫檔名不算連到檔案位置, 推公開前必帶 repo 索引重跑")
    return errs, warns

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schema", help="剛 sync 回來的 SCHEMA.md 路徑")
    ap.add_argument("--rules", help="由 SCHEMA 抽出的規則 JSON（含 schema_version/source）")
    ap.add_argument("--repo-root", help="sync 後公開 repo 本地根目錄: 驗證 wikilink 解析/反向連結")
    ap.add_argument("--git-repo", help="git 歷史信箱檢查: 作者/提交者非 noreply 只印短碼不印信箱; 歷史已接受 WARN, --git-email-since 後新 commit FAIL")
    ap.add_argument("--git-email-since", default="2026-12-18", help="此日(含)後新 commit 信箱非 noreply FAIL (止血線)")
    ap.add_argument("targets", nargs="+")
    args = ap.parse_args()
    if SELF_CHECK is None:
        print("警告: 推前自驗模組 knowledge_quality_gate/scripts/self_check_l2.py 缺失（擋下，不 lint、不推）")
        return 2
    rules, err = load_rules(args)
    if err:
        print(f"警告: {err}"); print("SCHEMA 版本: 不明（擋下，不 lint、不推）")
        return 2
    print(f"SCHEMA 版本: {rules['schema_version']}（來源: {rules['source']}）")
    print(f"規則集: categories {len(rules['categories'])} 詞、frontmatter 必填 {rules['required_fields']}、sources 欄位 {rules['source_fields']}")
    targets = []
    for a in args.targets:
        p = pathlib.Path(a)
        targets += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    all_errs, all_warns = [], []
    if args.git_repo:
        import subprocess
        out = subprocess.run(["git", "-C", args.git_repo, "log", "--format=%h%x09%ad%x09%ae%x09%ce", "--date=short"],
                             capture_output=True, text=True)
        if out.returncode != 0:
            print("警告: git 歷史讀不到 (擋下)"); return 2
        hist = new_bad = 0
        for line in out.stdout.splitlines():
            parts = line.split("\t")
            if len(parts) < 4: continue
            h, date, ae, ce = parts[:4]
            bad = [e for e in (ae, ce) if e and not e.endswith("@users.noreply.github.com")]
            if bad:
                if date >= args.git_email_since:
                    new_bad += 1; all_errs.append(f"git信箱 {h} ({date}) 作者/提交者非 noreply, 止血線後新 commit 禁止 (只印短碼)")
                else:
                    hist += 1
        if hist:
            all_warns.append(f"git信箱歷史 {hist} 筆非 noreply (使用者拍板接受+往後止血, 不印信箱)")
        print(f"git 信箱檢查: 歷史非 noreply {hist} 筆 (接受), {args.git_email_since} 後新違規 {new_bad} 筆")
    link_files = build_link_index(args.repo_root, targets) if args.repo_root else None
    if link_files is not None:
        print(f"wikilink 索引: {args.repo_root} 共 {len(link_files)} 檔")
    for t in targets:
        e, w = lint(t, rules, link_files); all_errs += e; all_warns += w
    for w in all_warns: print("WARN", w)
    for e in all_errs: print("FAIL", e)
    print(f"檢查 {len(targets)} 篇: FAIL {len(all_errs)}, WARN {len(all_warns)}")
    if all_errs:
        print("自驗未過: 禁止 push, 先修 FAIL 再重跑 lint+自驗")
    return 1 if all_errs else 0

if __name__ == "__main__":
    sys.exit(main())
