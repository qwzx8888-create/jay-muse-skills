# 組合式 Skill 寫法

## 先判斷敢愛拆

- 共享規則少於 300 個 token、干焦一領流程用、規則 kap 腳本做伙改時，留 tī 一領 skill 內底，莫為著對稱拆開。

- 共享規則達到 300 個 token 以上、兩領以上流程用、抑是會當獨立予人查問時，才拆做領域規則葉 skill 加流程父 skill。

- 領域標準本身獨立演變、流程腳本獨立改時，拆開才有價值。

- 欲共使用者的臨時重複流程變做事件驅動自動化時，莫用這領 skill，彼是另外一領 workflow skill 的工課。

## 領域規則葉 skill

- 設做干焦讀取，工具干焦用讀取，除非內底有一領干焦讀取的檢查腳本愛用執行。

- 寫一領獨立、校準過的描述 kap 觸發語，予葉 skill 會當獨立做領域稽核、審查 kap 問答，莫愛父 skill 才會觸發。

- 用有編號的標題，分做第一節、第二節等等，予父 skill 會當釘牢穩定的章節錨點。

- 加一節組合合約，寫明這領葉 skill 有佗寡規範規則、呼叫者應該釘牢佗幾節、呼叫者莫重複伊的表格 kap 規則、葉 skill 會當獨立回答直接的領域問題。

## 流程父 skill

- 父 skill 負責流程協調、輸入輸出格式、檢查 kap 驗證迴圈，莫重複葉 skill 的規範。

- Muse 的 skill.yaml 無 composes 彼个欄位，莫佇 skill.yaml 寫 composes，愛佇正文的組合 skill 彼節宣告依賴，寫明愛用的 skill 名、模式是必要抑是選用、愛釘牢的章節、閣有伊負責的規範角色。

- 佇正文內底加一節組合 skill，列出每一領必要的依賴 kap 釘牢的章節，予無 hook 的環境嘛會當看清楚。

- 父 skill 的正文干焦寫流程步驟 kap 驗證，莫共葉 skill 的表格 kap 規則閣抄一擺。

## 檢查依賴圖 kap 邊界

- 檢查組合 skill 彼節內底列出的依賴，上濟 8 領直接依賴，名愛用 snake_case，莫重複目標，依賴圖愛是無循環的有向無環圖。

- 檢查傳遞深度上濟 2 層，傳遞依賴上濟 6 領，必要閉包的 token 估計上濟 6000 個 token。

- 檢查組合 skill 彼節內底寫的章節錨點，愛真正對應目標 SKILL.md 內底的標題。

- 檢查閉包邊界，干焦讀取的父 skill 莫要求會寫入的子 skill，通用對象的父 skill 莫要求干焦擁有者會用的子 skill。

- 改一領已經有的 skill 時，莫動伊原來的描述、觸發語 kap 正文前 4096 個 byte，除非你是有意欲做一擺計數過的路由重新校準。

## 驗證才出貨

- 用 `muse.skill_search` 驗一擺，直接的領域問題敢干焦觸發葉 skill，流程問題敢會自動展開必要的葉 skill。

- 用 `skill_promise_audit` 驗一擺，SKILL.md 承諾的檔案、腳本 kap 參考敢真正佇磁碟頂。

- 用 `skill_security_audit` 驗一擺，檢查敢有機密、遠端執行、prompt injection 抑是隱藏字元。

- 驗證結果愛是零錯誤、零警告才出貨，驗證袂過就修好再驗，莫放水。

## 交棒規則

- 欲做一領全新的 skill、修訂舊 skill、發版抑是打包時，交給 `skill_creator_advanced`。

- 失敗證據欲變做 eval、門檻抑是生命週期決定時，交給 `skill_evolution`。

- 有評分 kap held-out 數據，欲比較兩个版本敢有真正進步時，交給 `skill_optimizer`。

- 一領 skill 承諾的物件敢真正有做著時，交給 `skill_promise_audit`。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
