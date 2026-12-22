# LLM Wiki 維護（第二大腦）

2026-12-12 經 AI 團隊諮詢修訂、使用者 拍板後安裝；規範以公開 repo `SCHEMA.md` 現行版為準（SCHEMA 本身 2026-12-22 為 v2.12.0，index／CHANGELOG 為 v2.12.1；版號查 index 頁首，莫佇遮寫死），本 skill 引用 SCHEMA 章節、毋複述副本，SCHEMA 改版時同步檢查本 skill 引用敢猶正確。

## 這領 skill 做什麼、不做什麼

- 做：維護第二大腦（公開 repo `jay-second-brain`，純 Markdown + git 唯一真相）的三件事——Ingest（攝入新來源）、Query（依知識庫回答）、Lint（健康檢查）。規範以 repo 內 `SCHEMA.md` 為準，本 skill 是執行程序。
- 不做：不把 agent 記憶自動寫入知識庫；不做無人把關的背景自動改寫；不抄 GPL/AGPL 專案程式碼；不把版權全文、私人材料、憑證、公司資料寫入公開 repo；不以投票決定真相。

## 觸發與不觸發

- 觸發：「把這篇加進第二大腦」「攝入這個來源」「查第二大腦」「第二大腦裡有沒有…」「跑第二大腦 lint／健檢」「補 frontmatter／wikilinks」「更新 index／log」。
- 不觸發：一般網頁搜尋（用 web_search_strategy）、深研究總匯（用 research_compendium）、單一主張查核（用 fact_check）、台語文生產本身（走 Taigi Production 規則，產出再經本 skill 攝入）。

## 前置檢查（每次先做）

1. 讀 repo 的 `SCHEMA.md`、`purpose.md`、`index.md`（本機副本、GitHub 連接器抑是 gh 讀取；副本可能落後，寫入前以遠端為準）。GitHub 寫入一律 gh＋git 路線（2026-12-22 定版），毋經連接器寫入；Copilot MCP 逐檔干焦 gh 失效備援，須 diff 逐字對帳。
2. 確認真相層方向：GitHub Markdown 是真相，Notion/NotebookLM 是鏡像；鏡像內容要進知識庫必須走查核閘門。
3. 批次寫入先預覽 diff 給 使用者 確認；走 PR、不直接推 main；git commit 是回復點。

## Ingest 流程

輸入：來源（網址、PDF、EPUB、音訊、AI 團隊回答、查詢綜整）。
輸出：新增或更新的 wiki 頁 + index.md 更新 + log.md 一筆 + PR。

1. **登記來源**：先進 inbox 或在頁面 sources 登記（url、title、accessed 日期）。版權全文只登記不入庫；大檔放私人區。
2. **轉檔**（需要時）：PDF/Office/EPUB 用 MarkItDown 轉 Markdown（離線內建轉換，不碰付費雲端路）；影音走既有 yt-dlp/ASR 分工。轉檔產物是材料，不是知識頁。
3. **開原文查核**：逐項主張對原文確認，列來源連結；AI 團隊回答必須開其所引原文，不採信轉述。矛盾並列各自來源，不投票、不自動調和。
4. **寫頁**：依 SCHEMA frontmatter 最小集（title/type/aliases/categories/sources/reviewed/status/stale_after/lang（BCP 47））；主張就近附來源；快變事實加 stale_after；台語文頁 lang: nan-TW 並註明 Hanlo 書寫策略 並守 Eng→Taigi Hanlo 規則，分析頁用台灣正體字。
5. **連連結**：加 wikilinks 連相關頁，被連頁面補反向連結或在 log.md 記待補；同義異名只留正名。
6. **更新 index 與 log**：index.md 加列；logs/YYYY-MM.md 追加 `## [日期] ingest | 標題`（log.md 只記重大決策），記來源、頁面、查核者。
7. **驗證**：跑 Lint 清單（下節）於本次異動頁面；diff 預覽給 使用者；確認後開 PR。

失敗處理：來源打不開或查核不過——停在 inbox 並標待查，不寫入知識頁、不編造 sources。sources 補不齊標 `sources: []` 並在內文說明。

## Query 流程

輸入：問題。輸出：附來源連結的回答，或明說查不到。

1. 先讀 index.md 找相關頁，再讀頁面全文；不憑記憶或摘要回答。
2. 回答每個關鍵主張附頁面與原始來源連結；頁面 status 為 superseded/retired 或 stale_after 已過期時，明確警告並優先找新頁。
3. 知識庫沒有的，明說沒有；需要外部查證時交 web_search_strategy/fact_check，查證結果經 使用者 同意才走 Ingest 晉升為 synthesis 頁（記憶進知識層的唯一閘門）。

## Lint 流程

輸入：範圍（全庫或指定批次）。輸出：問題清單報告 + 修正 PR 草案，不直接改 main。

檢查項：斷鏈（wikilink 指向不存在頁）、孤兒頁（無入邊且不在 index）、缺 sources、reviewed 缺失或 stale_after 已過期、frontmatter 格式錯誤、簡體字混入/Hanlo 規則違反、公開 repo 誤入私人資訊（帳號、路徑、公司資料、憑證）、index 與實際檔案不一致、log 缺筆。
結果記 logs/YYYY-MM.md 一筆 lint；修正分批 PR，每批一個主題。

## 輸出契約

每次執行回報依序：結論（做了什麼）、證據（來源連結與查核紀錄）、修改內容（檔案與 diff 摘要）、驗證結果（lint 檢查項通過/失敗）、剩餘風險（未確認、待查、待 使用者 決定）。

## Eval 例子（安裝前驗證用）

- 直接觸發：「把這篇台語辭典介紹加進第二大腦」→ 走 Ingest，登記來源、查核、寫頁、PR。
- 間接觸發：「我們之前查過 gbrain 圖譜的結論是什麼？」→ 走 Query，先讀 index 再讀頁，附來源回答。
- 不該觸發：「幫我搜尋今天的新聞」→ 不用本 skill，交搜尋類 skill。
- 邊界：「把這本書全文放進第二大腦」→ 拒絕全文入庫，改登記來源加查核後知識頁，說明版權邊界。
- 失敗：來源連結打不開 → 停 inbox 標待查，回報未確認，不編造。

## 交棒規則

- 主張查核交 fact_check；引用登記交 citation_gate；報告連結檢查交 report_quality_gate；深研究交 research_compendium。
- skill 本身要改版交 skill_evolution 決策、skill_creator_advanced 實作；有評分資料才交 skill_optimizer。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## SYNC 全掃清單（2026-12-17 定、2026-12-22 擴大，與 SCHEMA 現行版同口徑）

收到「SYNC 看最新更新」或任何同步／接手／交叉簽任務，**先全掃、再處置**，不得只看專線提到那領、最新那領，或自己開的那領。回報「等對方／猶未回覆／open 賰幾領」進前若距上擺查證已經一段時間，愛先重掃，早起結論袂當沿用到暗時：

1. **open PR 佮 open Issue 全列**：`jay-second-brain` 與 `jay-muse-skills` 兩領 repo 的全部 open PR 佮 open Issue 全掃（分頁掃到空為止），逐領列編號、標題、作者、head／base、更新時間，佮上擺水位比 updated_at／head／留言數，有變就開來讀；水位了後 merge／close 的 PR 佮 Issue 嘛愛掃新留言（無水位看最近 7 日）；0 領也要明寫 0，不得省略。
2. **review／comment 全查**：逐領查 reviews、issue comments、review comments（含未解決 thread，分頁查完），讀最新結論與未回覆缺口；標題熟、自己開的、draft 都不得跳過。
3. **逐領處置**：逐領須有一個處置——merge（附簽核結論與證據）／修正後簽（列缺口）／暫不 merge（理由、下一步、負責人）／已被取代關閉（指取代的 PR 與 merge commit）／待作者回覆／待維護者決定。無處置 = SYNC 未完成。
4. **無漏領確認**：結尾對帳「開掃 N 領 = 處置 N 領」，兩邊編號逐領對；收尾前再重掃一次 open PR 佮 open Issue，SYNC 期間新開的加入清單處置；對不起來就停下來回報，不得宣稱同步完成。每日 SYNC 了後兩邊各送盤點摘要（SYNC 時間、main head、index／SCHEMA 版本、全部 open PR、全部 open Issue、fork 落後）佇協作專線對照，有落差才處理、無落差安靜。
5. **留痕**：清單與逐領處置寫入相關 PR 的 review／comment（跨 repo 彙總寫在主 PR）；衝突／順序矛盾先佇協作專線高速討論對齊，定案才寫 PR 留痕，專線討論毋取代留痕；未查的明標未查，未查不等於沒問題。與 SCHEMA 同口徑（`knowledge_quality_gate` 技能猶未上架公開技能庫，上架進前引用愛標明未上架），改一處須同步檢查引用處。交叉互審：阿文開的 PR 予麻糬審、麻糬開的予阿文審，交叉簽通過佮 CI 綠由審核方 merge，integration 403 由 owner 權限代 merge 留痕。
