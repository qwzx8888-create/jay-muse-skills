#!/usr/bin/env python3
"""SYNC 全看盤點：全部 open PR + 全部 open Issue 逐領 + 最新 main + index 版本，缺一不算 sync 完成。
輸入 JSON: {main_head, index_version,
  open_pr_total, prs:[{number,title,author,state,review,comments,ci,conflicts,needs}],
  open_issue_total, issues:[{number,title,author,state,comments,needs}]}
--check-report <file> 驗證報告含全部 PR 編號、全部 Issue 編號（Issue #N）與 main head。
缺欄/數目不符/漏 Issue FAIL exit1（2026-12-18 漏看 Issue #88 教訓）。"""
import json,sys,argparse
REQ=["number","title","author","state","review","comments","ci","conflicts","needs"]
REQ_ISSUE=["number","title","author","state","comments","needs"]
def check(d):
    errs=[]
    for k in ["main_head","index_version","open_pr_total","prs","open_issue_total","issues"]:
        if k not in d or d[k] in (None,""): errs.append(f"缺 {k}（缺 Issue 盤點不算 sync）" if "issue" in k else f"缺 {k}")
    prs=d.get("prs",[]) or []
    issues=d.get("issues",[]) or []
    if d.get("open_pr_total") is not None and len(prs)!=d["open_pr_total"]:
        errs.append(f"open PR 數目不符：宣稱 {d['open_pr_total']} 盤點 {len(prs)}（漏看 PR）")
    if d.get("open_issue_total") is not None and len(issues)!=d["open_issue_total"]:
        errs.append(f"open Issue 數目不符：宣稱 {d['open_issue_total']} 盤點 {len(issues)}（漏看 Issue）")
    seen=set()
    for p in prs:
        for k in REQ:
            if p.get(k) in (None,""): errs.append(f"PR #{p.get('number','?')} 缺 {k}")
        if p.get("number") in seen: errs.append(f"PR #{p['number']} 重複")
        seen.add(p.get("number"))
    seen_issue=set()
    for i in issues:
        for k in REQ_ISSUE:
            if i.get(k) in (None,""): errs.append(f"Issue #{i.get('number','?')} 缺 {k}")
        if i.get("number") in seen_issue: errs.append(f"Issue #{i['number']} 重複")
        if i.get("number") in seen: errs.append(f"Issue #{i['number']} 與 PR 同號（GitHub 編號共用，分類錯誤）")
        seen_issue.add(i.get("number"))
    return errs
def table(d):
    lines=[f"main: {d['main_head']} | index: {d['index_version']} | open PR: {d['open_pr_total']} | open Issue: {d['open_issue_total']}","","| PR | 標題 | 作者 | 狀態 | review | 留言 | CI | 衝突 | 需要誰做什麼 |","|---|---|---|---|---|---|---|---|---|"]
    for p in sorted(d["prs"],key=lambda x:x["number"]):
        lines.append(f"| #{p['number']} | {p['title']} | {p['author']} | {p['state']} | {p['review']} | {p['comments']} | {p['ci']} | {p['conflicts']} | {p['needs']} |")
    lines+=["","| Issue | 標題 | 作者 | 狀態 | 留言 | 需要誰做什麼 |","|---|---|---|---|---|---|"]
    for i in sorted(d["issues"],key=lambda x:x["number"]):
        lines.append(f"| Issue #{i['number']} | {i['title']} | {i['author']} | {i['state']} | {i['comments']} | {i['needs']} |")
    return "\n".join(lines)
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("json_file"); ap.add_argument("--check-report")
    a=ap.parse_args(); d=json.load(open(a.json_file))
    errs=check(d)
    if a.check_report:
        txt=open(a.check_report).read()
        for p in d.get("prs",[]) or []:
            if f"#{p['number']}" not in txt: errs.append(f"報告漏 PR #{p['number']}")
        for i in d.get("issues",[]) or []:
            if f"Issue #{i['number']}" not in txt: errs.append(f"報告漏 Issue #{i['number']}")
        if d.get("main_head") and d["main_head"] not in txt: errs.append("報告漏 main head")
    if errs:
        print("SYNC 未完成 FAIL:"); [print("-",e) for e in errs]; return 1
    print(table(d)); print("\nSYNC 全看完成 PASS"); return 0
if __name__=="__main__": sys.exit(main())
