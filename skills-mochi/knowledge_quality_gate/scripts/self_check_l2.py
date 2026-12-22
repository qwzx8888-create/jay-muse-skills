#!/usr/bin/env python3
"""推前自驗 L2 機械檢查（knowledge_quality_gate 與 github_public_push_gate 共用）。

緣由（2026-12-17 使用者硬門檻）：自驗缺口用自動化補、靠記憶感覺無用。
以下檢查全部 FAIL/WARN 分級擋下（Q9-Q13 同步 2026-12-17 阿文 v2.8.6）（不是 WARN），推公開前必跑、自驗未過禁止 push：
  1. F2來源數        claim 表 F2 列須 >=2 獨立來源（不同機構網域）或權威+旁證
  2. status/quality一致  L0/L1 或 publishable:false 卻 status:active 等矛盾
  3. FB個人連結      個人頁/profile 連結 FAIL；粉專/社團/貼文回訪連結 WARN 登記
  4. prep/佇列用語   prep、AW-編號、batch/批次編號、final定稿、佇列編號等內部詞
  5. independent同機構  同機構多筆皆 independent:true（灌獨立來源數）；
                        Q8 平台網域（github/doi/arxiv 等）本身不算機構，
                        independent 依發布者/作者機構判定：同平台不同發布者可各自
                        true、同發布者多 repo 至多一筆 true；判不出發布者 Q8W 警告
  6. fact_level最弱主張  Q7 裁決（2026-12-17）：最弱主張原則；claim 表有 FU 列
                        fact_level 必 FU；複合列有 FU 計 FU（F4／FU 不標 F4）；
                        F4 僅已證偽/已過時（純推論標 F3），fact_level 不得 F4
  7. claim措辭       「覆蓋率100%」分母自訂不可稱，改「入表主張全對帳（N/N）」

strict=True（validate --self-check-l2 / lint 推公開）：另加自驗完整性——
缺 quality 標示、缺 claim 對帳表 FAIL（無法自驗 = 未過，不放行）。
形式全過只代表「形式 L2 候選」：內容深度、矛盾裁決、人工交叉簽仍須交叉簽，
自驗通過 != publishable，敏感篇使用者親簽。
"""
import re
from urllib.parse import urlparse

INST_HINT = re.compile(r"\.(gov|edu|org\.tw|ac\.|sinica|museum|archive|library)", re.I)
AUTHORITY_TYPES = {"archive", "dataset", "book"}
FB_DOMAINS = {"facebook.com", "www.facebook.com", "m.facebook.com", "fb.com", "www.fb.com"}
# 二級公用尾綴：registrable domain 取三段（sinica.edu.tw、nmth.gov.tw）
THREE_LABEL_SUFFIXES = {"edu.tw", "gov.tw", "org.tw", "com.tw", "net.tw", "ac.jp", "gov.jp", "edu.cn"}

PREP_PATTERNS = [
    (r"\bprep\b", "prep"),
    (r"\bAW-\d+", "佇列編號 AW-"),
    (r"\bbatch[-\s]?\d+", "batch 編號"),
    (r"batch\s*編號", "batch 編號"),
    (r"批次\s*\d+", "批次編號"),
    (r"final\s*定稿", "final 定稿"),
    (r"佇列編號", "佇列編號"),
    (r"待派工|派工佇列", "派工佇列用語"),
    (r"\bstaging\b", "staging"),
]
COVERAGE_PATTERNS = [
    r"覆蓋率[^。\n]{0,30}100\s*%",
    r"覆蓋[^。\n]{0,20}100\s*%",
    r"100\s*%[^。\n]{0,10}覆蓋",
]
F_ORDER = {"F1": 1, "F2": 2, "F3": 3, "FU": 4, "F4": 5}  # 數字越大越弱
# Q8（2026-12-17 裁決）：平台網域本身不算機構，依發布者/作者機構判定
PLATFORM_DOMAINS = {"github.com", "gitlab.com", "doi.org", "dx.doi.org",
                    "arxiv.org", "zenodo.org", "huggingface.co"}


def registrable_domain(url):
    host = urlparse(url).netloc.lower().split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    parts = host.split(".")
    if len(parts) >= 3 and ".".join(parts[-2:]) in THREE_LABEL_SUFFIXES:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


def institution_key(url):
    """機構判定鍵（Q8）：一般網域取 registrable domain；平台網域取發布者——
    github/gitlab 路徑首段 owner、doi registrant 前綴（10.xxxx）；
    arxiv/zenodo/huggingface 路徑判不出作者機構回 None（Q8W 警告、不計獨立）。"""
    if not url:
        return None
    parsed = urlparse(url)
    host = parsed.netloc.lower().split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    dom = registrable_domain(url)
    segs = [s for s in parsed.path.split("/") if s]
    if dom in ("github.com", "gitlab.com"):
        return f"{dom}:{segs[0].lower()}" if segs else None
    if dom in ("doi.org", "dx.doi.org"):
        m = re.match(r"(10\.\d+)", segs[0]) if segs else None
        return f"doi:{m.group(1)}" if m else None
    if dom in PLATFORM_DOMAINS:
        return None
    return dom


def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return {}, text
    fm, body = m.group(1), m.group(2)
    data, sources, in_sources, cur = {}, [], False, None
    for line in fm.splitlines():
        if re.match(r"^sources:\s*$", line):
            in_sources = True
            continue
        if in_sources:
            m2 = re.match(r"^\s+-\s+([\w-]+):\s*(.*)$", line)
            m3 = re.match(r"^\s+([\w-]+):\s*(.*)$", line)
            if m2:
                cur = {}
                sources.append(cur)
                cur[m2.group(1)] = m2.group(2).strip(' "')
            elif m3 and cur is not None:
                cur[m3.group(1)] = m3.group(2).strip(' "')
            elif re.match(r"^\S", line):
                in_sources = False
        m4 = re.match(r"^(\w[\w-]*):\s*(.+)$", line)
        if m4 and not line.startswith(" "):
            data[m4.group(1)] = m4.group(2).strip()
    data["sources"] = sources
    # quality 巢狀最小集（SCHEMA v2.8.1）：level / fact_level / publishable
    q = {}
    qm = re.search(r"^quality:\s*\n((?:[ \t]+.*\n?)+)", fm, re.M)
    if qm:
        for k in ("level", "fact_level", "publishable", "signoff"):
            km = re.search(rf"^\s+{k}:\s*(.+)$", qm.group(1), re.M)
            if km:
                q[k] = km.group(1).strip(' "').split("#")[0].strip()
    if not q and data.get("quality"):
        lm = re.search(r"L[012]", data["quality"])
        if lm:
            q["level"] = lm.group(0)
    data["quality"] = q
    return data, body


def source_map(sources):
    """S 編號 -> source。title 開頭 S<n> 優先，否則依 sources 順序 S1..Sn。"""
    out = {}
    for i, s in enumerate(sources, 1):
        tm = re.match(r"\s*S(\d+)\b", s.get("title", ""))
        out[f"S{tm.group(1) if tm else i}"] = s
    return out


def parse_claim_tables(body):
    """找全部 claim 對帳表（舊版只查第一張、ai 類第二張全漏檢，2026-12-17 補），回列清單。"""
    all_rows=[]
    lines0=body.splitlines()
    # 逐表掃描：以表頭位置切分，逐段呼叫單表解析
    starts=[]
    for i,line in enumerate(lines0):
        if line.strip().startswith("|") and "claim" in line.lower():
            starts.append(i)
    for si,s in enumerate(starts):
        seg="\n".join(lines0[s:starts[si+1] if si+1<len(starts) else len(lines0)])
        r=_parse_one_claim_table(seg)
        if r:
            for row in r: row["table"]=si+1
            all_rows+=r
    return all_rows or None

def parse_claim_table(body):
    """相容舊呼叫：回全部表合併列（不再只第一張）。"""
    return parse_claim_tables(body)

def _parse_one_claim_table(body):
    """找 claim 對帳表（表頭含 claim 與 F），回列清單；無表回 None。
    每列: {no, claim, sources_cell, f_tokens, verdict}"""
    lines = body.splitlines()
    for i, line in enumerate(lines):
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        low = [c.lower() for c in cells]
        if not any("claim" in c for c in low):
            continue
        f_idx = next((j for j, c in enumerate(cells) if re.search(r"F\s*等級|fact|等級", c)), None)
        s_idx = next((j for j, c in enumerate(low) if "source" in c or "來源" in c), None)
        v_idx = next((j for j, c in enumerate(cells) if "裁決" in c), None)
        c_idx = next((j for j, c in enumerate(low) if "claim" in c), 1)
        if f_idx is None or s_idx is None:
            continue
        rows = []
        for row_line in lines[i + 1:]:
            if not row_line.strip().startswith("|"):
                break
            rc = [c.strip() for c in row_line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c or "-") for c in rc):
                continue  # 分隔列
            if len(rc) <= max(f_idx, s_idx):
                continue
            # Q2W 降噪（2026-12-17）：F 等級只看等級欄位本身，不掃整列文字；
            # 等級欄內的降級註記（F2→F3、原 F2 降 F3）先剝除再取 token，
            # 裁決/主張欄的「F2→F3 降級」敘述不觸發 F2 檢查（誤報噪音）。
            f_cell = re.sub(r"F[1-4U]\s*(?:→|->|降(?:為|至)?)\s*F[1-4U]", "", rc[f_idx])
            f_cell = re.sub(r"原\s*F[1-4U]\s*降\s*F[1-4U]", "", f_cell)
            rows.append({
                "no": rc[0] if rc else "?",
                "claim": rc[c_idx] if len(rc) > c_idx else "",
                "sources_cell": rc[s_idx],
                "f_tokens": re.findall(r"\bF[1-4U]\b", f_cell),
                "verdict": rc[v_idx] if v_idx is not None and len(rc) > v_idx else "",
            })
        return rows
    return None


def _is_independent(s):
    return str(s.get("independent", "")).strip().lower() in ("true", "yes")


def _is_authority(s):
    return bool(INST_HINT.search(s.get("url", ""))) or s.get("type", "") in AUTHORITY_TYPES


def check_text(text, strict=False, filename=""):
    """回 (fails, warns, info)。fails 皆帶 [自驗:<類別>] 標籤。"""
    fm, body = parse_frontmatter(text)
    sources = fm.get("sources", [])
    smap = source_map(sources)
    quality = fm.get("quality", {})
    level, fact_level = quality.get("level"), quality.get("fact_level")
    publishable = quality.get("publishable", "").lower() if quality.get("publishable") else None
    status = (fm.get("status") or "").split("#")[0].strip()
    rows = parse_claim_table(body)
    fails, warns = [], []

    # --- 自驗完整性（strict：無法自驗 = 未過）---
    if strict:
        if not level or not fact_level or publishable is None:
            fails.append("[自驗:完整性] frontmatter quality 標示不齊（level/fact_level/publishable），"
                         "標示不可自驗，推公開前補齊（未判定不編造，先停 L1）")
        if rows is None:
            fails.append("[自驗:完整性] 無 claim 對帳表（表頭含 claim/sources/F等級/裁決），"
                         "F2 來源數與 fact_level 無法機械自驗，推公開前補表")

    # --- 1. F2 來源數 ---
    if rows:
        for r in rows:
            if "F2" not in r["f_tokens"]:
                continue  # 複合 F2/FU 亦查 F2 計數（彙編湊數不因 FU 豁免）
            refs = re.findall(r"\bS\d+\b", r["sources_cell"])
            unknown = [x for x in refs if x not in smap]
            if unknown:
                fails.append(f"[自驗:F2來源數] claim #{r['no']} F2 引用登記外來源 {unknown}，"
                             "sources 對帳不到（灌水嫌疑），補登記或降級")
                continue
            if not refs:
                fails.append(f"[自驗:F2來源數] claim #{r['no']} 標 F2 但 sources 欄無 S 編號"
                             f"（{r['sources_cell'][:30]}），無法對帳，須用登記編號或降 F3")
                continue
            # F2 須 >=2 筆 independent:true 且不同發布者/機構（Q8）；
            # 引 independent:false（同機構第二頁/彙編）湊數不計，權威身分不豁免
            indep_keys = {institution_key(smap[x].get("url", ""))
                          for x in refs if _is_independent(smap[x])}
            indep_keys.discard(None)
            if len(indep_keys) < 2:
                fails.append(f"[自驗:F2來源數] claim #{r['no']} 標 F2 但 independent:true "
                             f"不同發布者/機構僅 {len(indep_keys)} 個（{refs}），"
                             "引 independent:false 湊數不計，F2 灌水：改引 true 代表來源或降 F3/FU")

    # --- 2. status/quality 一致 ---
    if status == "active" and level in ("L0", "L1"):
        fails.append(f"[自驗:status/quality一致] quality.level={level} 卻 status:active，"
                     "L0/L1 不得 active（改 draft 或過硬門檻晉升 L2 後再 active）")
    if status == "active" and publishable == "false":
        fails.append("[自驗:status/quality一致] publishable:false 卻 status:active，"
                     "未 publishable 不得 active 公開")
    if publishable == "true" and level and level != "L2":
        fails.append(f"[自驗:status/quality一致] publishable:true 但 level={level}，"
                     "publishable 須 L2（硬門檻+三查+交叉簽全過）")
    if publishable == "true" and status and status != "active":
        fails.append(f"[自驗:status/quality一致] publishable:true 但 status={status}，標示矛盾")

    # --- 3. FB 連結：個人頁 FAIL，粉專/社團/貼文 WARN 登記 ---
    fb_urls = sorted(set(re.findall(r"(?:https?://)?(?:www\.|m\.)?(?:facebook\.com|fb\.com)/[^\s)>\]\"']+", text)))
    for u in fb_urls:
        path = re.sub(r"^(?:https?://)?(?:www\.|m\.)?(?:facebook\.com|fb\.com)/", "", u)
        segs = path.split("/")
        first = segs[0].split("?")[0]
        second = segs[1].split("?")[0] if len(segs) > 1 else ""
        # 數字ID/posts|photos|videos 是貼文回訪連結（作者可能是粉專），不是個人頁；
        # 數字ID 本身（個人頁）才 FAIL。貼文連結 WARN 登記作者類型。
        if (path.startswith("profile.php") or path.startswith("people/")
                or path.startswith("profile/")
                or (re.fullmatch(r"\d{6,}", first)
                    and second not in ("posts", "photos", "videos", "reel", "watch"))):
            fails.append(f"[自驗:FB個人連結] 臉書個人頁連結 {u[:80]}，公開版遮名移除"
                         "（個人頁不入公開，出處只登記類型+名稱）")
        elif first in ("groups", "pages"):
            warns.append(f"[自驗:FB回訪登記] 臉書{'社團' if first == 'groups' else '粉專'}連結 {u[:80]}，"
                         "回訪入口可留，須在出處與回訪登記類型+名稱（WARN 不擋）")
        else:
            warns.append(f"[自驗:FB回訪登記] 臉書連結 {u[:80]} 無法機械區分個人/粉專/貼文，"
                         "人工確認出處類型並登記；若個人頁改遮名移除（WARN 不擋）")

    # --- 4. prep/佇列用語（掃正文，剝 URL 避免 slug 誤傷）---
    body_no_url = re.sub(r"https?://\S+", "", body)
    for pat, label in PREP_PATTERNS:
        hits = sorted(set(m.group(0) for m in re.finditer(pat, body_no_url, re.I)))
        for h in hits:
            fails.append(f"[自驗:prep/佇列用語] 正文含內部用語「{h}」（{label}），"
                         "公開版改公開講法或移私人版")

    # --- 5. independent 同機構重複（Q8 平台網域依發布者判定）---
    by_inst = {}
    for s in sources:
        if _is_independent(s) and s.get("url"):
            key = institution_key(s["url"])
            if key is None:
                warns.append(f"[自驗:Q8W平台發布者] sources「{s.get('title','?')[:40]}」平台網域 "
                             f"{registrable_domain(s['url'])} 判不出發布者/作者機構，"
                             "須附錄註明發布者並人工簽核，機械不計獨立（WARN 不擋）")
            else:
                by_inst.setdefault(key, []).append(s.get("title", "?")[:40])
    for inst, titles in sorted(by_inst.items()):
        if len(titles) >= 2:
            fails.append(f"[自驗:independent同機構] sources 同發布者/機構 {inst} 有 {len(titles)} 筆皆 "
                         f"independent:true（{titles}），Q8 同發布者至多一筆 true，其餘改 false")

    # --- 6. fact_level = 主文最弱關鍵主張（Q7 裁決 2026-12-17）---
    # 最弱主張原則；claim 表有 FU 列 fact_level 必 FU（不看裁決欄措辭）；
    # 複合列有 FU 計 FU（F4／FU 改 FU，不標 F4）；F4 僅已證偽/已過時列，
    # 純推論標 F3；fact_level 不得 F4（有未裁決改 FU、純推論改 F3）。
    if fact_level == "F4":
        fails.append("[自驗:fact_level最弱主張] fact_level=F4 違反 Q7：F4 僅已證偽/已過時列，"
                     "全篇 fact_level 有未裁決主張改 FU、純推論改 F3")
    if rows and fact_level:
        fu_nos = [r["no"] for r in rows if "FU" in r["f_tokens"]]
        if fu_nos and fact_level != "FU":
            fails.append(f"[自驗:fact_level最弱主張] claim 表有 FU 列 {fu_nos}，"
                         f"但 fact_level={fact_level}，Q7 最弱主張原則必改 FU")
        key_rows = []
        for r in rows:
            if not r["f_tokens"]:
                continue
            v = r["verdict"]
            if v and ("主文" not in v or re.search(r"不採|僅註|舊說更正|未證實", v)):
                continue  # 只在附錄/主文不採，不計主文最弱（FU 列已由上條硬擋）
            # 複合列：有 FU 計 FU；F4 僅證偽/過時舊說，不拉全篇 fact_level 到 F4
            toks = [t for t in r["f_tokens"] if t != "F4"]
            if not toks:
                if re.search(r"主文", v) and not re.search(r"不入主文|不採|舊說更正", v):
                    fails.append(f"[自驗:fact_level最弱主張] claim #{r['no']} 純 F4 卻入主文，"
                                 "F4 僅已證偽/已過時、只留附錄更正；未裁決改 FU、純推論改 F3")
                continue
            weakest = max(toks, key=lambda t: F_ORDER[t])
            if weakest == "F3" and re.search(r"轉述|明標", v):
                continue  # F3 明標轉述、非關鍵結論，不拉低 fact_level
            key_rows.append((r["no"], weakest))
        if fu_nos:
            key_rows.append((fu_nos[0], "FU"))  # Q7：有 FU 列全篇最弱即 FU
        if key_rows:
            computed = max((w for _, w in key_rows), key=lambda t: F_ORDER[t])
            if fact_level != computed:
                weak_nos = [n for n, w in key_rows if w == computed]
                fails.append(f"[自驗:fact_level最弱主張] frontmatter fact_level={fact_level}，"
                             f"但 claim 表主文最弱關鍵主張為 {computed}（列 {weak_nos}），"
                             "標示須改為最弱值或先裁決該主張")

    # --- 8. private_queue_id 不可反推（2026-12-17）：公開檔只用內部編號 pq-###，
    # fb-<數字> 可反推臉書貼文網址，withheld 保護被登記欄位抵銷，FAIL 擋下；
    # fb 編號對照表只存私人區。
    for s in sources:
        pq = str(s.get("private_queue_id", "")).strip()
        if re.fullmatch(r"fb-\d+", pq):
            fails.append(f"[自驗:private_queue_id] sources「{s.get('title','?')[:40]}」"
                         "private_queue_id 為 fb-數字編號，可反推臉書貼文，"
                         "改不可反推內部編號 pq-###，對照表只存私人區")

    # --- 7. claim 措辭：覆蓋率 100% ---
    for pat in COVERAGE_PATTERNS:
        m = re.search(pat, body)
        if m:
            fails.append(f"[自驗:claim措辭] 「{m.group(0)[:40]}」分母（主文關鍵主張數）為自訂，"
                         "不可稱覆蓋率100%，改「入表主張全對帳（N/N）」")
            break


    # --- Q9 公開範圍未核實（2026-12-17 同步 v2.8.6）：未核實貼文/留言摘要入主文 FAIL，
    # 附錄明標 Q9W；withheld/unverified 來源不得支撐 F1/F2、不得 independent:true ---
    secs_split = re.split(r"^(#{2,3}\s+.*)$", body, flags=re.M)
    main_text, appendix_text = body, ""
    for i in range(1, len(secs_split)-1, 2):
        if re.search(r"附錄|出處與回訪|留言精華|查核比對|未裁決|矛盾", secs_split[i]):
            appendix_text += secs_split[i] + secs_split[i+1]
            main_text = main_text.replace(secs_split[i+1], "")
    unverified_src = {k for k, s in smap.items()
                      if str(s.get("public_scope","")).strip() == "unverified"
                      or str(s.get("url_status","")).strip() == "withheld-private"}
    for k in sorted(unverified_src):
        s = smap[k]
        if _is_independent(s):
            fails.append(f"[自驗:Q9公開範圍] {k} withheld/unverified 卻 independent:true，Q9 只作線索登記")
    if rows:
        for r in rows:
            refs = set(re.findall(r"\bS\d+\b", r["sources_cell"]))
            bad = refs & unverified_src
            if bad and set(r["f_tokens"]) & {"F1", "F2"}:
                fails.append(f"[自驗:Q9公開範圍] claim #{r['no']} 引未核實來源 {sorted(bad)} 支撐 {r['f_tokens']}，Q9 不得支撐 F1/F2，降 F3/FU 或補公開查證")
    q9_pat = re.compile(r"(公開範圍未核實|未核實)[^\n]{0,40}(貼文|留言|摘要|原文|內容)|(貼文|留言)摘要[^\n]{0,40}未核實")
    if q9_pat.search(main_text):
        fails.append("[自驗:Q9公開範圍] 未核實貼文/留言摘要入主文（連結移除不等於摘要可公開），移附錄明標或刪未核實主張只留公開查證")
    elif q9_pat.search(appendix_text):
        warns.append("[自驗:Q9W公開範圍] 附錄明標未核實摘要，逐篇核實或降摘要範圍（WARN）")

    # --- Q10 claim 追溯：未登記標籤/只引內部紀錄 FAIL，部分引流程紀錄 Q10W ---
    internal_pat = re.compile(r"先行查證|前版查核|私人佇列|未登記內部紀錄", re.I)
    process_pat = re.compile(r"起點材料|定稿|prep|final", re.I)  # Q10W advisory 口徑
    if rows:
        for r in rows:
            refs = re.findall(r"\bS\d+\b", r["sources_cell"])
            unknown = [x for x in refs if x not in smap]
            labels = re.findall(r"\[r\d+\]|\br\d+\b", r["sources_cell"])
            if unknown:
                fails.append(f"[自驗:Q10claim追溯] claim #{r['no']} 引未登記來源 {unknown}，補登記或改引登記 S")
            if labels and not refs:
                fails.append(f"[自驗:Q10claim追溯] claim #{r['no']} 引未登記標籤 {labels}，sources 對帳不到")
            if process_pat.search(r["sources_cell"]) and not internal_pat.search(r["sources_cell"]):
                warns.append(f"[自驗:Q10Wclaim追溯] claim #{r['no']} 引起點材料/定稿流程紀錄，遷移登記後收斂（WARN）")
            if internal_pat.search(r["sources_cell"]):
                if not refs:
                    fails.append(f"[自驗:Q10claim追溯] claim #{r['no']} 只引未登記內部紀錄（{r['sources_cell'][:40]}），遷移登記 withheld 或補公開來源")
                else:
                    warns.append(f"[自驗:Q10Wclaim追溯] claim #{r['no']} 部分引流程紀錄，公開主張以登記 S 為準（WARN）")

    # --- Q11W signoff 語意：缺 key/pending/真簽核未 publishable ---
    signoff = quality.get("signoff", "")
    if not signoff:
        warns.append("[自驗:Q11Wsignoff] 缺 signoff key，未簽核舊頁待補（不得 publishable）")
    elif re.search(r"pending|待.*簽", signoff, re.I):
        if publishable == "true":
            fails.append("[自驗:Q11signoff] signoff pending 未簽核卻 publishable:true，Q1 視同缺漏")
        else:
            warns.append("[自驗:Q11Wsignoff] signoff pending 未簽核，交叉簽 L1 入庫不等於人工簽核晉升（WARN）")
    elif publishable != "true":
        warns.append("[自驗:Q11Wsignoff] 有真簽核但未 publishable，確認晉升條件（WARN）")

    # --- Q12W 規則洩漏/流程指紋 ---
    for pat, label in [(r"帳號用量|額度重設|用量重設|reset\s*時刻", "帳號用量/重設時刻"),
                       (r"扣留宣告|扣留件|withheld.*宣告", "扣留宣告")]:
        if re.search(pat, body, re.I):
            warns.append(f"[自驗:Q12W規則洩漏] 正文含{label}，公開版移除（WARN）")
    fp = {w: body.count(w) for w in ("阿文", "麻糬", "私人電腦", "珍藏", "佇列")}
    if sum(fp.values()) >= 8:
        warns.append(f"[自驗:Q12W流程指紋] 流程指紋密度高 {fp}，簽核狀態改中性寫法逐步收斂（WARN）")
    if filename and pathlib_name(filename) in ("SCHEMA.md", "README.md", "CHANGELOG.md", "purpose.md", "index.md"):
        names = [w for w in ("阿文", "麻糬") if w in text]
        if names:
            warns.append(f"[自驗:Q12W規則洩漏] 規則檔 {filename} 含私人稱呼 {names}，改中性角色名（WARN）")

    # --- 附錄/frontmatter 一致性：附錄分級/publishable 宣稱不得與 frontmatter 矛盾 ---
    for m in re.finditer(r"(L[012])\s*[×x]\s*(F[1-4U])", appendix_text):
        if level and fact_level and (m.group(1), m.group(2)) != (level, fact_level):
            fails.append(f"[自驗:附錄一致性] 附錄寫 {m.group(1)}×{m.group(2)}，frontmatter 為 {level}×{fact_level}，附錄未隨裁決更新")
            break
    if publishable == "false" and re.search(r"晉升\s*L2[^\n]{0,20}publishable(?!\s*[:：]?\s*false)|publishable\s*[:：]\s*true", appendix_text):
        fails.append("[自驗:附錄一致性] 附錄宣稱 publishable/晉升 L2，frontmatter publishable:false，兩套分級矛盾")

    info = {"level": level, "stale_after": (fm.get("stale_after") or "").split("#")[0].strip(), "fact_level": fact_level, "publishable": publishable,
            "status": status, "claim_rows_parsed": len(rows) if rows else 0}
    return fails, warns, info


def pathlib_name(p):
    return str(p).replace("\\", "/").rstrip("/").split("/")[-1]

def check_file(path, strict=False):
    from pathlib import Path
    return check_text(Path(path).read_text(encoding="utf-8"), strict=strict, filename=str(path))
