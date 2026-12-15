# YouTube 字幕與逐字稿

## 目標

- 提著 YouTube 影片的字幕抑是逐字稿，予使用者會當讀、引用、總結影片講啥。
- 有字幕的先提字幕，無字幕的才行語音辨識，兩條路愛講清楚行佗一條。
- 干焦提字幕 kap 音訊，莫下載規領影片來囥，莫共逐字稿規篇複製轉貼，總結 kap 短引用就好。

## 環境，前提愛先確認

- 本機電腦經 Desktop Commander Remote 操作，先用 list_devices 確認佇線，毋佇線就照實講查袂著，莫硬查。
- yt-dlp 佇 <本機路徑> 佇仝資料夾的 .venv，2026-12-12 裝的版本是 2026.12.06，共用 uv 的 Python，莫重裝、莫徙位。
- 私人電腦 CPU 是 本機 CPU，2 核 4 緒，語音辨識會行毋過慢，2026-12-12 實測 Breeze-ASR-26 int8 載入模型約 70 秒，65 秒音訊轉錄超過 10 分鐘猶未完全收尾，約九倍以上即時時間，干焦適合短片批次，長影片愛先共使用者講愛等偌久，估計愛照這个倍率算，莫亂估。faster-whisper 愛配 av 15 版，av 19 版會佮 faster-whisper 1.2.1 相衝突解碼失敗。
- 主控台先 chcp 65001，閣設 PYTHONIOENCODING=utf-8，中文才袂亂碼。
- yt-dlp 指令愛加 --js-runtimes node，私人電腦有 node，莫加會漏格式。

## 有字幕的路

- 先查字幕軌，用 yt-dlp --dump-json --skip-download 看 subtitles kap automatic_captions 有佗幾領語言。
- 人工字幕優先，自動字幕做後備，語言先揣 zh-Hant、zh-TW、zh、en，攏無才提其他語言閣翻譯，愛講清楚提著的是佗一領軌。
- 干焦下載字幕，用 --write-sub --write-auto-sub --sub-lang zh-Hant,zh-TW,zh,en --sub-format vtt --skip-download，莫下載影片。
- 字幕檔愛清氣，自動字幕是滾動重複的，去掉時間戳標籤、重複行、HTML 標籤，併做有時間的段落，才會當引用。
- 台語影片真濟無字幕，2026-12-12 試驗搜台語教學五領前三領攏無中英字幕，揣無字幕毋是失敗，是愛換無字幕的路，愛照實講。

## 無字幕的路

- 先共使用者講這領影片無字幕，愛行語音辨識，速度 kap 準確度攏佮字幕無仝。
- 音訊用 yt-dlp -f bestaudio 干焦提音訊，莫提影片。
- 台語 kap 華語混講用 Breeze-ASR-26，faster-whisper int8 量化版，模型佇本機工具資料夾的 breeze26-int8 資料夾，輸出是華語漢字毋是台語正字，愛台文愛閣經 Taigi Production 轉寫，愛先講清楚。
- 華語為主的影片會當用 Breeze-ASR-25，台灣華語 kap 華英混講較準。
- 辨識設定 language 設 zh，no_repeat_ngram_size 設 8 防止重複迴圈，vad_filter 開，beam_size 先用 1 求緊，準確度愛閣較好才用 5 閣共使用者講愛等較久。
- 轉錄結果愛標時間段，聽無清楚的所在照實標，莫家己補字。
- Groq 免費 key 已經連接做自訂連接器 custom.groq，2026-12-12 實測 whisper-large-v3-turbo 轉 64 秒音訊干焦 1.4 秒，時間戳分段真細，毋過台語詞會變做華語諧音錯字。完整版 whisper-large-v3 會規段台語漏掉，莫用。Groq 是緊的彼層，長影片無字幕先用伊，Breeze-ASR-26 是準的彼層，干焦短片抑是愛核對的段落才用。音訊送去 Groq 是送去第三方，私人音訊愛先問使用者。指令是 python3 <工作區路徑> 音訊檔 whisper-large-v3-turbo。
- 模型猶未下載好抑是私人電腦毋佇線的時陣，後備路是 Gemini 抑是 NotebookLM 貼連結，毋過 in 可能干焦看標題簡介，結果愛核對，莫全信，愛講清楚是後備路。

## 備援

- yt-dlp 予人擋抑是改版歹去的時陣，用 scrapling_private_fetch 彼領 skill 的方法，Fetcher 提影片頁 HTML，挖 ytInitialPlayerResponse 內底的 captionTracks 字幕網址閣提字幕。
- Scrapling 無 YouTube 專門模板，頁面結構一改就可能斷，干焦做備援，莫做主力。

## 輸出

- 先講行佗一條路，提著佗一領字幕軌抑是用佗一領辨識模型，閣講影片標題、長度、連結。
- 總結影片講啥，重要句附時間戳短引用，莫規篇逐字稿貼出來。
- 使用者愛規篇逐字稿的時陣，存做檔案予伊，講清楚是字幕原文抑是辨識結果，辨識結果有錯誤率。
- 愛寫入第二大腦的時陣，先予使用者看過總結，伊同意才寫。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
