#!/usr/bin/env python3
"""麻糬版 knowledge_quality_gate 機械檢查。

用法:
  validate_quality.py --schema <剛 sync 的 SCHEMA.md> <檔案或目錄...>
  validate_quality.py --schema <SCHEMA.md> --json <檔案...>
  validate_quality.py --schema <SCHEMA.md> --warn-only <目錄>
  validate_quality.py --schema <SCHEMA.md> --repo-root <sync後repo根目錄> <檔案...>
    (--repo-root: wikilink 斷鏈/歧義/自連 FAIL, 單向/alias-only/裸檔名 WARN)

規則不寫死: SCHEMA 版本、品質關鍵詞 (L0/L1/L2, F1-F4/FU, 硬門檻,
done/publishable) 與形式門檻 (主文 L2 候選字數/不及格字數/sources
下限與建議筆數) 一律從 --schema 傳入的檔案現抽; 抽不到或未帶
--schema 一律 exit 2 擋下, 不用寫死值或舊標準放行。
推前自驗 L2 (2026-12-17 使用者硬門檻): self_check_l2 七類檢查
(F2來源數/status-quality一致/FB個人連結/prep佇列用語/independent同機構/
fact_level最弱主張/claim措辭) 全部 FAIL 擋下, 預設即跑; --self-check-l2
另加完整性 (缺 quality 標示/claim 表 FAIL) 並給「形式 L2 候選」判定。
粉專/社團回訪連結 WARN 登記不擋。形式全過 != publishable:
內容深度/矛盾裁決/人工交叉簽仍須交叉簽, 敏感篇使用者親簽。
exit: 0 無 FAIL / 1 有 FAIL (自驗未過禁止 push) / 2 用法或 SCHEMA 錯誤。
"""
import argparse, json, re, sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import self_check_l2

FB_DOMAINS = {"facebook.com", "www.facebook.com", "m.facebook.com"}
INST_HINT = re.compile(r"\.(gov|edu|org\.tw|ac\.|sinica|museum|archive|library)", re.I)

def parse_schema(path):
    text = Path(path).read_text(encoding="utf-8")
    versions = re.findall(r"v(\d+\.\d+\.\d+)", text)
    if not versions:
        return None, "SCHEMA 版本讀不到"
    version = "v" + max(versions, key=lambda v: tuple(map(int, v.split("."))))
    required_terms = ["L0", "L1", "L2", "F1", "F4", "FU", "publishable"]
    missing = [t for t in required_terms if t not in text]
    if missing:
        return None, f"SCHEMA {version} 缺品質分級關鍵詞 {missing} (可能未 sync 到品質版)"
    # 形式門檻現抽 (2026-12-29 修復: 原寫死 500/1500 字與 sources 2/3 筆,
    # 與 SKILL.md「現抽 SCHEMA」承諾不符)。錨定 SCHEMA「形式下限」句型:
    # 主文…建議 ≥1,500 字才稱 L2 候選，<500 字原則不及格；
    # `sources` ≥2 筆（建議 ≥3 筆…）。任一抽不到 exit 2, 不用寫死值。
    def _num(s):
        return int(s.replace(",", ""))
    m_l2 = re.search(r"≥\s*([\d,]+)\s*字才稱\s*L2\s*候選", text)
    m_fail = re.search(r"<\s*([\d,]+)\s*字原則不及格", text)
    m_src = re.search(r"`?sources`?\s*≥\s*(\d+)\s*筆（建議\s*≥\s*(\d+)\s*筆", text)
    if not (m_l2 and m_fail and m_src):
        return None, (f"SCHEMA {version} 形式門檻抽不到 "
                      f"(L2候選字數={'有' if m_l2 else '缺'}/不及格字數={'有' if m_fail else '缺'}/"
                      f"sources下限與建議={'有' if m_src else '缺'}), 不用寫死值放行")
    thresholds = {"main_chars_l2": _num(m_l2.group(1)),
                  "main_chars_fail": _num(m_fail.group(1)),
                  "sources_min": int(m_src.group(1)),
                  "sources_recommended": int(m_src.group(2))}
    return {"version": version, "path": str(path), "thresholds": thresholds}, None

def split_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return {}, text
    fm, body = m.group(1), m.group(2)
    data = {}
    # sources 物件清單
    sources = []
    in_sources = False
    cur = None
    for line in fm.splitlines():
        if re.match(r"^sources:\s*$", line):
            in_sources = True; continue
        if in_sources:
            m2 = re.match(r"^\s+-\s+(\w+):\s*(.*)$", line)
            m3 = re.match(r"^\s+(\w+):\s*(.*)$", line)
            if m2:
                cur = {}; sources.append(cur); cur[m2.group(1)] = m2.group(2).strip(' "')
            elif m3 and cur is not None:
                cur[m3.group(1)] = m3.group(2).strip(' "')
            elif re.match(r"^\S", line):
                in_sources = False
        m4 = re.match(r"^(\w[\w-]*):\s*(.+)$", line)
        if m4 and not line.startswith(" "):
            data[m4.group(1)] = m4.group(2).strip()
    data["sources"] = sources
    # reviewed 區塊
    rm = re.search(r"^reviewed:\n((?:\s+.+\n?)+)", fm, re.M)
    data["reviewed_raw"] = rm.group(1) if rm else ""
    return data, body

def sections(body):
    parts = re.split(r"^##\s+(.+)$", body, flags=re.M)
    secs = {}
    for i in range(1, len(parts) - 1, 2):
        secs[parts[i].strip()] = parts[i + 1]
    return secs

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

# --- reviewed.by 口徑（2026-12-17 PR #30 定案，與 github_public_push_gate 同步）---
# 合格二選一: (a) 交叉查核寫明哪幾家（家名列出，不只寫家數）；
# (b) 編譯者簽核（誰 + 日期 + 開原文/編譯查核），不要求家數，家數查不到不編造。
# 舊泛稱「交叉查核並核對原始來源」等未寫明者 = WARN 待補記，不擋。
HOUSES = ("Claude", "ChatGPT", "Gemini", "Grok", "Perplexity")
def classify_reviewed(by, at=""):
    """回 (狀態, 說明): ok-a / ok-b / warn。by/at 為 reviewed 欄位原文。"""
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

def source_rel_of(path, files):
    parts = Path(path).parts
    seg = next((x for x in ("notes", "guides") if x in parts), None)
    if seg:
        rel = Path(*parts[parts.index(seg):]).with_suffix("").as_posix()
        if rel in files: return rel
    stem = Path(path).stem
    hits = [r for r, f in files.items() if f["stem"] == stem]
    return hits[0] if len(hits) == 1 else None

def check_file(path, link_files=None, self_check=False, thresholds=None):
    if thresholds is None:
        raise ValueError("thresholds 必填: 形式門檻須由 parse_schema 現抽, 不用寫死值")
    text = Path(path).read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    secs = sections(body)
    fails, warns = [], []
    sources = fm.get("sources", [])
    urls = [s.get("url", "") for s in sources if s.get("url")]
    domains = {urlparse(u).netloc.lower() for u in urls}
    non_fb = [u for u in urls if urlparse(u).netloc.lower() not in FB_DOMAINS]
    # 主文字數: 扣出處/附錄/相關/查核比對/未裁決節
    main = body
    for name, content in secs.items():
        if re.search(r"出處|附錄|相關|查核|未裁決|矛盾|留言", name):
            main = main.replace(content, "")
    main_chars = len(re.sub(r"\s|#|\[\[|\]\]|>", "", main))
    # 分級欄位
    grade = fm.get("quality", "") + fm.get("grade", "") + fm.get("level", "")
    qm = re.search(r"^quality:\s*\n((?:[ \t]+.*\n?)+)", text, re.M)  # SCHEMA v2.8.1 巢狀最小集
    if qm: grade += qm.group(1)
    if not re.search(r"L[012]", grade):
        warns.append("frontmatter 無 L 分級欄位 (quality/grade/level), 分級只在報告不在條目")
    if fm.get("status") == "active" and main_chars < thresholds["main_chars_fail"]:
        fails.append(f"status active 但主文僅 {main_chars} 字 (<{thresholds['main_chars_fail']}), L1 冒充 L2")
    elif main_chars < thresholds["main_chars_l2"]:
        warns.append(f"主文 {main_chars} 字 (<{thresholds['main_chars_l2']}), L2 候選下限未達, 須附錄豁免理由+簽核")
    # sources 硬門檻形式面
    if len(sources) < thresholds["sources_min"]:
        fails.append(f"sources {len(sources)} 筆 (<{thresholds['sources_min']}), 硬門檻2不過")
    elif len(sources) < thresholds["sources_recommended"]:
        warns.append(f"sources {len(sources)} 筆, 建議 >={thresholds['sources_recommended']}")
    if urls and not non_fb:
        fails.append("Facebook-only 來源, 硬門檻2不過 (臉書是線索非主來源)")
    if len(domains) < 2 and len(sources) >= 2:
        warns.append("sources 網域未達 2 個, 獨立性存疑")
    if non_fb and not any(INST_HINT.search(u) for u in non_fb):
        warns.append("無明顯機構/學術/原典來源網域, 人工確認至少一筆")
    for s in sources:
        for field in ("title", "url", "accessed", "type"):
            if not s.get(field):
                fails.append(f"sources 缺 {field}: {s.get('title','?')[:30]}")
        if s.get("independent") is None and "independent" not in s:
            pass  # 獨立性標記為 WARN 彙總, 見下
    if sources and not any("independent" in s for s in sources):
        warns.append("sources 無 independent 獨立性標記, 對帳時人工判定並補標")
    # 結構
    if not any("出處與回訪" in n for n in secs):
        fails.append("缺「出處與回訪」節")
    has_appendix = any(re.search(r"附錄|查核|矛盾|未裁決", n) for n in secs)
    if not has_appendix:
        fails.append("缺附錄/查核/矛盾/未裁決節, 查證型條目未完成")
    # claim 對帳表（Q2W 降噪：只認解析出的對帳表列數，不掃整列 F 字樣，
    # 降級註記/敘述中的 F2 不計列、不誤報）
    _parsed = self_check_l2.parse_claim_tables(body)  # 全表不只第一張
    claim_rows = len(_parsed) if _parsed else 0
    if claim_rows == 0:
        warns.append("無 claim 對帳表 (含 F 等級的表格列), claim 覆蓋率無法機械驗證")
    # 原創轉換形式跡象
    if not re.search(r"^\|.*\|.*\|", body, re.M) and "時間軸" not in body:
        warns.append("無表格/時間軸跡象, 原創轉換待人工確認")
    # reviewed / 簽核（PR #30 口徑: (a) 寫明哪幾家 或 (b) 誰+日期+開原文/編譯查核；
    # 舊泛稱交叉查核 = WARN 待補記不擋）
    if not fm.get("reviewed_raw"):
        fails.append("缺 reviewed 區塊")
    else:
        by_m = re.search(r"by:\s*(.+)", fm["reviewed_raw"])
        at_m = re.search(r"at:\s*(.+)", fm["reviewed_raw"])
        if not by_m or not by_m.group(1).strip():
            warns.append("reviewed.by 空, 待補記查核者（(a) 哪幾家 或 (b) 誰+日期+開原文/編譯查核）")
        else:
            status, note = classify_reviewed(by_m.group(1), at_m.group(1) if at_m else "")
            if status == "warn":
                warns.append(f"{note}: {by_m.group(1).strip()[:50]}")
    # 推前自驗 L2 七類硬門檻 (self_check_l2, 與 lint_notes 共用同一檢查):
    # 全部 FAIL 擋下; 粉專/社團回訪連結 WARN 登記。--self-check-l2 加完整性。
    sc_fails, sc_warns, sc_info = self_check_l2.check_text(text, strict=self_check, filename=str(path))
    fails += sc_fails; warns += sc_warns
    # wikilinks: 數量 + (給 --repo-root 時) 真解析到檔案位置與反向連結
    links = re.findall(r"\[\[([^\]|]+)", body)
    if len(links) < 2:
        warns.append(f"wikilinks {len(links)} 條, 實體互連不足 (只連總覽不算)")
    if link_files is not None:
        rel = source_rel_of(path, link_files)
        if rel is None:
            fails.append("wikilink 檢查: 本篇在 repo 索引中定位不到 (路徑/stem 對不上), 無法驗證雙向連結")
        else:
            lf, lw = check_wikilinks(rel, link_files)
            fails += lf; warns += lw
    elif links:
        warns.append("wikilinks 未驗證解析 (未給 --repo-root): 只寫檔名/名稱不算連到檔案位置, 送審前必帶 repo 索引重跑")
    verdict = "FAIL" if fails else ("WARN" if warns else "PASS")
    # 形式 L2 候選: validate 全過 (FAIL 0 且 WARN 0) 才算; WARN 未清只是待清。
    # 候選 != publishable, 仍須三查 + 人工交叉簽 (敏感篇使用者親簽)。
    candidate = "否 (自驗未過, 禁止 push)" if fails else (
        "待清 WARN (形式未全過)" if warns else "是 (形式 L2 候選, 非 publishable)")
    return {"file": str(path), "main_chars": main_chars, "sources": len(sources),
            "domains": sorted(domains), "claim_rows": claim_rows,
            "self_check": sc_info, "formal_l2_candidate": candidate,
            "verdict": verdict, "fails": fails, "warns": warns}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schema", required=True, help="剛 sync 的 SCHEMA.md (必填, 版本不明擋下)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--warn-only", action="store_true")
    ap.add_argument("--repo-root", help="公開 repo 本地根目錄 (sync 後): 建檔名/路徑/alias 索引驗證 wikilink 解析與反向連結")
    ap.add_argument("--self-check-l2", "--pre-push", action="store_true", dest="self_check_l2",
                    help="推前自驗 L2 (--pre-push 同義): 七類硬門檻 FAIL + 完整性 (缺 quality/claim 表 FAIL), "
                         "含 Q7 fact_level 最弱主張; 自驗未過禁止 push")
    ap.add_argument("--check-links", type=int, default=0, metavar="N",
                    help="外部連結死鏈抽查 N 條 (GET, 政府站 HEAD 誤報不用; 404 FAIL, 403/429/逾時 WARN 無法確認)")
    ap.add_argument("paths", nargs="+")
    args = ap.parse_args()
    schema, err = parse_schema(args.schema)
    if err:
        print(f"擋下: {err}", file=sys.stderr); return 2
    files = []
    for p in args.paths:
        pp = Path(p)
        files += sorted(pp.rglob("*.md")) if pp.is_dir() else [pp]
    link_files = build_link_index(args.repo_root, files) if args.repo_root else None
    if link_files is not None:
        print(f"wikilink 索引: {args.repo_root} 共 {len(link_files)} 檔")
    results = [check_file(f, link_files, self_check=args.self_check_l2,
                          thresholds=schema["thresholds"]) for f in files]
    # Q13W stale 到期懸崖: 同日到期 >=5 篇警告 (全庫層級)
    from collections import Counter
    stale_counts = Counter(r["self_check"].get("stale_after") for r in results if r["self_check"].get("stale_after"))
    q13 = [(d, c) for d, c in sorted(stale_counts.items()) if c >= 5]
    for d, c in q13:
        print(f"WARN [Q13W stale懸崖] stale_after {d} 共 {c} 篇同日到期, 分散回訪節奏")
    if args.check_links:
        import random, urllib.request, urllib.error
        urls = []
        for f in files:
            urls += re.findall(r"https?://[^\s)>\]\"']+", Path(f).read_text(encoding="utf-8", errors="replace"))
        urls = sorted(set(u.rstrip(".,;") for u in urls))
        random.Random(20261217).shuffle(urls)
        sample = urls[:args.check_links]
        dead = unknown = 0
        for u in sample:
            try:
                req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}, method="GET")
                with urllib.request.urlopen(req, timeout=10) as resp:
                    resp.read(2048)
            except urllib.error.HTTPError as e:
                if e.code in (404, 410):
                    dead += 1; print(f"FAIL [死鏈] {e.code} {u}")
                else:
                    unknown += 1; print(f"WARN [連結無法確認] {e.code} {u}")
            except Exception as e:
                unknown += 1; print(f"WARN [連結無法確認] {type(e).__name__} {u}")
        print(f"連結抽查 {len(sample)}/{len(urls)}: 死鏈 {dead}, 無法確認 {unknown} (403/429/逾時不等於死鏈)")
        if dead and not args.warn_only:
            return 1
    if args.json:
        print(json.dumps({"schema": schema, "self_check_l2": args.self_check_l2,
                          "results": results}, ensure_ascii=False, indent=1))
    else:
        print(f"SCHEMA 版本: {schema['version']} 來源: {schema['path']}")
        t = schema["thresholds"]
        print(f"形式門檻 (SCHEMA 現抽): 主文 L2 候選 >={t['main_chars_l2']} 字 / "
              f"不及格 <{t['main_chars_fail']} 字 / sources >={t['sources_min']} 筆"
              f" (建議 >={t['sources_recommended']})")
        if args.self_check_l2:
            print("推前自驗 L2: 七類硬門檻 FAIL 擋下, 自驗未過禁止 push (形式全過=形式L2候選, 非 publishable)")
        for r in results:
            print(f"\n[{r['verdict']}] {r['file']} 主文{r['main_chars']}字 sources{r['sources']} claim列{r['claim_rows']}")
            if args.self_check_l2:
                print(f"  形式L2候選: {r['formal_l2_candidate']}")
            for x in r["fails"]: print(f"  FAIL {x}")
            for x in r["warns"]: print(f"  WARN {x}")
        n_fail = sum(r["verdict"] == "FAIL" for r in results)
        print(f"\n共 {len(results)} 篇, FAIL {n_fail} 篇 (形式檢查, 非達標證明)")
        if n_fail:
            print("自驗未過: 禁止 push, 先修 FAIL 再重跑")
    if args.warn_only:
        return 0
    return 1 if any(r["verdict"] == "FAIL" for r in results) else 0

if __name__ == "__main__":
    sys.exit(main())
