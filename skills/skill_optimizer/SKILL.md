# Skill 優化

## 固定目標、baseline 與資料切分

- 先寫出要優化的目標、評分方式、成本與延遲限制，再開始做任何修改。

- 先跑一次舊 skill 並記錄 baseline，不要在沒有 baseline 的情況下宣稱有改善。

- 把資料切成訓練、驗證與測試三份，並標明真實資料與合成資料的區別。

- 驗證與測試資料不要包含用來產生修改的訓練例子，否則成績不能當成改善證據。

## 收集 rollout 訊號

- 用真實任務跑舊 skill 與候選 skill，並收集評分、反思、錯誤與成本訊號。

- 對照高分與低分嘗試，找出真正造成差異的寫法，不要只憑主觀喜好改主檔。

- 把鄰近 skill 的觸發混淆也記錄下來，修改不要破壞既有路由邊界。

## 產生有上限的候選修改

- 每次只改少數變數，並為每輪設定修改上限，慢速更新只留給多輪都成立的經驗。

- 候選修改可以是新增、刪除或取代文字，但不要在沒有明確重寫實驗與回退路徑時直接做全文重寫。

- 被檢查拒絕的修改要保存原因，下一輪避免重複同類錯誤。

- 外部優化工具的結果不要直接覆寫現有主檔，先比對差異並通過檢查再決定。

## 用 held-out 驗證並決定採納

- 在 held-out 驗證集上比較舊 skill 與候選 skill，通過率、成本、延遲、觸發與鄰近混淆都要通過門檻。

- 沒有成對 held-out 證據時，只能輸出 benchmark 設計或候選修正，不能宣稱已改善。

- 通過所有檢查且使用者要求實作時，才採納修改並記錄採納理由與監控方式，否則寫成拒絕或回退。

- 採納後持續監控，發現回歸時立即回退到舊版本。

## 交棒規則

- 從零建立 skill 時交給 `skill_creator_advanced`。

- 失敗案例尚未轉成評分資料時，先交給 `skill_evolution` 產出演化決策與 eval。

- 領域任務本身不要塞進這個 skill，改交給對應的領域 skill 執行。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
