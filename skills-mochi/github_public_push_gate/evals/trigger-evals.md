# Trigger evals（2026-12-16 建立時驗證）

## 直接觸發（應觸發）
1. 「這批 10 件好了，推公開開 PR」→ 觸發（推公開/開 PR）
2. 「批次 4 送阿文審查前先檢查」→ 觸發（批次送審/送阿文審查）
3. 「publish_gate 跑完就 push 上去」→ 觸發（publish_gate/push 公開）
4. 「PR 被退回，修正 push 同一分支」→ 觸發（修正 push 同一分支）

## 間接觸發（應觸發）
5. 「公開批次 staging 備好了」→ 觸發（公開批次 staging）
6. "open a PR for the public batch" → 觸發（open a PR/public batch）

## 不該觸發
7. 「私人 repo 推一下 index 更新」→ 不觸發（私人 repo，description 明列不用於）
8. 「幫我查這篇報告連結會不會點」→ 不觸發（report_quality_gate）
9. 「這個程式修正開 PR 給人 review」→ 不觸發（code_pr）
10. 「雲端準備下一件珍藏 prep」→ 不觸發（私人草稿/雲端準備）

## 功能 eval
- 正常：lint 腳本跑 PR #9 修正後 9 篇 → FAIL 0、WARN 4（出處段只寫連結見 sources），exit 0。
- 失敗：刪 sources type + 刪出處與回訪段的複本 → FAIL 2（缺 type、缺出處段），exit 1。
- 邊界：出處段「連結見 sources」無 http → WARN 不擋；完全無連結 → FAIL。

## 驗證方式
- muse.skill_search 以「推公開 開 PR 批次送審」等 query 檢索，本 skill 應在結果前列。
- lint 腳本實際命令與輸出見建立回報。

## SCHEMA 版本 eval（2026-12-16 使用者指出後補）
- 新詞彙通過：SCHEMA categories 表新增詞彙（如 `taiwan-music`）後，lint --schema 用新版 SCHEMA 檢查含該詞的筆記 → 通過；舊寫死集合會誤擋（已移除寫死集合）。
- 未 sync 擋下：lint 未帶 --schema/--rules，或 SCHEMA 版本讀不到/抽取失敗 → 警告「版本不明」exit 2，不 lint、不放行。
- 順序：sync fork 讀回 head 與版本 → 現抽規則 → lint；sync 失敗/fork 落後 → 停下回報。

## 推前自驗 L2 串接（2026-12-17 使用者硬門檻）
- 順序：sync → lint+自驗 → FAIL 0 才 push；自驗未過禁止 push，無繞道旗標，自驗模組缺失 exit 2。
- 失敗：七類問題範例（F2 灌水/status 矛盾/FB 個人/prep 佇列/independent 同機構/fact_level/覆蓋率100%）lint exit 1，FAIL 清單帶 [自驗:<類別>] 標籤。
- 正常：修正版（粉專回訪 WARN 登記）lint FAIL 0 exit 0。實測腳本 knowledge_quality_gate/scripts/test_self_check_l2.py。
