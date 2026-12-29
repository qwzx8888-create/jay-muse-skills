#!/usr/bin/env python3
"""推前自驗 L2 自動化實測：七類問題範例被 FAIL 擋下、修正版通過。

跑法: python3 test_self_check_l2.py
涵蓋: self_check_l2 模組直測 + validate_quality --self-check-l2 +
github_public_push_gate lint_notes 串接（同一檢查）。全過 exit 0。
"""
import subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import self_check_l2

SCHEMA = """# SCHEMA v2.8.1
品質分級 L0 L1 L2，事實 F1 F2 F3 F4 FU，done 與 publishable 拆狀態。
形式下限：主文建議 ≥1,500 字才稱 L2 候選，<500 字原則不及格；`sources` ≥2 筆（建議 ≥3 筆且含機構來源）。
## 每頁 frontmatter 最小集
```yaml
---
title: 標題
type: entity
aliases: []
categories: [taiwan-history]
sources:
  - title: 原文
    url: https://example.org/a
    accessed: 2026-12-17
    type: article
reviewed:
  by: 阿文開原文查核（2026-12-17）
  at: 2026-12-17
status: active
stale_after: 2027-06-12
lang: zh-TW
quality:
  level: L2
  fact_level: F2
  publishable: true
created: 2026-12-17
updated: 2026-12-17
---
```
## categories 受控詞彙表
| 群組 | 詞彙 |
|---|---|
| 台灣 | `taiwan-history`、`taiwan-culture`、`taiwan-literature`、`taiwan-art`、`taigi`、`ai-tools` |
## sources 格式、出處與回訪、留言遮名
正文設「出處與回訪」小節。
"""

# 壞範例：七類問題全含（F2灌水/status矛盾/FB個人/prep佇列/independent同機構/
# fact_level灌水/覆蓋率100%）
BAD = """---
title: 壞範例
type: entity
aliases: []
categories: [taiwan-history]
quality:
  level: L1
  fact_level: F2
  publishable: false
sources:
  - title: "S1 某機構甲頁"
    url: https://example.gov.tw/a
    accessed: 2026-12-17
    type: article
    independent: true
  - title: "S2 同機構乙頁"
    url: https://example.gov.tw/b
    accessed: 2026-12-17
    type: article
    independent: true
reviewed:
  by: 阿文開原文查核（2026-12-17）
  at: 2026-12-17
status: active
lang: zh-TW
created: 2026-12-17
updated: 2026-12-17
---

# 壞範例

這是 prep 階段的 final定稿，佇列編號 AW-12，batch3 待派工。
留言者見 https://www.facebook.com/profile.php?id=100000000000001 。

## 附錄 claim 對帳表

覆蓋率 = 入表主張 2 ÷ 主文關鍵主張 2 = 100%。

| # | claim | sources | F 等級 | 裁決 |
|---|---|---|---|---|
| 1 | 單一來源卻標 F2 | S1 | F2 | 主文 |
| 2 | 年份兩說未裁決 | S1、S2 | FU | 主文並列 |

## 出處與回訪

- 機構：某機構 https://example.gov.tw/a
"""

# 修正版：L2/publishable/active 一致、F2 雙獨立、fact_level=最弱 F2、
# 無內部用語、粉專回訪連結 WARN 登記（不擋）、入表主張全對帳措辭
GOOD = """---
title: 修正版範例
type: entity
aliases: []
categories: [taiwan-history]
quality:
  level: L2
  fact_level: F2
  publishable: true
sources:
  - title: "S1 國立臺灣歷史博物館展頁"
    url: https://women.nmth.gov.tw/?p=2008
    accessed: 2026-12-17
    type: article
    independent: true
  - title: "S2 教育部 CIRN 專文"
    url: https://cirn.k12ea.gov.tw/web1228/List.aspx?fid=12727
    accessed: 2026-12-17
    type: article
    independent: true
  - title: "S3 Taipei Times 專文"
    url: https://www.taipeitimes.com/News/feat/archives/2016/06/05/2003647903
    accessed: 2026-12-17
    type: article
    independent: true
reviewed:
  by: 阿文開原文查核（2026-12-17）
  at: 2026-12-17
status: active
lang: zh-TW
created: 2026-12-17
updated: 2026-12-17
---

# 修正版範例

自足敘事主文，背景經過爭議現況俱全，主張就近附來源。PAD相關條目見
[[notes/taiwan-culture/good-b|乙篇]] 與 [[notes/taiwan-culture/good-c|丙篇]]。

| 年 | 事 |
|---|---|
| 1921 | 返臺 |
| 1926 | 開業 |

## 附錄 claim 對帳表

入表主張全對帳（2/2）。F3 主文明標轉述且不作關鍵結論。

| # | claim | sources | F 等級 | 裁決 |
|---|---|---|---|---|
| 1 | 1921 年畢業返臺 | S1、S2 | F2 | 主文 |
| 2 | 童年經歷傳記轉述 | S3 | F3 | 主文明標轉述 |

## 出處與回訪

- 機構：國立臺灣歷史博物館 https://women.nmth.gov.tw/?p=2008
- 粉專：範例粉專（回訪入口）https://www.facebook.com/pages/example-page/123456789
"""

GOOD = GOOD.replace("PAD", "本段為主文敘事，交代人物背景、時代脈絡、爭議雙方說法與現況，讀者離開原貼文亦可學到主題全貌。" * 30)

LINKED = """---
title: {t}
type: entity
aliases: []
categories: [taiwan-history]
quality:
  level: L2
  fact_level: F2
  publishable: true
sources:
  - title: "S1 機構甲"
    url: https://a.gov.tw/1
    accessed: 2026-12-17
    type: article
    independent: true
  - title: "S2 機構乙"
    url: https://b.edu.tw/2
    accessed: 2026-12-17
    type: article
    independent: true
  - title: "S3 媒體丙"
    url: https://c.example.org/3
    accessed: 2026-12-17
    type: article
    independent: true
reviewed:
  by: 阿文開原文查核（2026-12-17）
  at: 2026-12-17
status: active
lang: zh-TW
created: 2026-12-17
updated: 2026-12-17
---

# {t}

主文敘事，連回 [[notes/taiwan-culture/good-a|修正版範例]]。

| 年 | 事 |
|---|---|
| 1921 | 返臺 |

## 附錄 claim 對帳表

入表主張全對帳（1/1）。

| # | claim | sources | F 等級 | 裁決 |
|---|---|---|---|---|
| 1 | 1921 年返臺 | S1、S2 | F2 | 主文 |

## 出處與回訪

- 機構：機構甲 https://a.gov.tw/1
"""

SEVEN = ["F2來源數", "status/quality一致", "FB個人連結", "prep/佇列用語",
         "independent同機構", "fact_level最弱主張", "claim措辭"]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def main():
    failures = []
    # 1. 模組直測：壞範例七類全抓
    fails, warns, _ = self_check_l2.check_text(BAD, strict=True)
    print("== 壞範例模組直測 FAIL 清單 ==")
    for f in fails:
        print(" FAIL", f)
    for cat in SEVEN:
        if not any(f"[自驗:{cat}]" in f for f in fails):
            failures.append(f"壞範例未抓到 {cat}")
    # 2. 模組直測：修正版 FAIL 0，粉專 WARN 登記
    gfails, gwarns, _ = self_check_l2.check_text(GOOD, strict=True)
    print("== 修正版模組直測 ==")
    print(" FAIL", gfails)
    for w in gwarns:
        print(" WARN", w)
    if gfails:
        failures.append(f"修正版不應 FAIL: {gfails}")
    if not any("FB回訪登記" in w for w in gwarns):
        failures.append("修正版粉專連結應 WARN 登記")
    # 合理例外：數字ID貼文連結/社團 permalink 是回訪入口 WARN，個人頁才 FAIL
    pf, pw, _ = self_check_l2.check_text(
        "回訪 https://www.facebook.com/100063748490386/posts/pfbid0abc/ 與 "
        "https://www.facebook.com/groups/631267787011200/permalink/2670695346401757/")
    print("== FB 回訪例外 ==", pf, pw)
    if pf or sum("FB回訪登記" in w for w in pw) != 2:
        failures.append("FB 貼文/社團回訪連結應 WARN 不 FAIL")

    # Q7：claim 表有 FU 列 fact_level 非 FU 必 FAIL；複合 F4／FU 計 FU；
    # fact_level=F4 必 FAIL；FU 列 + fact_level FU 不因 fact_level FAIL
    q7_base = GOOD.replace("| 1 | 1921 年畢業返臺 | S1、S2 | F2 | 主文 |",
                           "| 1 | 年份未裁決 | S1、S2 | F4／FU | 主文並列 |\n"
                           "| 2 | 舊說已證偽 | S1 | F4 | 舊說更正，不入主文（附錄 B） |")
    qf, _, _ = self_check_l2.check_text(q7_base, strict=True)
    print("== Q7 FU列+fact_level F2 ==", qf)
    if not any("Q7" in f for f in qf):
        failures.append("Q7: FU 列 fact_level 非 FU 應 FAIL")
    qf2, _, _ = self_check_l2.check_text(
        q7_base.replace("fact_level: F2", "fact_level: F4"), strict=True)
    print("== Q7 fact_level F4 ==", qf2)
    if not any("fact_level=F4" in f for f in qf2):
        failures.append("Q7: fact_level=F4 應 FAIL")
    qf3, _, _ = self_check_l2.check_text(
        q7_base.replace("fact_level: F2", "fact_level: FU"), strict=True)
    print("== Q7 FU列+fact_level FU ==", qf3)
    if any("fact_level" in f for f in qf3):
        failures.append(f"Q7: FU 列 + fact_level FU 不應 fact_level FAIL: {qf3}")

    # Q8 平台網域依發布者判定：同平台不同發布者各自 true 不 FAIL；
    # 同發布者多 repo 皆 true FAIL；doi 同 registrant FAIL、不同 registrant 過；
    # arxiv 判不出發布者 Q8W WARN；F2 引 independent:false 湊數 FAIL
    def q8_note(sources, claim_src="S1、S2"):
        src = "\n".join(
            f'  - title: "S{i+1} {n}"\n    url: {u}\n    accessed: 2026-12-17\n'
            f'    type: article\n    independent: {ind}'
            for i, (n, u, ind) in enumerate(sources))
        return ("---\ntitle: Q8範例\ntype: entity\naliases: []\n"
                "categories: [taiwan-history]\nquality:\n  level: L1\n"
                "  fact_level: F2\n  publishable: false\nsources:\n" + src +
                "\nreviewed:\n  by: 阿文開原文查核（2026-12-17）\n  at: 2026-12-17\n"
                "status: draft\nlang: zh-TW\ncreated: 2026-12-17\nupdated: 2026-12-17\n---\n\n"
                "# Q8範例\n\n主文。\n\n| # | claim | sources | F 等級 | 裁決 |\n"
                "|---|---|---|---|---|\n"
                f"| 1 | 主張 | {claim_src} | F2 | 主文 |\n")
    q8_cases = [
        ("github不同發布者", [("甲repo","https://github.com/alice/repo-a","true"),
                              ("乙repo","https://github.com/bob/repo-b","true")], False, False),
        ("github同發布者", [("甲repo","https://github.com/alice/repo-a","true"),
                            ("甲repo2","https://github.com/alice/repo-b","true")], True, False),
        ("doi不同registrant", [("論文甲","https://doi.org/10.1000/aaa","true"),
                               ("論文乙","https://doi.org/10.2000/bbb","true")], False, False),
        ("doi同registrant", [("論文甲","https://doi.org/10.1000/aaa","true"),
                             ("論文乙","https://doi.org/10.1000/bbb","true")], True, False),
        ("arxiv判不出", [("預印本","https://arxiv.org/abs/2401.00001","true"),
                        ("機構頁","https://example.gov.tw/a","true")], True, True),
        ("F2引false湊數", [("機構頁","https://example.gov.tw/a","true"),
                          ("同機構二頁","https://example.gov.tw/b","false")], True, False),
    ]
    for name, srcs, want_fail, want_q8w in q8_cases:
        f8, w8, _ = self_check_l2.check_text(q8_note(srcs), strict=True)
        print(f"== Q8 {name} == FAIL={f8} WARN={w8}")
        if bool(f8) != want_fail:
            failures.append(f"Q8 {name}: FAIL 預期 {want_fail} 實得 {f8}")
        if want_q8w and not any("Q8W" in w for w in w8):
            failures.append(f"Q8 {name}: 應 Q8W WARN")

    # Q2W 降噪 + private_queue_id 不可反推（2026-12-17）
    q2w_base = q8_note([
        ("S1 甲機構", "https://a.gov.tw/x", "true"),
        ("S2 乙機構", "https://b.edu.tw/y", "true"),
    ])
    # 裁決欄降級註記 + 等級欄 F3：不觸發 F2 檢查
    downgraded = q2w_base.replace(
        "| 1 | 主張 | S1、S2 | F2 | 主文 |",
        "| 1 | 主張 | S1 | F3 | 主文；F2→F3 降級（單一來源，不計 F2） |")
    # 等級欄本身寫 F2→F3：剝註記後無 F2 token，不誤報
    downgraded2 = q2w_base.replace(
        "| 1 | 主張 | S1、S2 | F2 | 主文 |",
        "| 1 | 主張 | S1 | F2→F3 | 主文 |")
    for name, note in (("裁決欄降級註記", downgraded), ("等級欄降級註記", downgraded2)):
        fq, wq, _ = self_check_l2.check_text(note, strict=True)
        f2_fails = [x for x in fq if "F2來源數" in x]
        print(f"== Q2W {name} == F2 FAIL={f2_fails}")
        if f2_fails:
            failures.append(f"Q2W {name} 誤報 F2: {f2_fails}")
    # 真 F2 單來源仍擋（降噪不放行灌水）
    real_f2 = q2w_base.replace("S1、S2 | F2", "S1 | F2")
    fq, _, _ = self_check_l2.check_text(real_f2, strict=True)
    if not any("F2來源數" in x for x in fq):
        failures.append("Q2W 真 F2 單來源未擋")
    # private_queue_id fb-數字 FAIL、pq-### 過
    fb_pq = q2w_base.replace("independent: true",
                             "independent: true\n    private_queue_id: \"fb-123456789\"", 1)
    fq, _, _ = self_check_l2.check_text(fb_pq, strict=True)
    if not any("private_queue_id" in x for x in fq):
        failures.append("private_queue_id fb- 編號未擋")
    pq_ok = q2w_base.replace("independent: true",
                             "independent: true\n    private_queue_id: \"pq-001\"", 1)
    fq, _, _ = self_check_l2.check_text(pq_ok, strict=True)
    if any("private_queue_id" in x for x in fq):
        failures.append("private_queue_id pq-001 誤擋")

    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "SCHEMA.md").write_text(SCHEMA, encoding="utf-8")
        notes = root / "repo" / "notes" / "taiwan-culture"
        notes.mkdir(parents=True)
        bad = root / "bad.md"
        bad.write_text(BAD, encoding="utf-8")
        (notes / "good-a.md").write_text(GOOD, encoding="utf-8")
        (notes / "good-b.md").write_text(LINKED.format(t="乙篇"), encoding="utf-8")
        (notes / "good-c.md").write_text(LINKED.format(t="丙篇"), encoding="utf-8")
        validate = str(HERE / "validate_quality.py")
        lint = str(HERE.parents[1] / "github_public_push_gate" / "scripts" / "lint_notes.py")
        schema = str(root / "SCHEMA.md")
        repo = str(root / "repo")

        # 3. validate --self-check-l2 擋壞範例
        code, out = run([sys.executable, validate, "--schema", schema,
                         "--self-check-l2", str(bad)])
        print(f"== validate 壞範例 exit={code} ==\n{out}")
        if code != 1 or "禁止 push" not in out:
            failures.append("validate 未擋壞範例")
        # 4. lint 串接擋壞範例
        code, out = run([sys.executable, lint, "--schema", schema, str(bad)])
        print(f"== lint 壞範例 exit={code} ==\n{out}")
        if code != 1 or "禁止 push" not in out:
            failures.append("lint 未擋壞範例")
        for cat in SEVEN:
            if f"[自驗:{cat}]" not in out:
                failures.append(f"lint 輸出缺 {cat}")
        # 5. 修正版 validate + lint 通過（FAIL 0）
        code, out = run([sys.executable, validate, "--schema", schema,
                         "--self-check-l2", "--repo-root", repo,
                         str(notes / "good-a.md")])
        print(f"== validate 修正版 exit={code} ==\n{out}")
        if code != 0:
            failures.append("validate 修正版應 exit 0")
        code, out = run([sys.executable, lint, "--schema", schema,
                         "--repo-root", repo, str(notes)])
        print(f"== lint 修正版 exit={code} ==\n{out}")
        if code != 0:
            failures.append("lint 修正版應 exit 0")

    if failures:
        print("實測失敗:", failures)
        return 1
    print("實測全過: 七類壞範例被擋 (validate+lint), 修正版通過, 粉專 WARN 登記, Q8 平台發布者判定")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Q9-Q13/附錄一致性/claim全表 (2026-12-17)
def _q9q13_tests():
    base = """---
title: t
status: draft
stale_after: 2027-01-17
quality:
  level: L1
  fact_level: FU
  publishable: false
  signoff: pending cross-sign
sources:
  - title: S1 公開
    url: https://example.gov.tw/a
    accessed: 2026-12-17
    type: article
    independent: true
  - title: S2 未核實
    url: null
    url_status: withheld-private
    private_queue_id: pq-001
    public_scope: unverified
    accessed: 2026-12-17
    type: other
    independent: false
---
# t
公開範圍未核實貼文摘要入主文。
## 附錄 E
雙軸分級：L2×F2，晉升 L2、publishable。
| # | claim | sources | F等級 | 裁決 |
|---|---|---|---|---|
| 1 | a | S2 | F2 | 主文 |
| 2 | b | [r1] | F3 | 主文 |
| # | claim | sources | F等級 | 裁決 |
|---|---|---|---|---|
| 3 | c | 先行查證 | F3 | 主文 |
"""
    fails, warns, info = self_check_l2.check_text(base, strict=True)
    joined = "\n".join(fails)
    assert "Q9公開範圍" in joined, joined
    assert joined.count("Q10claim追溯") >= 2, joined  # 第二張表也查
    assert "附錄一致性" in joined, joined
    assert any("Q11W" in w for w in warns), warns
    assert info["claim_rows_parsed"] == 3, info
    print("Q9-Q13/附錄/全表 tests ok")
_q9q13_tests()
