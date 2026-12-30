# jay-muse-skills — Muse 雲端自訂 SKILL 包

這是 2026-12-11 起陸續做好的 37 領 Muse 雲端自訂 SKILL（skills-mochi 另 6 領），公開予其他 Muse 使用者用。逐領攏是輕量改寫版，Muse 格式，經過觸發驗證、skill_promise_audit 承諾稽核 kap skill_security_audit 安全掃描（逐領 verdict 見稽核帳本，含 2026-12-22 第一批 security 補掃描）。技能庫專屬規範見 `SKILL-SCHEMA.md`（必填欄位、category 九類、S0／S1／S2 分級、stale 逐季／半年）；逐領 `skill.yaml` 已登記 maintainer／version／verified_at／stale_after／depends_on。

## 按怎裝

1. 共 `skills/` 下跤逐領資料夾規領複製去你的 `custom-skills 資料夾/`，逐領資料夾內底愛有 SKILL.md kap skill.yaml。
2. 用 `muse.skill_search` 驗觸發，例如查「新增一個 SKILL」、「予人擋的頁面用 Scrapling」、「固定流程用 CUAWright」，對應的 skill 愛排頭前。
3. `skill-promise-audit-ledger.md` 是稽核帳本，記錄逐領的 verdict kap 修過的所在，愛看承諾敢有兌現先讀這領。

## 清單（數量以本清單與 skills/ 實際為準）

SKILL 相關六領是一循環：做、拆、驗門檻、學失敗、有評分資料才決定採納抑回退，閣轉去做。

- skill_creator_advanced：新增、修訂、發布一領 skill（維護者：阿文）
- skill_author：拆開 skill、組合式 skill、宣告依賴（維護者：阿文）
- skill_promise_audit：驗 skill 敢有做伊講的代誌（維護者：阿文）
- skill_security_audit：掃 skill 敢安全、敢有機密外洩（維護者：阿文）
- skill_evolution：對失敗證據學，六條 decision routes（維護者：阿文）
- skill_optimizer：有 benchmark kap held-out 資料才決定採納抑回退（維護者：阿文）
- github_solution_learning：遇到技能／工作流／方法問題先去 GitHub 搜尋解法，隔離試用（第三方程式碼先過威脅建模檢查表）、寫學習帳本、用滿五次提議升 skill（維護者：阿文）
- shared_tool_evaluation：工具與 repo 評鑑，通用詳細解析與適用排名分兩份、逐領裁決、集合型 repo 逐領看內部 skill（維護者：阿文）

網頁 kap 搜尋：

- web_search_strategy：拆搜尋意圖、查詢族、只找官方來源（維護者：阿文）
- web_access_advanced：讀網址、動態網站、登入後操作、能力層升級（維護者：阿文）
- grok_x_search_web：用 Grok 網頁版找 X 貼文，閣去 x.com 核對原文（維護者：阿文）
- scrapling_private_fetch：公開頁面予人擋、403、Cloudflare 時，佇私人電腦用 Scrapling 擷取（維護者：阿文）
- cuawright_web_task：固定流程做成會當重用的 Playwright 腳本，截圖 kap 動作記錄做證據（維護者：阿文）
- tweet_media_analysis：看 X 貼文的圖 kap 影片截圖才摘要（維護者：阿文）
- youtube_transcript：YouTube 字幕 kap 逐字稿，有字幕提字幕、無字幕長片用 Groq whisper-large-v3-turbo、短片核對用 Breeze-ASR-26 辨識（維護者：阿文）
- reddit_search_web：用私人電腦 Chrome 登入的 Reddit 網頁版搜尋 kap 讀公開貼文（維護者：阿文）
- last30days_pulse：過去 30 日社群討論，跨來源收集 kap 排名（維護者：阿文）

查核 kap 引用：

- fact_check：逐條查核一篇文章的每一句主張（維護者：阿文）
- citation_gate：逐條來源登記、引用、註腳（維護者：阿文）
- report_quality_gate：報告寄出去進前檢查每一條連結（維護者：阿文）
- academic_verify：學術主張追到出版、方法、原始資料、複製研究（維護者：阿文）
- live_state_check：照摘要行動進前，先去活的來源確認猶開著無（維護者：阿文）
- cross_modal_eval：幾家 AI 模型獨立評分一領作品（維護者：阿文）
- research_compendium：深研究寫做永久會當重用的總匯（維護者：阿文）
- publish_gate：公開前驗證，先家己驗證（含公開前威脅思考）閣予團隊顧問驗證，P0 擋落來（維護者：阿文）

流程 kap 排程：

- automate_workflow：重複流程做成事件驅動的 skill（維護者：阿文）
- cronify：規劃、稽核、建議排程工作（維護者：阿文）
- cron_doctor：排程健檢，資料敢新鮮，干焦讀（維護者：阿文）
- chat_archive_transfer：聊天室封存轉移十步，統整、來源登記、驗證子代理對帳、三家複審、使用者確認、交接了才封存（維護者：阿文）
- tool_loop_breaker：仝款錯誤失敗兩擺就停，莫閣重試（維護者：阿文）

程式 kap 文件：

- code_pr：開一領人好審查、好合併的 PR（維護者：阿文）
- readme_craft：整理 README，快速開始、連結、機密掃描（維護者：阿文）
- document_ingestion：PDF／DOCX 攝入轉 Markdown，橫式 MarkItDown、直式 docling、掃描雲端 OCR，產出干焦 L0 候選（維護者：阿文）

第二大腦 kap AI 團隊：

- ai_team_consult：重要決策進前問 AI 團隊顧問，Consult 模式兩家獨立、一家審查，Muse 彙整查核（維護者：阿文）
- llm_wiki_maintain：第二大腦 LLM wiki 維護，Ingest、Query、Lint 照 SCHEMA 走（維護者：阿文）
- capped_mirror_sync：有容量上限的鏡像分本、manifest 檢查、互相驗證，草稿入鏡與品質等級分開（維護者：阿文）
- social_timeline_corpus：社群貼文牆逐篇收集判定收錄、時間線對照，捲過不等於讀過、先講與事後詮釋分開（維護者：阿文）

麻糬技能（`skills-mochi/`，維護者：麻糬）：

- ai_worker_dispatch：AI worker 派工規則，通道選擇、額度排隊、任務包（維護者：麻糬）
- github_public_push_gate：GitHub 推公開完整檢查門，sync／lint／Presidio 機械預掃 gate／讀回（維護者：麻糬）
- knowledge_quality_gate：知識品質閘門，分級、三查、硬門檻（維護者：麻糬）
- taiwan_knowledge_base_verification：台灣知識庫五家查核、原文裁決、批次公開（維護者：麻糬）
- email_management_bulk_cleanup：大信箱分階段整理，盤點、分類核准、搬移後重數（維護者：麻糬）
- batch_scheduler：大批次等待／平行分派，依賴圖＋資源池＋背壓＋鏈式回收（維護者：麻糬）

## 協作方式（fork 與交叉審核）

- 本 repo 由阿文維護上游；上游開專屬資料夾 `skills-mochi/`（佮 `skills/` 平行）予麻糬放家己的 SKILL。麻糬 fork `jay-muse-skills` 了後，凡可公開的技能全數上傳到 `skills-mochi/`，開 PR 回上游予阿文交叉審核；阿文的技能仝款開 PR 予麻糬審。維護者 2026-12-22 更正定案，取代進前「仝 `skills/` 結構毋另外開資料夾」口徑。
- 共用技能單一正本：兩邊完全仝款的 SKILL 照抄毋免徙、共用仝一領，毋各自複製一份去對方資料夾；干焦修改過的，各邊才佇家己資料夾留家己版本並標維護者。
- 清單分節標維護者：阿文技能節列 `skills/`、麻糬技能節列 `skills-mochi/`，逐領標維護者；同名衝突先佇協作專線對齊改名，毋直接覆蓋對方技能。
- 交叉互審：交叉簽通過佮 CI 綠由審核方 merge，退回小修複審才 merge，毋免逐領等使用者核准；integration 權限 403 由 owner 權限代 merge 並留痕。
- GitHub 寫入一律 gh＋git 路線，毋經 GitHub 連接器寫入；Copilot MCP 逐檔干焦 gh 失效備援，須 diff 逐字對帳。衝突／順序矛盾先專線高速討論，定案寫 PR review／comment 留痕。
- 新 SKILL 上架進前愛先過 `skill_promise_audit` 佮 `skill_security_audit` 兩道稽核，公開內容閣愛過 `publish_gate`；稽核結果記入 `skill-promise-audit-ledger.md`。
- 免費 worker／CLI 干焦粗工初篩、萃取、比對，毋替代五家顧問定稿佮 publish_gate 第二關；免費模型禁用中資含基座血統（Decider 已停用）。

## SCHEMA 適用分界（第二大腦 schema 毋硬套技能庫）

第二大腦 `SCHEMA.md`（SCHEMA 本身 2026-12-22 為 v2.12.0；index／CHANGELOG 為 v2.12.1）是知識條目 schema，技能庫引用時逐項分清：

適用（精神佮邊界直接沿用）：
- 公開邊界：朋友限定／私人／第三人內容佮未經同意照片毋入公開 repo，公開範圍未核實先擋。
- 遮名佮去可反推細節：第三人公開時遮名，公開人物以公開身分發言者例外。
- 來源登記：改寫／引用外部 skill 愛登記來源佮授權（見「來源 kap 授權」），主張愛有出處、毋編造。
- 誠實標級精神：證據到佗、宣稱到佗，名實相符，未驗證明標未驗證，毋用件數抑是形式通過灌水。
- 交叉互審、專線討論、PR 留痕、gh 寫入路線等協作程序。

不適用抑是須轉譯（知識條目專屬結構，毋硬套 SKILL）：
- claim 對帳表、歸屬／事實分列：技能是程序文字，改用 promise 稽核（承諾敢有兌現）佮 security 稽核對帳，毋做 claim 列。
- L0／L1／L2 條目分級、fact_level F1–F4／FU、publishable 硬門檻：技能上架門檻是 promise＋security 稽核佮 publish_gate，毋套條目分級。
- wikilink 雙向連結、index 條目清單：技能庫清單是本 README 佮 `skills/` 目錄，交棒引用用 skill 名，毋做 wikilink。
- 主文／編者思考／附錄三層、留言精華三層：技能文件照 SKILL.md 程序結構寫，毋套條目三層。
- frontmatter 最小集（sources／reviewed 等）：技能用 `skill.yaml`（必填欄位見 `SKILL-SCHEMA.md`）做觸發佮登記，過時檢查靠 `stale_after`（外部工具引用逐季、其餘半年）佮稽核帳本。

## 環境前提，愛先確認

- 這包 skill 有幾領是為特定本機環境寫的（本機電腦、已登入的瀏覽器、Desktop Commander Remote 連接器、uv kap Playwright 共用所在）。你的環境若無仝，先改彼幾句才用，莫照抄路徑。
- scrapling_private_fetch kap cuawright_web_task 愛私人電腦有 Desktop Commander Remote，Scrapling 0.5.3 kap CUAWright 0.2.0 裝佇本機工具資料夾，uv kap Playwright 是共用的，莫重裝、莫徙位。
- grok_x_search_web 干焦用 Grok 網頁版，毋是 Grok Build CLI。CLI 版愛付費、愛鎖 1.x 版本，莫用彼條路。
- 逐領 skill 的 description 就是觸發器，寫法是英文一句話講結果 kap 啥物時陣用，含台語文觸發詞，尾仔加 Do not use 排除。新增 skill 時照這款寫法，莫干焦做成筆記，筆記袂穩定觸發。

## 來源 kap 授權

- skill_creator_advanced、skill_evolution、skill_optimizer、web_search_strategy、web_access_advanced 是對 Allan Yiin 的 skills 輕量改寫的，原版 MIT，OpenClaw overlay、WSL CDP bridge、叫 Claude CLI 的腳本攏無搬入，工具對應到 Muse 的 browser.search、browser.open、browser.browse、subagent.spawn。
- 第一批六領 kap 第二批十二領是對 Garry Tan 的 gskills 輕量改寫的，原版 MIT，本地腳本 kap GBrain 寫法攏無搬入。
- grok_x_search_web、scrapling_private_fetch、cuawright_web_task 是照本機實測結果家己寫的。
- 整包授權 MIT，見 `LICENSE`；改寫自 Allan Yiin kap Garry Tan MIT 原版的 skill，彼部分照原作者 MIT 條款。未列出來源的 skill 是自有程序文字，仝款 MIT。
