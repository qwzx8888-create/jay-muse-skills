#!/usr/bin/env python3
"""Architecture gate per SCHEMA (Issue #96, Q14-Q18).

Claim scope is deliberately narrow: this only blocks missing sections and
label contradictions detectable by markers. It does NOT verify depth,
truth, attribution accuracy, or masking quality; those need the three
checks and cross-sign. Do not pad text to pass.
"""
import sys, re

SECTION_CHECKS = [
    ("主文萃取", r"主文|萃取|自述整理"),
    ("AI附錄", r"附錄.*(五家|AI)|五家.*附錄"),
    ("留言精華附錄或無留言", r"留言精華|無留言|沒有留言|無留言系統"),
    ("claim對帳", r"claim|對帳"),
    ("出處", r"出處|sources"),
    ("未裁決", r"未裁決|FU|查無"),
]

def check(text):
    fails = [f"missing:{n}" for n, pat in SECTION_CHECKS if not re.search(pat, text, re.I)]
    # Q14 attribution rows need locator
    for line in text.splitlines():
        if "歸屬" in line and "|" in line and not re.search(r"第.+[章節頁]|頁碼|時間碼|p\.\s*\d|:\d{2}", line):
            # only claim-table rows: require a table row mentioning 歸屬 as row type
            if re.search(r"\|\s*歸屬\s*\|", line):
                fails.append("Q14:歸屬列缺定位")
        # Q15 inference in fact rows
        if re.search(r"\|\s*事實\s*\|", line) and re.search(r"推論|發想|編者思考", line):
            fails.append("Q15:推論列入claim事實列")
    # Q16/Q17 comment section labels
    if re.search(r"留言精華", text) and not re.search(r"無留言|沒有留言|無留言系統", text):
        if not re.search(r"公開範圍[:：]\s*(公開|非公開)", text):
            fails.append("Q16:留言節缺文章公開範圍標記")
        if not re.search(r"事實核實[:：]|核實狀態[:：]", text):
            fails.append("Q16:留言節缺事實核實狀態標記")
        if re.search(r"公開範圍[:：]\s*非公開", text):
            fails.append("Q17:非公開來源留言摘要入公開附錄")
    # Q18 editor-thinking label
    if "編者思考" in text and not re.search(r"編者思考[^\n]*(推論|發想)", text):
        fails.append("Q18:編者思考節缺推論明標")
    return fails

bad = 0
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8", errors="ignore").read()
    fails = check(s)
    print(p, "FAIL " + ",".join(fails) if fails else "PASS (missing-section/label gate only)")
    bad += bool(fails)
sys.exit(1 if bad else 0)
