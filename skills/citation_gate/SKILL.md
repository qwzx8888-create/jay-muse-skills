# 引用登記門檻

## 為啥物愛登記

- 研究寫到後壁時，揣著的連結已經佇幾若輪對話進前，模型會袂記得、會改格式、抑是憑記憶閣起一條連結，結果就錯去。

- 解決的方法是結構性的，工具轉來來源的時陣隨記錄，寫正文用佔位符，最後才共記錄著的連結代入去。

- 有三領以上外部連結的報告、簡報抑是第二大腦頁面，攏愛用這領 skill，開始做研究時就愛開始登記，毋免等使用者講。

## 研究進行中登記來源

- 每擺搜尋、讀頁面、抑是呼叫 API 轉來一領可能會引用的來源，隨對工具輸出記錄落來，莫憑記憶寫。

- 每一領來源愛有一領短閣清楚的 key，干焦用字母、數字 kap 橫線。

- 仝一條連結閣登記一擺時，留第一領 key，莫起新 key。

- 無仝的連結愛用已經用過的 key 時，愛拒絕，莫共伊蓋過去。

- 連結內底有帳號密碼、token、簽名參數、抑是簽名過的下載連結時，愛拒絕，莫登記，改引用彼頁公開的普通連結。

## 用佔位符寫正文

- 正文內底用佔位符寫引用，佔位符的格式是雙大括號 cite 冒號 key 雙大括號，預設最後會變做編號註腳。

- 絕對莫共原始連結直接貼入草稿內底，愛引用的來源若無登記，先轉去登記，才閣寫。

- 每一領主張後壁愛有對應的佔位符，莫寫一領主張煞無來源。

## 出貨前渲染 kap 檢查

- 渲染時共佔位符代入記錄著的連結，閣佇文尾加註腳。

- 檢查時愛擋落來：佔位符的 key 無佇登記內底、正文內底有一條連結無登記過、連結內底有帳號密碼抑是 token。

- 檢查有問題時，修好閣檢查一擺，檢查通過才會當出貨。

- 檢查通過了後，閣行 `report_quality_gate`，檢查每一條連結敢真正指向彼个物件，毋是首頁、個人頁、頻道抑是搜尋頁。

## 佗位停落來

- 這領門檻干焦檢查連結是毋是來自真正的來源，莫檢查來源敢真正講你主張的內容，彼是 `fact_check` 的工課。

- 來源讀袂著時，共主張標做無法度驗證抑是提掉，莫插入一條無登記的連結。

## 交棒規則

- 主張敢正確時，交給 `fact_check`。

- 連結敢會點著、敢指向正確的物件時，交給 `report_quality_gate`。

- 查核結果愛變做 eval、門檻抑是生命週期決定時，交給 `skill_evolution`。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
