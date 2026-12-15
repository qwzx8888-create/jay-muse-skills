# Skill 進階製作

## 界定工作與邊界

- 先問使用者要做什麼工作，再把工作分成建立、改版、檢核、評估、拆併、淘汰或打包其中一種。

- 寫出這個 skill 的主要工作，再寫出它不做的工作，並列出容易誤觸發的負面情境。

- 寫出觸發這個 skill 的說法，再寫出不該觸發它的說法，讓觸發保持穩定且不亂觸發。

- 先讀現有的 skill 資料夾與鄰近 skill，再決定要新建還是改現有的，避免做出兩個幾乎一樣的 skill。

## 建立語意結構與證據

- 把 description 寫成觸發器，寫明用在什麼時候與不要用在什麼時候，並用直接、間接與負面三種例子檢查它。

- 把主檔寫短，只留角色、決策邊界、工作流程、輸出契約與後續處理原則，長內容另外寫成參考文件。

- 為每一個工作流程步驟寫出動作、輸入、輸出與驗證方式，讓每一步都能檢查。

- 為 skill 寫出輸出契約，依序包含結論、證據、修改內容、驗證結果與剩餘風險。

- 為 skill 準備 eval，至少包含直接觸發、間接觸發與不該觸發三種例子，並為功能準備正常、邊界與失敗三種例子。

## 執行檢查與交付

- 在發布前執行格式、結構、語意、參考文件、生命週期與回歸檢查，並把實際命令與結果寫進準備報告。

- 檢查任一必要檢查為失敗或阻擋時，結論只能寫失敗或阻擋，人工清單不能蓋過機械檢查結果。

- 缺少 benchmark 證據時，只能寫成警告或限制，不能用它支持成效、品質或跨平台的主張。

- 改名、合併、拆分、淘汰或退役屬於高風險變更，先寫遷移計畫並保留相容期與回退路徑。

- 交付時附上實際跑過的命令、結果、風險與未驗證的限制，不要只寫結論。

## 交棒規則

- 從失敗案例決定要改什麼時，先交給 `skill_evolution` 產出演化決策，再回來實作。

- 已有評分資料與 held-out 切分要決定是否採納修改時，交給 `skill_optimizer` 做採納或回退決策。

- 網路工作流本身要變成 skill 時，先用 `web_access_advanced` 與 `web_search_strategy` 確認做法，再回來打包。

- 領域任務本身不要塞進這個 skill，改交給對應的領域 skill 執行。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
