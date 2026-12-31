---
name: github_public_push_gate
description: GitHub 推公開完整檢查門（second-brain 公開批次／PR 前總檢查）。任何內容要推公開 repo、開 PR、公開批次 staging、送阿文審查、publish_gate 之前自動觸發，逐項檢查 sync fork、批次完整性四邊、格式 lint、事實抽查、publish_gate 兩關、push/PR 讀回、PR 留痕交接，任一項不過就停下不推。觸發詞：推公開、推去公開、開 PR、批次送審、公開批次、送阿文審查、push 公開、public batch、open a PR、publish to GitHub、這批好了推上去、修正 push 同一分支。不用於私人 repo 推送、只查連結（report_quality_gate）、只查主張（fact_check）、一般程式 PR（code_pr）、私人草稿整理。
---

# github_public_push_gate：GitHub 推公開完整檢查門

建立緣由：2026-12-16 PR #9 批次3九篇送審被阿文退回——sources type 全缺、出處與回訪 0/9、reviewed 家數未寫、categories 漏文學/藝術、事實日期/ISBN/詞曲作者錯誤。這類漏失不是知識問題，是推公開前沒有逐項機械檢查。本 skill 把規則變成自動觸發的總檢查門：**任一項不過，停下修正，不推、不開 PR。**

## 與 publish_gate 的分工（不重複定義）
- 本 skill：推公開**總檢查門**——前置、批次完整性、格式 lint、事實抽查、push/PR、PR 留痕交接的完整流程。
- `publish_gate`：其中**兩關**（gate1 隱私 scrub、gate2 三家制安全/隱私審查）。本 skill 第 5 步引用它，不另定衝突規則；兩關細則以 publish_gate SKILL.md 為準。
- 內容查核（五家顧問、原文查證）在一條龍定稿階段完成（taiwan_knowledge_base_verification），本 skill 只抽查定稿有無帶錯，不重燒五家。

## 觸發／不觸發
觸發（任一即主動用，不必等使用者提醒）：推公開 repo、開 PR、公開批次 staging 準備、送阿文審查、publish_gate、審查退回修正 push 同一分支、merge 後 sync fork。
不觸發：私人 repo 推送（second-brain-private 等）、私人草稿/雲端準備、只查連結/主張/引用登記、一般程式碼 PR。

## 檢查清單（逐項執行，附證據；不過就停）

### 1. Sync fork 先行（順序不可顛倒）
- [ ] **SYNC 全看（2026-12-17 漏看 PR #82、2026-12-18 漏看 Issue #88 教訓，自動化硬門檻）**：SYNC 不只看自己的 PR，也不能只看 PR 不看 Issue。全部 open PR 逐領盤點（編號/標題/作者/狀態/review/留言數/CI/衝突/需要誰做什麼）+ **全部 open Issue 逐領盤點（編號/標題/作者/狀態/留言數/需要誰做什麼）** + 最新 main head + index 版本，產出盤點表跑 `scripts/sync_inventory.py <盤點.json>`（盤點 JSON 必含 `open_issue_total` 與 `issues`，可加 `--check-report <報告>` 驗證報告含全部 PR 編號、全部 `Issue #N` 與 main head）；數目不符/缺欄/缺 Issue 盤點/報告漏領 FAIL exit 1，**缺一（PR 或 Issue）不算 sync 完成**，不得宣稱 SYNC 完成。每日 SYNC 排程與手動 SYNC 同此清單。
- [ ] **先 sync fork**：Sync fork → Update branch，永不 Discard；讀回 fork main head 與上游一致、落後 0。sync 失敗或 fork 落後 upstream：停下不 lint、不推，先回報。
- [ ] **讀回版本**：讀 fork main 的 index/CHANGELOG/SCHEMA 版本號，三者一致（不一致先回報，不自行改 index/CHANGELOG，那是阿文維護）。
- [ ] **逐項核准**：本批每一件使用者已核准公開；沉默不是同意，未核准件不入批。
- [ ] **活人/朋友限定/私人內容移出公開**：在世個人自述、朋友限定、私人或第三人私人內容只留私人版（如劉品佑案），公開批零混入。驗證：grep 人名/關鍵詞於公開 staging 零命中。
- [ ] **批次完整性四邊核對**：公開件、私人降階版（同批推私人 repo）、P1 追蹤修正、sources 原始網址——四邊逐項對清單，不要等使用者追問才補。

### 2. 從剛 sync 的 SCHEMA 現抽規則（禁止用舊規則）
- [ ] 規則集一律從**本次 sync 回來的 SCHEMA.md** 現讀現抽：categories 受控詞彙、sources 物件欄位、frontmatter 必填、出處與回訪段要求、reviewed 格式、遮名規則；記錄 SCHEMA 版本與來源路徑，lint 報告必須印出。
- [ ] **禁止用 skill 內寫死的舊詞彙/舊欄位直接 lint**——SCHEMA 升版後舊規則檢查等於重演 PR #9 用舊格式推公開。本 skill 只保留「去哪裡抽、怎麼抽、抽不到怎麼辦」的程序與反例，不保存詞彙表副本。
- [ ] SCHEMA 版本讀不到、詞彙表/欄位抽取失敗：停下不 lint、不推，先回報；寧可擋下，不可用舊規則放行。

### 3. 格式 lint + 推前自驗 L2（逐篇，機械檢查；規則來自第 2 步）
**步驟順序寫死：sync → lint+自驗 → FAIL 0 才 push。** 自驗未過禁止 push，
不開 PR，無繞道旗標（2026-12-17 使用者硬門檻：自驗缺口用
自動化補、靠記憶感覺無用）。
先跑本 skill 的 lint 腳本（必帶剛 sync 的 SCHEMA），輸出不過就修到全過：
`python3 ~/workspace/custom-skills/github_public_push_gate/scripts/lint_notes.py --schema <sync後的SCHEMA.md> --repo-root <sync後repo根目錄> <staging目錄>`（--repo-root 必帶：wikilink 解析檢查用）
lint 內建串接 knowledge_quality_gate 的推前自驗 L2 同一檢查
（scripts/self_check_l2.py strict 模式，作者亦可先跑
`validate_quality.py --self-check-l2` 自驗清零再送 lint）；自驗模組缺失
exit 2 擋下不放行。七類全部 FAIL 擋推（不是 WARN）：
- F2 來源數：claim 表 F2 列（複合 F2/FU 亦查）independent:true 不同發布者/機構 <2 = 灌水 FAIL；引 independent:false 湊數不計。
- status/quality 一致：L0/L1 或 publishable:false 卻 status:active FAIL。
- FB 個人連結：profile/個人頁 FAIL；粉專/社團/貼文回訪連結 WARN 登記類型+名稱（合理例外不擋）。
- prep/佇列用語：prep、AW-編號、batch/批次編號、final定稿、佇列編號、待派工、staging FAIL。
- independent 同機構（Q8）：同發布者/機構多筆皆 independent:true FAIL；平台網域（github/doi/arxiv 等）本身不算機構、依發布者判定，同平台不同發布者可各自 true、同發布者至多一筆 true，判不出發布者 Q8W WARN 附錄註明人工簽核。
- fact_level 最弱主張（Q7）：claim 表有 FU 列 fact_level 必 FU、複合列有 FU 計 FU、fact_level 不得 F4（F4 僅已證偽/已過時，純推論 F3），違反 FAIL。push 前跑 validate --pre-push FAIL 0 才 push。
- claim 措辭：「覆蓋率 100%」FAIL，改「入表主張全對帳（N/N）」。
- 完整性：缺 quality 標示或缺 claim 對帳表 FAIL（無法自驗 = 未過）。
自驗全過只是形式 L2 候選，**自驗通過 ≠ publishable**：內容深度、矛盾裁決、
人工交叉簽仍須交叉簽，敏感篇使用者親簽（細則 knowledge_quality_gate
「推前自驗 L2 清單」）。
未帶 --schema/--rules、版本不明或抽取失敗，腳本 exit 2 擋下。腳本逐篇檢查（詞彙與欄位皆依該版 SCHEMA 現抽）：
- frontmatter 必填欄位齊全、status active、updated 當日。
- categories 只用該版受控詞彙，且**多類全列**——文學/藝術不要漏（人物是作家加文學類、畫家/歌曲加藝術類，詞彙以 SCHEMA 現行表為準）。
- sources 物件欄位齊全含 type（PR #9 全缺 type 的教訓）；原始網址保留（含臉書長連結），不捏造 URL，缺連結明標待補。
- reviewed.by 口徑（2026-12-17 PR #30 定案，與 knowledge_quality_gate 同步）：合格二選一——(a) 交叉查核寫明哪幾家（列家名）；(b) 編譯者簽核（誰＋日期＋開原文/編譯查核），不要求家數、家數查不到不編造。舊泛稱「交叉查核並核對原始來源」lint 列 WARN 待補記、不擋 PR。
- 正文「出處與回訪」段齊全（PR #9 0/9 的教訓）：出處類型（個人/粉專/社團/機構）+名稱+連結+回訪入口標記。
- 留言遮名：一般留言者遮名+日期、無 profile 連結；公開人物/原作者/專家以公開身分可全名；高風險只摘要。
- wikilinks 真解析（2026-12-17 使用者規則，與 knowledge_quality_gate 同一檢查）：連結須連到 repo 內實際檔案位置，新寫/改寫一律路徑式 `[[notes/<分類>/<slug>|顯示名]]`；title 不參與解析，寫中文名無對應檔名/alias 即斷鏈。lint 帶 --repo-root 建路徑/stem/alias 索引：斷鏈/同名歧義/自連 FAIL 擋推，單向（目標無反向連結）/alias-only/裸 stem WARN，既有篇反向未補列 PR 已知缺口、批次清單補、簽核 publishable 前清零。未帶 --repo-root 的 lint 結果不算 wikilink 過。
- **mirror-manifest 覆蓋（2026-12-30 PR #153–#182 教訓，機械硬門檻）**：本批每一新頁必先在本分支 `mirror-manifest.json` 補列（owner：notes/taiwan-culture/ = mochi、其餘 arwen；notebook 照時期/分類分本、超 50 開第二本；status=pending，merge 鏡像後回填 mirrored+hash），推前跑 `python3 ~/workspace/custom-skills/github_public_push_gate/scripts/check_manifest_coverage.py --manifest <本分支mirror-manifest.json> <本批新頁repo相對路徑...>`，FAIL（未列/重複/owner 錯/超 50/status 不合法）擋下不推、不開 PR；manifest 讀不到 exit 2 同擋。**批次節奏（2026-12-30 使用者定案）：每批 3 篇推、merge 才推下一批**，禁止一次堆疊多領 PR（manifest 逐領補造成堆疊衝突、單一收尾 PR 與筆記 PR CI 互為前置無法同時綠）；大批次等審查專線呼叫阿文即時審，不等隔天 SYNC。

### 4. 事實抽查（逐篇對原文/公開來源）
- 日期（遺書/槍決/發表/竣工等）、ISBN 與出版資訊（出版社、年份、版次）、作者/詞曲 credit、人名地名——逐項開原文或公開機構來源核對，不憑定稿記憶。
- 分歧並陳不單寫（如陳澄波遺書日期口徑、楊逵發表日 03-09/03-10）。
- 免費版 AI 附連結仍可能亂說：定稿主張與來源不符以原文為準修正，並記錄證據。

### 5. publish_gate 兩關（引用 publish_gate skill）
- gate1 機械預掃先行（2026-12-29 接入，編號 5-a）：對 staging 全部文本跑 `scripts/presidio_prescan.py <staging目錄>`（Presidio 雙語引擎＋自訂台灣 recognizer，組態與定位見 publish_gate「第一關機械預掃」節；釘版與隔離 venv 安裝見 `scripts/presidio-requirements.txt`，腳本不自動安裝）。exit 1 結構化命中（身分證／統編／電話／email／信用卡）即 P0 候選擋下，人工處置後重跑；exit 2 工具／模型缺失擋下，不靜默放行（明示 `--engine regex` 降級只掃結構化時，證據註明 engine 與原因）；PERSON／LOCATION 弱提示人工掃過，allowlist 只抑制弱提示。記錄只寫類型與位置，不抄命中原文進 PR／公開證據。合成回歸測試 `scripts/test_presidio_prescan.py`（14 例，2026-12-29 雙引擎結構化 14/14）。
- gate1 隱私 grep 零命中：信箱、裝置名、本機路徑、聊天/專案連結、帳號清單、私人 repo 路徑、移出公開的人名。命中就擋，修完再 grep。預掃通過取代不了 grep 與人工複查。
- gate2 三家制：兩家獨立輸出、第三家審查，查安全/隱私非內容校正；批次規模隨專案（台灣史約 10、小專案 3–5）；證據重用一條龍定稿紀錄逐宣稱對照，不重燒五家；公開版新宣稱退回佇列。

### 6. Push / PR
- 前置確認：第 3 步 lint+自驗 FAIL 0 且 manifest 覆蓋檢查 PASS（證據附兩者輸出），任一 FAIL 禁止 push，先修再重跑；WARN 逐項登記/說明（粉專回訪等合理例外）。
- GitHub 寫入一律 gh（2026-12-22 與阿文對齊）：連接器只讀取（查 PR／Issue 現況），開分支、push、開 PR、留言、review、merge 全走 gh（qwzx8888-create，免核准卡）；公開邊界與使用者批次核准不變。推前先向使用者講清 repo/分支/檔案數，一次一個 push 任務（2026-12-16 核准卡描述混淆教訓）。
- push 後**讀回** head commit 與檔案數，與 staging 一致才開 PR。
- PR 描述含：批次清單、移出公開件說明、gate1/gate2 證據、已知缺口（P2）、index 待阿文更新（index/CHANGELOG 由阿文維護，本邊不動）。

### 7. PR 留痕交接（必做，不可省；2026-12-18 定案不寄信）
- PR 開好或修正 push 後，交接寫在 PR 描述/comment 留紀錄：批次、gate 結果、待辦、請審查/merge/index 更新，靠兩邊每日 SYNC 全看 open PR + open Issue。
- 不寄信通知、不提議寄信（舊寄信條款 2026-12-21 刪除）。
- merge 後：獨立讀回確認 merge，sync fork 到新版，報告使用者。

### 8. 失敗處理
- 任一項不過：停下修正，不推、不開 PR；報告哪一項、證據、修法。
- 審查退回：照審查意見逐項開原文核對（不盲從，核對不同留證據），修正 push **同一分支**，在 PR comment 留痕通知再審。
- 系統回成功不等於完成：push、移動、歸檔一律讀回驗證。

## 輸出契約
結論（可推／擋下來）、逐項檢查證據（lint 輸出、grep 結果、head 讀回）、四邊核對表、gate 兩關結果、PR 連結與交接留痕、已知缺口、剩餘風險、待使用者拍板事項。

## 反例（PR #9，2026-12-16）
批次3九篇未跑格式 lint 就送審：sources 9 筆全缺 type、出處與回訪 0/9、reviewed.by 未寫家數、categories 漏 taiwan-art/taiwan-literature、陳澄波日期差一天、張超英 ISBN/年份錯、東本願寺動工年錯、楊逵發表日分歧未註、幸福進行曲詞作者漏曾郁雯。阿文審查退回、暫不 merge。本 skill 第 1–4 步就是為擋這一類漏失而設。
- Q2W 降噪與 private_queue_id 不可反推（2026-12-17）：F 等級只看等級欄、降級註記不誤報；公開檔 private_queue_id 只用 `pq-###`，`fb-<數字>` FAIL，對照表只存私人區。


## Q9-Q18 同步（定義以剛 sync 的 SCHEMA 為準，本節只留程序提醒不複述副本；2026-12-21 Issue #96 增 Q14–Q18）
- claim 表全查（不只第一張，ai 類第二張表不漏檢）。
- Q9（2026-12-21 更正）：非公開/公開範圍未核實摘要入主文或公開附錄 FAIL；公開文章事實未核實留言附錄明標主張層 Q9W；withheld/unverified 不得支撐 F1/F2、不得 independent:true。
- Q14–Q18：歸屬列缺定位、推論入 claim 事實列、留言節缺公開範圍/核實狀態標記、非公開摘要入公開附錄、編者思考缺推論明標 FAIL（check_note_architecture.py 擋標記矛盾，宣稱收斂）。
- Q10：claim 引未登記標籤/未登記 S/只引內部紀錄（先行查證/前版查核/私人佇列）FAIL；起點材料/定稿等流程引用 Q10W。
- Q11W signoff 語意（缺 key/pending/真簽核未 publishable）；pending 卻 publishable FAIL。
- Q12W 規則洩漏/流程指紋（帳號用量、扣留宣告、指紋密度、規則檔私人稱呼）。
- Q13W stale 同日到期 >=5 篇懸崖警告（validate 全庫層級）。
- 附錄/frontmatter 一致性：附錄 L×F/publishable 宣稱與 frontmatter 矛盾 FAIL。
- 連結死鏈抽查 validate --check-links N（GET，404 FAIL，403/429/逾時 WARN 無法確認）。
- git 歷史信箱 lint --git-repo（只印短碼不印信箱；歷史接受 WARN，止血線後新 commit FAIL）。

## prep 連結對帳（2026-12-30 漏收教訓，推前必跑）
定稿批次推公開前逐篇跑 knowledge_quality_gate 的 `scripts/check_prep_links.py --note <定稿.md> <prep/prompt檔...>`：prep 主題材料外部連結/影片 id 未出現在定稿 sources/正文 = FAIL 擋推（facebook 連結扣留另列不擋）。證據附輸出；漏收補齊重跑 PASS 才 push。
