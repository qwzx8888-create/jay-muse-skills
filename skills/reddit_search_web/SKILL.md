# Reddit 網頁版搜尋

## 目標

- 用私人電腦 Chrome 已經登入的 Reddit 網頁版，搜尋 kap 讀公開貼文、社群、留言，提即時討論 kap 頭人觀點。
- 干焦讀，莫投票、莫留言、莫加入社群、莫追蹤、莫傳私訊，使用者有明講才做彼幾項。
- Reddit 公開 API 新申請已經關起來，RSS 嘛結束矣，莫去申請 API key，莫抽 cookie，網頁版搜尋就是主力路。

## 環境，前提愛先確認

- 私人電腦 Chrome，Muse for Chrome 裝置瀏覽器，Reddit 已經用你的帳號登入，2026-12-12 實測站內搜尋、r/Taiwanese 社群頁、公開貼文 kap 留言攏讀會著，無付費牆、無擋機器人。
- 開 reddit.com 先確認登入的是你預期用的帳號，若無登入抑是別个帳號，停落來回報，莫用別人的帳號，莫家己輸入密碼。
- 私人電腦無開抑是擴充功能袂用的時陣，照實講查袂著，雲端搜尋 site:reddit.com 揣袂著啥，莫拿雲端結果充數。

## 搜尋 kap 讀貼文

- 用 Reddit 站內搜尋欄揣關鍵字，英文 kap 中文攏會當試，結果愛記錄標題、社群、日期、連結，莫干焦講有揣著。
- 社群頁直接開 r/ 社群名，像 r/Taiwanese 是中文為主的公開社群，r/taiwan、r/Taipei 嘛會當看，頭幾領貼文看即時性。
- 開公開貼文愛讀標題、內文、投票數、留言數，留言區讀代表性的幾領，莫規篇留言複製轉貼。
- 搜尋結果是摘要毋是原文，愛引用抑是判斷的時陣，開原文貼文核對，閣講清楚日期，舊貼文莫當做即時消息。
- 拄著付費牆、驗證、擋機器人的時陣停落來照實回報，莫付費、莫訂閱、莫換帳號硬查。

## 佮其他路的分工

- X 的即時反應交給 grok_x_search_web，Reddit 的長討論 kap 社群經驗用這領。
- 過去 30 日跨來源脈動交給 last30days_pulse，伊會共 Reddit 嘛算入去，單查 Reddit 就用這領。
- 愛寫入第二大腦的時陣，先予使用者看過總結，伊同意才寫，來源連結愛留。

## 輸出

- 先講搜啥、佇佗幾領社群揣著、日期範圍，閣列代表貼文的標題 kap 連結。
- 總結討論的共識 kap 分歧，啥人講的愛分清楚，莫共留言者的意見講做事實。
- 查袂著抑是結果太舊，照實講，莫拿別的來源的內容假做 Reddit 揣著的。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
