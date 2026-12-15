# Skill 演化

## 確認證據並正規化失敗案例

- 先讀失敗材料與目標 skill 的邊界，再動手修改，不要在未讀材料前直接改 skill。

- 把每筆失敗整理成結構化紀錄，包含觸發條件、預期行為、實際行為、環境、嚴重度、可重現性與人工回饋。

- 把成功案例另外記錄成功條件、對照 baseline、成本與可重複性，不要把單次成功直接視為 lesson。

- 失敗紀錄包含未授權機密、憑證或個資且無法先遮罩時，先停止並要求清理輸入。

## 分類根因並選擇決策路線

- 依失敗分類法把根因分成觸發、工作流程、工具契約、環境漂移、安全或政策、輸出契約、資料庫漂移、eval 缺口或過時知識其中一種主要原因。

- 分類完成後依意圖、產出物、風險、能力與授權選擇唯一一條決策路線。

- 六條路線是核心修正、生命週期治理、工具與環境、安全停止、交給優化器與交給建立者，每條路線只載入自己的參考文件。

- 安全訊號優先走安全停止路線，已有固定評分器與 held-out 集合時直接交給優化器。

- 同一輪只有一條目前路線，一個失敗不要直接推導成多個無關修改。

## 選擇最小相容修改

- 依序考慮不修改、只補 eval、調整 description、加工作流程檢查、加參考規則、加腳本輔助、加回歸檢查、交棒、合併或拆分、淘汰或退役，並選能阻止復發且影響面最小的方案。

- 修改不要擴大 skill 的主要工作，若會改變既有輸出或路由行為，必須列出相容性風險與回退路徑。

- 成功模式先成為 eval 候選，只有通過重複性、反例與成本檢查後，才可轉成條件式規則。

- 不要把所有心得都塞進主檔，那會造成過度觸發與上下文膨脹。

## 把 lesson 轉成 eval 與檢查

- 把接受的失敗轉成觸發 eval 或功能 eval，並把高風險回歸寫成回歸檢查或人工審查要求。

- 寫 eval 時讓它可以重跑、可以判定、接近真實提問，不要只用結果更好這類無法檢查的描述。

- 觸發 eval 必須包含直接、間接與負面例子，功能 eval 必須包含正常、邊界與失敗模式。

- 回歸檢查不得允許有 skill 的通過率低於 baseline，也不得新增未解釋的過度觸發。

## 驗證並更新生命週期證據

- 執行可用的格式、結構、工作流程、生命週期、eval 覆蓋率、eval 品質、參考文件與發布檢查，並把結果回填準備報告。

- 任一最終檢查、階段檢查或政策檢查失敗時，結論只能寫失敗或阻擋。

- 輸出結論只能是以下其中一種，不修改、修正、只補 eval、回退、合併或拆分、退役、失敗或阻擋。

- 原始機密、個資與長 trace 不要寫進 skill 資料夾，只保存遮罩後、通用化且可重跑的 fixture 或摘要。

## 交棒規則

- 從零建立 skill 時交給 `skill_creator_advanced`。

- 已有評分資料、held-out 切分或新舊候選比較時，交給 `skill_optimizer` 做採納決策。

- 要改特定領域工作流時，先由這個 skill 產出演化決策，再交給該領域 skill 實作。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
