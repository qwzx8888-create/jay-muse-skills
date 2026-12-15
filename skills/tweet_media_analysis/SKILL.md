# X 貼文媒體分析

## 先看媒體，閣摘要

- 一領貼文有圖片抑是影片時，附件就是正文的一部分，一領講這是今年上戇的看法的貼文，無讀伊回應的截圖，意思完全無仝。

- 絕對莫對一領媒體猶未看過的貼文，交付摘要、情緒判斷、精選、抑是歸檔，袂當看著時，愛佇回答內底寫圖片無檢查。

- 貼文有媒體的判斷是貼文內底有媒體 key、連結尾溜是 photo、video、抑是正文內底有 pic.x.com、pic.twitter.com。

## 提著媒體

- Muse 雲端無 X 的 API token，所以莫用 X API token 的方法，愛用 `grok_x_search_web`，佇私人電腦 Chrome 用 Grok 網頁版揣貼文，閣去 x.com 原文頁看媒體。

- 使用者貼圖抑是截圖來時，直接用使用者貼的圖，莫閣去揣。

- 無 token、抑是貼文受保護時，問使用者愛截圖抑是圖片本身。

## 讀媒體

- 每一張圖愛用會當看圖的模型開，問一領佮任務有關的問題，這張圖附佇一領講啥的貼文內底，圖內底有啥，共圖內底的文字一字不漏抄出來，這領貼文咧回應啥。

- 圖內底的文字愛一字不漏抄，標題、說明、別領貼文的截圖，彼定定就是貼文的目標。

- 圖表愛寫標題、座標、單位 kap 來源行。

- 影片的靜止畫面干焦是第一格，愛講清楚，莫對第一格描述規領影片發生啥。

## 按怎用

- 引用圖內底的物件時，愛講是對圖來的，附圖的截圖寫啥。

- 圖若改變你較早的解讀，愛誠實講，閣更正。

- 共貼文存入第二大腦時，共圖放佇頁面邊仔，抑是使用者的儲存空間，閣註明貼文編號 kap 媒體 key 當做來源。

- 截圖內底的內容若干焦出現佇圖內底，無獨立的 X 連結 kap 按讚數，愛寫明，閣寫明截圖敢有截斷，@zm8bm 12月1日彼篇的管理員截圖就是這款。

## 交棒規則

- 欲用 Grok 網頁版搜 X 貼文時，交給 `grok_x_search_web`。

- 主張敢正確時，交給 `fact_check`。

- 研究進行中愛登記引用時，交給 `citation_gate`。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
