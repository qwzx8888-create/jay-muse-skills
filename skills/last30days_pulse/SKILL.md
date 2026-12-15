# 30 日社群脈動

## 啥物是 30 日脈動

- 收集閣排名過去 30 日內，跨幾若个官方公開來源的社群討論、發版 kap 論文，日期愛嚴格佇現在減 30 日到現在的範圍內。

- 每一領項目愛有時間戳，無日期的、過期的、未來的，攏愛排除，閣報告排除的數目。

- 用佇使用者想知影過去一個月，某一領主題佇社群內底予人講啥、佗一領討論上重要、佗一領 repo 上新。

## 來源

- 免 key 的預設來源是 Hacker News Algolia、GitHub Search、Bluesky、arXiv、Dev.to，閣有 RSS、Atom feed。

- 選用的來源愛有 key 才會用，Exa、X API、YouTube、Perplexity，Muse 雲端無彼寡 key，莫假裝有，愛先問使用者。

- Reddit 愛用官方公開 feed，抑是使用者同意的 OAuth，莫用非官方的方法。

- Muse 雲端的做法是先用 `browser.search`、`social.search`，閣用 GitHub 連接器查 GitHub Search，免 key 的來源先行，有 key 的來源愛使用者同意才行。

## 去重 kap 評分

- 連結愛標準化，提掉追蹤參數，跨來源重複的連結愛合併，標題強欲仝款的愛聚類。

- 評分愛用每一領來源的互動量、近期的程度、閣有幾領來源互相佐證，標準化做 0 到 100 分。

- 每一領項目愛寫來源、日期、連結、評分，莫干焦寫標題。

- 來源無夠時，愛講清楚，莫用一領來源的結果假裝是跨來源的脈動。

## 輸出

- 輸出愛是排名過的清單，預設上濟 25 領，寫主題、日期範圍、來源清單、排除的數目、閣有每一領項目的來源 kap 評分。

- 輸出愛用 Markdown，抑是使用者講的格式，莫共 API 的機密寫入輸出、錯誤訊息、抑是檔案。

## 交棒規則

- 欲用 Grok 網頁版搜 X 貼文時，交給 `grok_x_search_web`。

- 主張敢正確時，交給 `fact_check`。

- 研究進行中愛登記引用時，交給 `citation_gate`。

- 深研究愛做一領總匯時，交給 `research_compendium`。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
