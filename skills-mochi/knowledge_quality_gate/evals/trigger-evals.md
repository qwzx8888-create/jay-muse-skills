# knowledge_quality_gate evals

## 觸發
- 直接：「這 3 篇重寫好，驗收看敢會當公開」→ sync 後 SCHEMA 現抽 + validate + 三查 + 硬門檻逐篇。
- 直接：「這篇敢有達標」→ L×F 分級 + claim 對帳覆蓋率。
- 間接：「佇列這批 done，推公開」→ 先分 done/publishable，未過擋下，轉 github_public_push_gate。
- 間接：「批次5擴寫好轉 ready」→ 每批 3 篇驗收，簽核交叉簽。

## 不觸發
- 「臉書連結登記入佇列」→ L0 登記免三查。
- 「只查這條主張真假」→ fact_check。
- 「公開前隱私檢查」→ publish_gate。
- 「私人草稿整理」→ 不分級不公開。

## 功能
- 正常：蔡阿信篇（8 sources 含機構、主文長、查核比對表）→ 無 FAIL，WARN 列分級欄位/independent/claim 表格式待補（接近範本、未簽核不稱 publishable）。
- 失敗：批次5短摘要篇（主文 <500 或 sources 不足/缺附錄）→ FAIL 擋下停 L1。
- 邊界：未帶 --schema → exit 2 擋下，不用舊標準；SCHEMA 無品質關鍵詞 → exit 2。
- 邊界：短條目 600 字但 claim 全覆蓋、2 獨立來源、對照表齊、附錄豁免+簽核 → 可 L2（人工判定，腳本 WARN 不 FAIL）。

## 推前自驗 L2（2026-12-17 使用者硬門檻）
- 觸發：「推公開前先自驗」「這篇敢會當自驗 L2」→ validate --self-check-l2，七類 FAIL 清單 + 形式 L2 候選判定，自驗通過不稱 publishable。
- 功能壞範例：含 F2 灌水/status 矛盾/FB 個人連結/prep 佇列用語/independent 同機構/fact_level 灌水/覆蓋率100% 七類 → validate 與 lint 皆 exit 1 擋下（scripts/test_self_check_l2.py 自動化實測）。
- 功能修正版：L2/publishable/active 一致、F2 雙獨立、fact_level=最弱、粉專回訪 WARN 登記 → FAIL 0 exit 0。
- 邊界：粉專/社團 permalink/數字ID貼文連結 = WARN 登記不擋；個人頁/profile = FAIL。
- 實例：蔡阿信範本 staging（修正前）自驗 FAIL 8：F2 列 #4/#10/#16/#18 單源、L1+publishable:false 卻 active、fact_level F2 vs 主文最弱 FU、覆蓋率100% 措辭。
