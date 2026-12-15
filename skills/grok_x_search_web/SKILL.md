# Grok 網頁版 X 搜尋

## 先盤點環境與登入狀態

- 先確認目前佗一台瀏覽器已經登入 Grok，閣確認 X 搜尋功能敢會用，不要先假設雲端瀏覽器嘛有登入態。

- Grok 網頁版 X 搜尋需要已經登入的瀏覽器，私人電腦 Chrome 是目前驗證過的環境，Muse 雲端瀏覽器無彼个登入態。


- 出現付費訂閱牆或要求付費時，先停止並回報，不要訂閱也不要付費，免費與無付費牆是單次實測結果，不是保證。


## 用 Grok 網頁版搜尋 X

- 用 `browser.browse` 在已經登入 Grok 的私人電腦 Chrome 開 grok.com，並用快速模型直接問要找的 X 帳號、主題或日期範圍。

- 查詢範圍寫細一點，包含帳號、主題與日期，不要做大量或定時監控。

- Grok 回來的是摘要，不是貼文全文，重要結論不要只信摘要。

- 干焦做查詢，不要發文、不要按讚、不要轉發、不要追蹤、不要回覆。

## 去 X 原文核對

- 用 `browser.open` 去 x.com 的原文連結核對貼文文字、日期、按讚數、轉發數、回覆數與瀏覽數。
- browser.open 讀袂著時，經 Desktop Commander Remote 佇私人電腦用 Playwright 新的 Firefox 設定檔、免登入直接讀 x.com 公開個人頁 kap 貼文頁，2026-12-12 實測兩領攏狀態 200、原文 kap 數字攏提會著，截圖留佇本機工具資料夾的 outputs/x-no-login。X 站內搜尋頁免登入會予人轉去登入頁，搜尋猶是愛靠 Grok 網頁版。莫抽 X 的 cookie，auth_token kap ct0 是登入憑證，莫用 Agent-Reach 彼條抽 cookie 的路。

- 公開貼文無登入 X 也能看，核對結果與 Grok 摘要不符時，以 X 原文為準。

- 貼文內容只出現佇截圖內時，要寫明伊無獨立的 X 連結與按讚數，閣寫明截圖敢有截斷。

- 回覆要附上每一篇貼文的 X 連結、日期與按讚數，予使用者會當點入去看原文。

## 揣無或袂用時的退回路線

- Grok 網頁版搜尋失敗或揣無時，直接去 x.com 的帳號頁或貼文連結看公開內容。

- 直接看也揣無時，改用 `browser.search` 搜尋公開網頁，再回報佗一條路行會通、佗一條袂通。

- 不要因為 Grok 講揣無就認定貼文不存在，搜尋不到與內容不存在是兩回事。

- 任務完成後回報 Grok 敢有登入、X 搜尋敢會用、敢愛付費、揣著的貼文連結，以及猶未確認的所在。

## 交棒規則

- 查詢設計本身要拆意圖與查詢族時，交給 `web_search_strategy`。

- 能力層選擇與升級判斷有疑問時，交給 `web_access_advanced`。

- Reddit、YouTube 字幕、Facebook 或 Instagram 的站內搜尋不要用這個 skill，Facebook 與 Instagram 已經有官方連接器。

- 這個 skill 只用 Grok 網頁版，不要改用 Grok Build CLI，CLI 版需要付費帳號並且要鎖定 1 點零版本，那是另外一條路。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
