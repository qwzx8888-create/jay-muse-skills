# 報告連結品質門檻

## 啥物時陣愛檢查

- 任何有外部連結的報告、摘要、簡報，予人看、寄出去、抑是存入第二大腦進前，攏愛先檢查。

- 這領 skill 干焦讀取，所以完成草稿了後，莫等使用者講，家己行一擺。

- 開始寫報告進前先行 `citation_gate`，予連結來自真正的來源，這領門檻閣檢查連結敢是正確的連結。

## 檢查每一條連結

- 每一領項目的測試是讀者點落去敢會當直接落佇彼个物件頂，貼文、文章、檔案、影片，毋是首頁、個人頁、頻道、抑是搜尋頁。

- 佔位符、範例網址、localhost、私人網路位址、TODO、抑是連結內底有帳號密碼時，判做歹去，愛擋落來。

- 連結去首頁、社群個人頁、影片頻道、搜尋結果頁、短連結時，判做間接，愛擋落來。

- 愛用活檢查時，頁面回 404 抑是 410 時判做死去，愛擋落來，頁面愛登入、愛付費、逾時、抑是轉去別个網站時，列做無法度確認，莫判做死去，轉去首頁抑是個人頁時判做間接。

- 內文提到貼文、文章、影片、檔案、報告，但無附連結時，判做欠連結，愛警告。

- 連結的對象本身就是個人頁時，愛明確講彼个個人頁就是主題，才會當放行。

## 修法

- 修法順序是先看筆記抑是工具輸出內底敢有正確的連結，有就用彼條。

- 無正確的連結時，用 `browser.search` 揣一擺，再用揣著的結果。

- 揣袂著時，共連結提掉，閣寫明愛去佗位揣彼个物件，誠實講無連結，贏過一條間接的連結。

- 連結去家己筆記 repo 內底一頁，彼頁猶未推上去時，別人點落去會 404，干焦使用者家己看的報告會當連結本地頁，欲予別人看的報告愛先問使用者敢愛推上去。

- 修兩輪了後猶有警告時，共剩下的警告列佇報告尾溜，閣出貨。

## 活檢查的限制

- 活檢查每一條連結愛做一擺請求，私人草稿愛先確認才做活檢查，莫對私人草稿做大量請求。

- 連結內底有帳號密碼、秘密參數、抑是對 HTTPS 降做 HTTP 的轉址時，愛擋落來，莫放行。

- 無寫 scheme 的 www 連結、私人位址、迴圈位址、CGNAT 位址 kap IPv4 映射 IPv6 位址，攏愛擋落來。

## 交棒規則

- 研究進行中愛登記引用時，交給 `citation_gate`。

- 主張敢正確時，交給 `fact_check`。

- 檢查結果愛變做 eval、門檻抑是生命週期決定時，交給 `skill_evolution`。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
