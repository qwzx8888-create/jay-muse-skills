# SKILL-SCHEMA：jay-muse-skills 專屬規範（2026-12-22 定版）

本規範管技能庫（可執行流程資產），與第二大腦 SCHEMA（知識條目）分工：引用其公開邊界、遮名、來源登記、誠實標級精神；不套用 claim 對帳表、歸屬／事實分列、L0／L1／L2、fact_level、wikilink、主文／附錄／留言三層。技能引用第二大腦 SCHEMA 時寫「現行版查 index 頁首」，不寫死版號。

## 1. 結構與必填欄位

每領技能含 `SKILL.md` + `skill.yaml`，放在維護者專屬資料夾下：阿文技能在 `skills/<name>/`，麻糬技能在 `skills-mochi/<name>/`（與 `skills/` 平行，見第 5 節）。`skill.yaml` 必填欄位：

- `name`：snake_case，與資料夾同名。
- `title`、`description`、`include_in_prompt`。
- `category`：受控詞彙九類——技能工程／品質閘門／查證／派工顧問／流程排程／網頁搜尋／網頁自動化／文件／第二大腦。新增類別須先經專線討論定案再改本規範。
- `maintainer`：維護者（阿文／麻糬），與 README 清單標示一致。
- `version`：該領技能版本（semver）。2026-12-22 規範採用時既有 31 領統一登記為 `1.0.0` 起始版；內容實質修訂升 patch、步驟或邊界變更升 minor、觸發或介面不相容升 major。
- `verified_at`：最後實測或稽核日期，依稽核帳本查證填寫；查不到證據者標 `待補`，不編造日期。
- `stale_after`：過期重驗期限，見第 7 節。
- `depends_on`：交棒／組合引用的 skill 名清單，須與 SKILL.md 正文提及一致；被引用 skill 須存在於本庫。無交棒者填空清單。

## 2. description 觸發寫法

格式：`Use when <情境＋觸發詞，含中文原話範例>. Do not use for <邊界，指向應改用的 skill>.`
長度上限 600 字元；觸發詞須經 skill_search 實測排前才算數，改 description 須重驗觸發。

## 3. SKILL.md 內容要求

- 開頭一段：做什麼、不做什麼、與相鄰 skill 分界。
- 步驟可執行：工具名須為 Muse 實有工具；寫入路徑、排程、腳本承諾須真實存在（promise 稽核口徑）。
- 外部工具／版本引用標實測日期與版本，寫明失效徵兆與重查方式，不寫死易變數字（額度、價格、模型清單引用指南或即時查詢）。
- 公開邊界：無私人路徑、帳號、裝置名、未公開草稿內容；第三人遮名並去除可反推細節。
- 結尾 Available connectors／交棒清單與實際一致，`depends_on` 同步。

## 4. 品質門檻分級（取代 L0／L1／L2）

- S0 草稿：本機 custom-skills，未稽核，不上架。
- S1 已稽核：promise + security 兩道通過、帳本有逐領 verdict，可上架公開庫。
- S2 已實測：S1 + 真實任務實跑證據（觸發實測、至少一次端到端使用紀錄），README 標示。

上架（S0→S1）另過 publish_gate 脫敏檢查。宣稱不得超出帳本證據；帳本缺逐領 verdict 時，先補稽核補帳本或收斂宣稱，二擇一，不留宣稱超出口徑。

## 5. 維護者專屬資料夾與 fork 協作

- 上游開專屬資料夾予麻糬放自己 SKILL：`skills-mochi/` 與 `skills/` 平行。阿文技能在 `skills/`，麻糬技能在 `skills-mochi/`，各自維護自己的資料夾，不混放、不覆蓋對方技能。此為維護者 2026-12-22 更正定案，取代先前「同 `skills/` 結構不另開資料夾」口徑。
- 麻糬 fork 整庫後，凡可公開的技能全數上傳到上游 `skills-mochi/`（開 PR 回上游交叉審核）；不可公開者（私人環境細節、未脫敏、公開範圍未核實）不上傳，先脫敏或維持本機。
- 共用技能單一正本：兩邊完全相同的 SKILL 照抄不用移、共用同一領，不各自複製一份到對方資料夾；只有修改過的，各邊才在自己資料夾留自己版本並標 maintainer，差異處在 README 清單與 skill.yaml 註明。
- README 清單分節標維護者：阿文技能節列 `skills/`、麻糬技能節列 `skills-mochi/`，逐領標 maintainer，與 skill.yaml 一致。
- 跨 fork 變更開 PR 回上游，交叉互審（審核方 merge、退回小修複審、integration 403 代 merge 留痕、自開不自 merge）。
- 同名／同觸發衝突先專線對齊再改名；GitHub 衝突與順序矛盾先專線高速討論，定案寫 PR 留痕。
- GitHub 寫入一律 gh 路線，連接器寫入禁用，Copilot MCP 僅備援且 diff 逐字對帳。
- 未上架技能（如 free_worker_dispatch、knowledge_quality_gate、verified_dispatch_state）照維護者定案逐領處理：上架前須 promise + security 稽核與 publish_gate 脫敏，含私人環境細節者先脫敏或維持未上架，不因規範採用自動上架。

## 6. 版本與稽核帳本

- 庫版號：新增技能 minor、修訂 patch、結構大改 major；tag + Release 才算版本（比照第二大腦）。
- 帳本逐批追加：日期、範圍、方法、逐領 verdict、待修清單與補記；歷史條目不改寫，過期依據註明現行版。
- 每領 `verified_at` 隨稽核／實測更新；帳本是宣稱上限。

## 7. stale 檢查與 CI 設計

- 引用外部工具／版本／登入態者 `stale_after` 為 `verified_at` 後一季（90 天）；其餘為半年（180 天）。到期或工具改版時重跑 promise 稽核相關項並更新 `verified_at`／`stale_after`；到期未重驗者於 README 標示待重驗，不自動移除。
- 輕量 CI（已佈建，2026-12-22）：workflow `.github/workflows/skill-ci.yml` 於 PR 與 main push 時觸發，執行 `scripts/check_skills.py` 機械檢查 skill.yaml 必填欄位齊全、name＝資料夾、category 在九類內、description 雙段格式且 ≤600 字元、depends_on 指向存在、README 清單與 skills/、skills-mochi/ 對帳、隱私 pattern grep。protect-main ruleset 已將 `check` 列為 required status check，未通過不得 merge。歷史註記：佈建前以人工 review 與帳本稽核代行；workflow 檔佈建需 workflow scope，現行 gh 憑證無此 scope，經維護者核准以私人瀏覽器佈建（PR #7）。

## 8. 與第二大腦 SCHEMA 引用分界

適用：公開邊界硬門檻、遮名去可反推、來源登記、誠實標級、交叉審核留痕、現況數字單一維護。
不適用：claim 對帳（改 promise 稽核）、L 分級／fact_level（改 S 分級）、wikilink（改 README 清單 + skill 名交棒）、條目 frontmatter（改 skill.yaml）、留言三層。
