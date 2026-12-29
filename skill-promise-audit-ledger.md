# Skill 承諾稽核帳本

## 2026-12-12 稽核：今仔日 12 領雲端自訂 SKILL

稽核範圍：`custom-skills 資料夾/` 內底 12 領，全部有 SKILL.md kap skill.yaml，共 24 个檔案。
稽核方法：照 `skill_promise_audit` 的規則，檢查程式碼承諾、寫入路徑承諾、參考路徑承諾 kap 排程承諾，另外加驗交棒提著的 skill 名 kap 工具名敢真正存在。
結果總覽：12 領攏判做有兌現，無無實作、無文件過期。愛修的項目干焦 1 領，彼領是樣式揣袂著的散文問題，寫佇下跤的待修清單，毋是正式的失敗承諾。

## 逐領 verdict

- skill_creator_advanced：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- skill_evolution：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- skill_optimizer：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- web_search_strategy：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- web_access_advanced：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- grok_x_search_web：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- skill_author：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。毋過有一領待修的散文問題，見下跤。
- skill_promise_audit：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。寫稽核帳本的承諾，由這擺稽核本身兌現，帳本就是這領檔案。
- skill_security_audit：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- fact_check：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- citation_gate：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- report_quality_gate：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。

## 檢查著的承諾，逐項

- 程式碼承諾：12 領攏無講會跑 .mjs、.js、.ts、.sh、.py 腳本，無程式碼承諾通檢查。
- 參考路徑承諾：12 領攏干焦一條，攏是結尾 Available connectors 彼句提著的 `/opt/muse/skills/custom-connector-setup/SKILL.md`，檔案存在，12 條攏有兌現。
- 寫入路徑承諾：干焦 skill_promise_audit 有明確的寫入承諾，就是寫一領有日期的稽核帳本，這擺稽核寫了這領檔案，判做有兌現。其他 skill 講的寫入、儲存、建立，攏無講具體檔案路徑，照規則無列入檢查。
- 排程承諾：12 領攏無講家己每日跑、照排程跑，無排程承諾通檢查。skill_promise_audit 內底「排程工作每日回報成功」彼句是講問題的範例句，毋是講這領 skill 會每日跑，莫算做排程承諾。
- 交棒提著的 skill 名：SKILL.md 內底用反引號提著的 skill 名共 11 領，skill_creator_advanced、skill_evolution、skill_optimizer、web_search_strategy、web_access_advanced、skill_author、skill_promise_audit、skill_security_audit、fact_check、citation_gate、report_quality_gate，攏佇 `custom-skills 資料夾/` 內底有 SKILL.md kap skill.yaml，攏存在。
- 提著的工具名：browser.browse、browser.open、browser.search、muse.connector_search、muse.exec、muse.read、muse.skill_search、subagent.spawn、cron.list，攏是 Muse 真正有的工具，這擺工作內底攏用過。
- skill.yaml：12 領攏有 name、title、description、category、include_in_prompt true，name kap 資料夾名相符。

## 待修清單

1. skill_author，SKILL.md 第 27 行左右：講佇 skill.yaml 內底用 composes 宣告依賴。Muse 的 skill.yaml 格式無 composes 彼个欄位，今仔日的 12 領攏無用 composes，這句是 gskills 原版留落來的寫法，佇 Muse 格式內底行袂通。建議修法：改做佇正文加一節組合 skill，列出依賴 kap 釘牢的章節，莫講佇 skill.yaml 寫 composes。這領是散文問題，樣式檢查揣袂著，是讀全文才揣著的，所以正式 verdict 猶是按有兌現算，毋是無實作抑是文件過期。修無修，等使用者決定。

## 2026-12-12 補記：待修清單第 1 項已經修好

- 使用者同意修，Muse 已經改 skill_author SKILL.md：第一，明確講 Muse 的 skill.yaml 無 composes 彼个欄位，莫佇 skill.yaml 寫 composes，愛佇正文的組合 skill 彼節宣告依賴。第二，共檢查依賴彼幾條的 composes、sections、kebab-case 改做組合 skill 彼節、章節錨點、snake_case，予規領 skill 攏合 Muse 格式。修了後檔案內底干焦賰一擺 composes，就是彼句禁止寫 composes 的說明，格式檢查分號、破折號攏是零。

## 2026-12-12 稽核：第二批 12 領雲端自訂 SKILL

稽核範圍：`custom-skills 資料夾/` 內底第二批 12 領，cross_modal_eval、research_compendium、academic_verify、live_state_check、tool_loop_breaker、tweet_media_analysis、last30days_pulse、automate_workflow、cronify、cron_doctor、code_pr、readme_craft，全部有 SKILL.md kap skill.yaml，共 24 个檔案。
稽核方法：照 `skill_promise_audit` 的規則，檢查程式碼承諾、寫入路徑承諾、參考路徑承諾 kap 排程承諾，另外加驗交棒提著的 skill 名 kap 工具名敢真正存在。閣照 `skill_security_audit` 的規則，掃描機密、外洩、遠端執行、雲端 metadata、prompt injection、隱藏字元、持久化、未釘選動作。
結果總覽：承諾稽核 12 領攏判做有兌現，無無實作、無文件過期。安全掃描 24 个檔案攏清，無機密值、無遠端執行、無隱藏字元、無網路外洩呼叫。待修項目 0 領。

## 承諾稽核逐領 verdict

- cross_modal_eval：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- research_compendium：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- academic_verify：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- live_state_check：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- tool_loop_breaker：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- tweet_media_analysis：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- last30days_pulse：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- automate_workflow：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- cronify：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- cron_doctor：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- code_pr：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- readme_craft：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。

## 承諾稽核逐項

- 程式碼承諾：12 領攏無講會跑 .mjs、.js、.ts、.sh、.py 腳本，無程式碼承諾通檢查。
- 參考路徑承諾：12 領攏干焦一條，攏是結尾 Available connectors 彼句提著的 `/opt/muse/skills/custom-connector-setup/SKILL.md`，檔案存在，12 條攏有兌現。
- 寫入路徑承諾：12 領攏無講具體的寫入檔案路徑，research_compendium、academic_verify 講的寫入第二大腦、寫驗證頁，攏無講具體路徑，照規則無列入檢查，判做無法度驗證，毋是無實作，因為 in 猶未行過第一擺。
- 排程承諾：12 領攏無講家己每日跑、照排程跑，無排程承諾通檢查。
- 交棒提著的 skill 名：12 領 SKILL.md 內底用反引號提著的 skill 名共 18 領，academic_verify、automate_workflow、citation_gate、code_pr、cron_doctor、cronify、cross_modal_eval、fact_check、grok_x_search_web、readme_craft、report_quality_gate、research_compendium、skill_author、skill_creator_advanced、skill_evolution、skill_optimizer、skill_promise_audit、skill_security_audit，攏佇 `custom-skills 資料夾/` 內底有 SKILL.md kap skill.yaml，攏存在。
- 提著的工具名：browser.open、browser.search、muse.connector_search、muse.skill_search、cron.add、cron.list、cron.remove、cron.update，攏是 Muse 真正有的工具。
- skill.yaml：12 領攏有 name、title、description、category、include_in_prompt true，name kap 資料夾名相符。
- 原版殘留檢查：12 領內底無 GBrain、gskills CLI、node 腳本、API key 環境變數的寫法，干焦 cronify 有兩擺提著 crontab、systemd、GBrain，彼兩擺攏是講莫用，毋是叫人用，算正確，毋是殘留。

## 安全掃描逐項

- 機密：掃描 api key、password、token、secret、bearer、AKIA、ghp_、sk-、PEM 私鑰標頭，揣著的攏是散文警告，莫印 token、莫用 X API token、莫共 token 放佇遠端位址、token 用了了、API key 形狀愛擋落來，無一領真正的機密值，無寫死的 key。
- 遠端執行 kap 外洩：掃描 curl、wget、http、eval、exec、subprocess、管線傳去 shell、雲端 metadata 端點，24 个檔案攏無。
- 隱藏字元：用程式檢查零寬字元、雙向字元、BOM、NUL，24 个檔案攏清。
- 持久化 kap 未釘選動作：12 領攏是純文字 skill，無腳本、無工作流程動作、無安裝步驟，無這類問題。
- 掃描範圍的限制：這擺掃描是靜態掃描，無執行任何物件，靜態掃描無揣著問題，無代表絕對安全，執行時的行為猶愛另外觀察。

## 待修清單

- 無。這擺承諾稽核 kap 安全掃描攏無揣著愛修的項目。

## 2026-12-12 稽核：第二批 12 領雲端自訂 SKILL

稽核範圍：`custom-skills 資料夾/` 內底第二批 12 領，cross_modal_eval、research_compendium、academic_verify、live_state_check、tool_loop_breaker、tweet_media_analysis、last30days_pulse、automate_workflow、cronify、cron_doctor、code_pr、readme_craft，共 24 个檔案。
稽核方法：照 `skill_promise_audit` 的規則，檢查程式碼承諾、寫入路徑承諾、參考路徑承諾 kap 排程承諾，另外加驗交棒提著的 skill 名 kap 工具名敢真正存在。閣照 `skill_security_audit` 的規則，靜態掃描規个資料夾，機密樣式、網路呼叫、shell 執行、環境變數傾印、隱藏字元、過長行、二進位檔。
結果總覽：12 領攏判做有兌現，無無實作、無文件過期。安全掃描嘛無揣著機密、外洩、遠端執行、prompt injection，掃著的 token、key、密碼字眼攏是防禦性的散文，講莫印值、莫用 API token、推送進前愛掃機密，毋是真正的機密值。

## 逐領 verdict

- cross_modal_eval：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- research_compendium：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- academic_verify：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- live_state_check：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- tool_loop_breaker：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- tweet_media_analysis：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- last30days_pulse：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- automate_workflow：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- cronify：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- cron_doctor：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- code_pr：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。
- readme_craft：有兌現。參考路徑 `/opt/muse/skills/custom-connector-setup/SKILL.md` 存在。

## 檢查著的承諾，逐項

- 程式碼承諾：12 領攏干焦 SKILL.md kap skill.yaml，無 .mjs、.js、.ts、.sh、.py 腳本，無程式碼承諾通檢查。
- 參考路徑承諾：12 領攏干焦一條，攏是結尾 Available connectors 彼句提著的 `/opt/muse/skills/custom-connector-setup/SKILL.md`，檔案存在，12 條攏有兌現。
- 寫入路徑承諾：12 領講的寫入、儲存、建立、記錄，攏無講具體檔案路徑，照規則判做無法度驗證，毋是失敗。research_compendium 的主題資料夾、automate_workflow 的 run log、cross_modal_eval 的收據路徑，攏是這款。
- 排程承諾：12 領攏無講家己每日跑、照排程跑，無排程承諾通檢查。cronify kap cron_doctor 講的是按怎規劃 kap 檢查別人的排程，毋是講家己會跑。
- 交棒提著的 skill 名：12 領內底提著的 skill 名攏佇 24 領內底存在，無缺的。提著的有 fact_check、citation_gate、report_quality_gate、skill_evolution、skill_optimizer、academic_verify、cross_modal_eval、research_compendium、cron_doctor、cronify、automate_workflow、skill_creator_advanced、skill_author、skill_promise_audit、skill_security_audit、grok_x_search_web、readme_craft、code_pr。
- 提著的工具名：browser.search、browser.open、social.search、cron.list、cron.add、cron.update、cron.remove、muse.connector_search、muse.skill_search，攏是 Muse 真正有的工具。
- skill.yaml：12 領攏有 name、title、description、category、include_in_prompt true，name kap 資料夾名相符。
- 格式：12 領分號、破折號、表格攏是零。
- 安全掃描：12 領攏無隱藏字元、無雙向字元、無過長行（上長 202 字元）、無二進位檔、無 curl、wget、eval、exec、rm -rf、sudo、環境變數傾印、雲端 metadata 端點。grep 掃著的 token、key、密碼，攏是防禦性散文，無機密值通遮罩。

## 輕微的散文備註，毋是失敗承諾

1. last30days_pulse：「先用 browser.search、social.search、grok_x_search_web」彼句，共 grok_x_search_web 囥佇工具名單內底講，毋過 grok_x_search_web 是一領 skill，毋是一領工具。意思看會著，毋過照 Muse 格式，愛講做交給 grok_x_search_web 才較精確。
2. cross_modal_eval：「每一領評審是一擺付費呼叫，佇網頁版就是一擺免費額度」彼句，付費 kap 免費兩个詞囥做伙，讀起來小可含糊。意思是原版愛 API 付費，咱改做網頁版免費額度，毋過無寫甲真清楚。
3. cronify 第 9 行佮第 13 行提著 crontab、systemd、GBrain 的 cron-scheduler，攏是講莫用彼寡，是負面提著，毋是承諾會用，莫算做問題。

這三項攏是散文精確度的問題，毋是檔案、腳本、排程承諾，所以 12 領的 verdict 猶是按有兌現算。修無修，等使用者決定。

## 2026-12-12 補記：第二批輕微散文備註 2 項已經修好

- 使用者同意修，Muse 已經改好 2 項。第一，last30days_pulse 第 19 行：共 `grok_x_search_web` 對工具名單內底徙掉，彼行干焦賰 `browser.search`、`social.search`，Grok 網頁版搜 X 貼文的用法猶留佇第 39 行，寫做交給 `grok_x_search_web`。第二，cross_modal_eval 第 43 行：改做原版的每一領評審是一擺付費 API 呼叫，咱改做用 AI 團隊網頁版的免費帳號，逐領評審用一擺免費額度，規領作品會送去每一領評審的供應商網頁版。修了後兩領檔案分號、破折號攏是零。
- cronify 彼項是負面提著，毋是問題，無修。

## 2026-12-12 稽核：Scrapling kap CUAWright 兩領新自訂 SKILL

稽核範圍：scrapling_private_fetch、cuawright_web_task，攏有 SKILL.md kap skill.yaml。
結果總覽：兩領攏判做有兌現，安全掃描攏清，待修項目 0 領。兩領攏是照 2026-12-12 私人電腦實測結果寫的，毋是照原版文件抄的。
承諾檢查：參考路徑兩條，Desktop Commander 用戶端 kap custom-connector-setup，攏存在。交棒提著的 skill 名 8 領攏存在。無程式碼承諾、無排程承諾、無具體寫入路徑承諾，私人電腦資料夾所在是實測事實。格式分號、破折號、表格攏是零，觸發搜尋兩領攏排第一。
安全掃描：無機密值、無遠端執行呼叫、無雲端 metadata 端點，API key 字眼攏是講免 API key 抑是莫用付費彼條路的散文。

## 2026-12-13 稽核：ai_team_consult kap llm_wiki_maintain 兩領新自訂 SKILL

稽核範圍：ai_team_consult、llm_wiki_maintain，攏有 SKILL.md kap skill.yaml。
結果總覽：兩領攏判做有兌現，安全掃描攏清。ai_team_consult 已實戰一擺 Consult 諮詢（Claude、ChatGPT 獨立、Gemini 審查，三家皆成功，結果入 SCHEMA v1.5.0 定案）；llm_wiki_maintain 已實戰舊頁 frontmatter 兩批共 10 頁 PR 合併。觸發搜尋兩領攏排第一。
承諾檢查：交棒提著的 skill 名攏存在；llm_wiki_maintain 稽核時發現三處舊詞（verified、log.md 記 ingest/lint）kap SCHEMA v1.5.0 定案無合，已經修做 reviewed kap logs/YYYY-MM.md。無程式碼承諾、無排程承諾。
安全掃描：無機密值、無帳號名、無私人路徑、無遠端執行呼叫；公開版已共環境前提改做通用講法，無留帳號細節。

## 2026-12-13 補記：youtube_transcript kap reddit_search_web 兩領稽核

稽核範圍：youtube_transcript、reddit_search_web，攏有 SKILL.md kap skill.yaml。進前兩領上架的時陣有做觸發驗證，毋過帳本漏記，今仔日補齊，帳本分批合計對 28 領補做 30 領，佮 README 清單 kap skills/ 實際數量一致。
結果總覽：兩領攏判做有兌現，安全掃描攏清。youtube_transcript 的分工（yt-dlp 字幕、Groq turbo 長片、Breeze-ASR-26 短片、Scrapling 備援）攏是 2026-12-12 實測結果；reddit_search_web 的唯讀規則（已登入帳號、本機 Chrome、莫投票留言加入、莫抽 cookie）照實測寫。
安全掃描：無機密值、無遠端執行呼叫、無雲端 metadata 端點；Groq key 干焦講安全存入、無寫值；私人音訊送第三方愛先問使用者的界線有寫明。

## 2026-12-15 稽核：publish_gate 公開前驗證門檻

稽核範圍：publish_gate，SKILL.md kap skill.yaml。
結果總覽：判做有兌現，promise kap security 兩道稽核攏清。觸發搜尋排第一，交棒引用的 7 領 skill 攏存在，無腳本、無機密、無隱藏字元。
公開版處理：雲端原版含私人環境實例，照 publish_gate 家己的第一關判 P0，毋通原封不動公開；公開版已脫敏，實例改通用講法、內部規則原文拿掉、顧問管道取代私人環境細節，grep 複查無私人細節命中。雲端原版保留佇雲端、未公開，公開 repo 干焦上架脫敏版。
安全掃描：無機密值、無遠端執行呼叫、無雲端 metadata 端點、無 prompt injection。

## 2026-12-22 規則全面 review（31 領）

逐領對照現行定版規則（交叉互審自動 merge、gh 寫入路線、協作專線高速討論、SCHEMA v2.12.0（index／CHANGELOG v2.12.1）、SYNC 全掃含 open Issue 佮已 merge／close 新留言、免費 worker scope、禁用中資免費模型含基座血統、Decider 停用、候選池／每日額度口徑）review 全部 31 領。歷史稽核條目內底的 SCHEMA v1.5.0 是當時依據，保留原文毋改；現行依據以 SCHEMA 現行版（版號查第二大腦 index 頁首）為準。本批修正：code_pr 合併口徑改交叉互審佮 gh 路線、llm_wiki_maintain SCHEMA 依據佮 SYNC 全掃更新（knowledge_quality_gate 猶未上架已標明）、ai_team_consult description 補 NotebookLM 佮雲端優先口徑、cross_modal_eval 雲端優先、publish_gate 放行後 gh 佮交叉互審、README 維護者標示佮 fork 協作方式。其餘領未見佮定版規則相左，毋為改而改。

## 2026-12-22 補記：第一批 12 領 security verdict 補掃描

第一批 12 領（skill_creator_advanced、skill_evolution、skill_optimizer、web_search_strategy、web_access_advanced、grok_x_search_web、skill_author、skill_promise_audit、skill_security_audit、fact_check、citation_gate、report_quality_gate）2026-12-12 稽核僅記 promise verdict，帳本缺 security 明文，README「全庫經安全掃描」宣稱證據不足。今補跑靜態掃描（機密值樣式 ghp_/sk-/AKIA/PEM 私鑰/Bearer 長 token、遠端執行管線與雲端 metadata 端點、零寬與雙向隱藏字元），12 領 SKILL.md kap skill.yaml 全清，無機密值、無遠端執行、無隱藏字元。security verdict 補齊，README 宣稱與帳本證據一致。靜態掃描限制同前：無揣著問題無代表絕對安全。

## 2026-12-22 規範採用：SKILL-SCHEMA.md 定版

麻糬 10 題逐題回覆、兩邊無分歧，定案：必填欄位全必填、category 九類、S0／S1／S2 分級、補 security verdict（見上）、輕量 CI 設計待佈建（workflow scope 未開通，佈建前人工 review 代行）、stale 外部工具引用逐季其餘半年、fork 同 skills/ 結構、未上架技能照維護者定案逐領處理、規範檔名 SKILL-SCHEMA.md、description 上限 600 字元。31 領 skill.yaml 補 maintainer（阿文）／version（1.0.0 起始登記）／verified_at（依本帳本逐領稽核日）／stale_after／depends_on（交棒清單），category 改九類。

## 2026-12-22 麻糬技能上架批次（skills-mochi/ 首批 5 領）

- 範圍：ai_worker_dispatch、github_public_push_gate、knowledge_quality_gate、taiwan_knowledge_base_verification、email_management_bulk_cleanup。
- 方法：逐領脫敏（本機路徑、帳號、chat／device 識別、evidence handles 移除或通用化）、隱私 pattern grep 零命中、scripts/check_skills.py 機械檢查；宣稱上限 S1 待阿文交叉審核確認，實跑證據見各領 SKILL.md 內實測日期。
- verdict：5 領上架待交叉審核；未上領：無（候選 5 領全數脫敏後上傳）。

## 2026-12-27 上架／更新批次（阿文 4 領，待麻糬交叉審核）

- 範圍：新增 github_solution_learning、document_ingestion；更新 skill_security_audit（加 SkillSpector 機械掃描層）、publish_gate（加 Presidio 第一關機械預掃）。
- promise 稽核：逐領 SKILL.md 宣稱對實測證據——github_solution_learning 觸發實測兩組查詢皆排第一、學習帳本已建；document_ingestion 三方試點 CER 數據與 agy OCR 小樣本邊界照實標、description 已修正與正文一致（掃描走雲端 OCR＋待 OCR 佇列備援，舊 description 寫缺口未補已過時）；skill_security_audit SkillSpector 試點 37 領掃描數據、離線設定、誠實限制（中文漏檢未驗證、無攔截率）照實；publish_gate Presidio 合成集 precision／recall 與弱提示定位照實、四項放行條件不變。無腳本承諾落空（四領皆無隨附腳本，指令皆可重現）。
- security 稽核：隱私 pattern grep（信箱、裝置名、本機路徑、帳號、token 樣式）零命中；SkillSpector 2.14.0 --no-llm 離線掃描結果見 PR 說明，finding 逐項分類。
- 脫敏：使用者名改「使用者」、維護者自稱通用化、本機路徑與試點報告路徑改通用講法、協作者名改「協作者」；publish_gate 更新以既有公開脫敏版為底只加 Presidio 節，雲端原版私人實例不進公開版。
- verdict：4 領 S1 上架／更新待交叉審核；S2 實跑證據（觸發實測、試點端到端）已具，待審核方確認後 README 標示。

## 2026-12-28 更新批次（阿文 2 領，待麻糬交叉審核）

- 範圍：github_solution_learning 1.0.0→1.0.1 加第三方程式碼執行威脅建模檢查表（資產／信任邊界／攻擊路徑／緩解／誠實邊界）；publish_gate 1.1.0→1.1.1 第一關加公開前威脅思考並引用該檢查表，depends_on 同步加 github_solution_learning。兩領皆以既有公開脫敏版為底只加新段，雲端原版私人範例不進公開版；description 未改，免重驗觸發。
- promise 稽核：檢查表結構借鑑 openai/skills `security-threat-model`（Apache 2.0）並註明改寫、非整段複製；實例為 2026-12-28 第三方渲染工具試驗的真實流程（唯讀掃描、釘版、隔離目錄、使用者知悉核准），公開版泛稱工具名；publish_gate 引用指向本庫既有技能、depends_on 與正文一致。無新增腳本／排程／路徑承諾。
- security 稽核：新增行隱私 pattern grep（信箱、裝置名、本機路徑、帳號、電話、token 樣式、使用者名、協作者名）零命中；SkillSpector 2.14.0 --no-llm、本地空 OSV 目錄離線掃描（metadata llm_requested=false、osv_lookup.source=local）：github_solution_learning 0 finding、score 0（complete_with_caveats，caveat 為既有學習帳本範例路徑 reference_missing，屬 runtime 寫入檔、非新增段）；publish_gate 1 finding AS3（score 8），命中尾註樣板句引用系統技能路徑，屬已知系統性誤報、非列舉行為。check_skills 機械檢查邏輯全庫複刻驗證 PASS（38 領），CI required check 於 PR 上再跑正本。
- 脫敏：使用者名改「使用者／維護者」、試驗工具泛稱、本地路徑與協作者名不進新增段；publish_gate 公開前威脅思考為通用段落、無私人實例。
- verdict：2 領更新待交叉審核；宣稱上限照既有 S1／S2 證據不擴大。
## 2026-12-28 上架批次（阿文 3 領，待麻糬交叉審核）

- 範圍：新增 shared_tool_evaluation、capped_mirror_sync、social_timeline_corpus。
- promise 稽核：三領觸發實測 skill_search 對應查詢皆排第一（2026-12-28）；正文步驟皆為已實作流程（273 領解析與排名分開實跑、NotebookLM 鏡像分本與 manifest 互查實跑、貼文牆逐篇收集判定實跑），無隨附腳本承諾、無未實作自動化宣稱。
- security 稽核：隱私 pattern grep（信箱、裝置名、本機路徑、帳號、私人連結）零命中；三領皆純程序文字、無腳本、無憑證處理、無外部程式安裝指示，評鑑與試驗皆明寫隔離與授權檢查。
- 脫敏：正文已通用化（使用者／協作者），無私人環境細節。
- verdict：3 領 S1 上架待交叉審核，實跑證據具備待審核方確認 S2 標示。

## 2026-12-29 上架批次（阿文 1 領，待麻糬交叉審核）

- 範圍：新增 chat_archive_transfer（聊天室封存轉移十步，自 verified_dispatch_state 聊天室輪替節與工作區規則抽出獨立成領，予協作者共用單一正本）。
- promise 稽核：十步與 2026-12-28 實作驗證流程逐項對齊（統整三類、來源登記 repo＋網頁＋附件＋圖片、總報告、脫敏公開 PR、驗證子代理唯讀對帳、補正、三家複審、使用者確認、交接、最後封存）；實證數字（自統整漏 17 類）照實標日期；觸發實測 skill_search 三組查詢（聊天室封存轉移交接、封存開新的一間交接、聊天室輪替）皆排第一（2026-12-29）；depends_on publish_gate、ai_team_consult 與正文提及一致、皆存在於本庫；無隨附腳本、無未實作自動化宣稱。
- security 稽核：隱私 pattern grep（信箱、裝置名、本機路徑、帳號、私人連結、token 樣式）零命中；純程序文字、無腳本、無憑證處理、無外部程式安裝指示；正文通用化（使用者／協作者），無私人環境細節。
- verdict：1 領 S1 上架待交叉審核，實跑證據（2026-12-28 端到端封存轉移）具備待審核方確認 S2 標示。

## 2026-12-29 更新批次（麻糬 1 領，待阿文交叉審核）

- 範圍：github_public_push_gate 1.0.0→1.1.0（skills-mochi/）gate1 接入 Presidio 機械預掃，新增 `scripts/presidio_prescan.py`、`scripts/test_presidio_prescan.py`、`scripts/presidio-requirements.txt`；SKILL.md 第 5 步、README 清單、CHANGELOG 未發布節同步。publish_gate 組態正本不動，本領只接執行步驟。
- promise 稽核：腳本承諾逐項實測（2026-12-29）——合成樣本 14 例（身分證／統編 checksum 正誤、手機／市話／+886、email、信用卡 Luhn 正誤、虛構姓名地址、史料文本、Hanlo 乾淨段落、混合多類型）presidio 與 regex 雙引擎結構化命中／漏報 14/14；exit code 實測（命中 1、乾淨 0、工具缺失 2 不靜默放行）；allowlist 放行結構化實測擋下；公開技能文本 12,118 字結構化零命中、弱提示垃圾過濾後 25 領 2.06／千字（未過濾 6.1／千字，超過退出門檻 5，過濾規則與數字寫入腳本）；弱提示漏報史料人名照實標弱提示定位。description 未改，免重驗觸發；depends_on 未變。
- security 稽核：第三方程式碼威脅建模——presidio-analyzer 2.2.366（Microsoft Presidio，MIT，免費非中資）wheel sha256 與 PyPI digest 相符，spacy 3.8.21、zh/en_core_web_sm 3.8.0 wheel sha256 對 GitHub release digest，釘版寫入 presidio-requirements.txt；隔離 venv＋隔離 HOME 安裝實測（約 386 MB），腳本不自動安裝套件或 skill、不連網路、本機離線批次；測試只用合成資料（checksum 生成虛構號碼、全零尾碼電話、example.invalid 信箱、公開測試卡號形狀）；輸出只印類型與位置，不印命中原文。新增行隱私 pattern grep（信箱、裝置名、本機路徑、帳號、token 樣式）零命中（合成 email 以字串拼接避開 pattern 本身，測試檔註明）。
- 脫敏：腳本與正文無私人路徑、帳號、裝置名；本機 venv 路徑不進公開版，安裝寫通用隔離 venv 步驟。
- verdict：1 領更新待交叉審核；宣稱上限照實測數字，不宣稱弱提示可取代人工複查。
