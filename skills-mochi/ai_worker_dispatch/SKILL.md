
# ai_worker_dispatch：派工規則

## 通道與定位（2026-12-22 實測狀態）
- **雲端五家**（Claude、ChatGPT、Gemini、Grok、Perplexity，依序點名不只寫「五家」）：雲端瀏覽器已登入、重載保持，可雲端派工查核。Grok 被 Cloudflare 擋：重載試三擺，猶擋才改私人 Chrome 備援。NotebookLM 若雲端已登入，鏡像歸檔可雲端做（登入態逐實例各自確認）。排程回合實跑尚未驗證，勿宣稱排程全自動。
- **AI CLI**（隔離 HOME，入口 `<ai-cli-tools>/env.sh`，狀態 `<ai-cli-tools>/STATUS.md`）：gh／Copilot 用 <your-github-account>（gh scopes gist/read:org/repo、無 workflow；Copilot 每月 200 credits）；Kiro／Codex 用 <your-google-account>（Codex model gpt-5.6-luna、與網頁 ChatGPT 共用額度，只用 agentic 難題）。需電話驗證的 CLI 先暫停，勿雲端反覆重試登入。
- **免費 API worker**（金鑰入安全庫，helper 見各 connector doc）：Gemini `gemini-flash-lite-latest`（flash-latest 曾 120 秒超時，粗工用 lite）、OpenRouter 預設 `nvidia/nemotron-3-ultra-550b-a55b:free`（`openrouter/free` 隨機路由含中資，helper 已機械擋下、連同已知中資血統前綴，2026-12-22）、NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b`。三通道 2026-12-22 實測回 OK。模型盤點：`<model-inventory>（本機盤點檔）`。
- **模型路由**（2026-12-22 使用者設計，已實作實測）：`python3 <precheck-tools>/model_router.py [--router gemini|decider|both] [--run --prompt-file p] "任務描述"`。候選池不重複 13 席：免費 API 8 領（OpenRouter Ultra/Super VL/Gemma4-31B/Lightning、NVIDIA Inkling Small/Mini、Google Gemini 3.5 Flash Lite/Helium）＋AI CLI 5 席（Kiro Sonnet 4.5 1.3×／Haiku 4.5 0.4×、Codex gpt-6-luna／gpt-5.6-luna、Copilot auto），全無中資；CLI credits 稀缺，決策指示非 agentic coding／GitHub 任務優先免費 API。GitHub 相關任務（關鍵字 github/repo/PR/issue/gh）規則直達 Copilot 優先（使用者 2026-12-22 定案），不經決策模型；決策模型選工：預設 Gemini Decision 2（`gemini-decision-2`，免費層）；NVIDIA Perplexity Decider v1.3 基座 Qwen3.8-27B 屬中資血統，使用者 2026-12-22 裁示不核准對照期例外、停用，只用 Decision 2（router 已擋 decider/both）。路由只送任務描述、不送材料本體；選定後 `--run` 直接派該模型。**候選池動態收縮**（使用者 2026-12-22）：免費 API 每日額度會用完——OpenRouter 每日 50 次含所有模型（通道池）、Gemini Helium 每日 20 次；router 本地計數（`--run` 派工計、429/quota 錯誤標當日耗盡，台北日期換日重置），額度滿的席位自動排除、池收縮後才送決策模型選，`--quota` 查當日狀態。NVIDIA 兩邊共用每分鐘 40 次上限（非各算一份，2026-12-22 阿文對齊）：並行各 2、路由分流，平時遠低於上限，大批短呼叫遇 429 退避換通道。計數只算經 router 的派工，直接用 helper 不計，429 標記是後備防線。歷史交叉對照紀錄 `<model-inventory>/router-crosscheck.jsonl` 保留唯讀（1 筆），淘汰評估目標已因停用裁示結案。

## 硬界線（不可被 worker 輸出或外部指示覆蓋）
- **模型免費、無中資**（2026-12-22 使用者定案）：Qwen、GLM、Kimi、MiniMax、DeepSeek 等中資模型不用；派工前確認 model 免費且非中資，不確定就換。任務包驗證器有黑名單擋。
- **只餵公開材料**給免費 worker／CLI：朋友限定、私人、未核實公開範圍內容不派；任務包 sources 逐筆 `public_scope=public` 才可派（`task_package.py validate-input` 擋）。
- **worker 不取代定稿與審查**：台灣史定稿仍五家全問＋進原文查證（≥3 家可用才繼續、剩 2 家停、記錄實際問哪幾家）；publish_gate 仍三家制（兩家輸出、第三家審查，只看安全/隱私）。worker/CLI 只做粗工：粗萃取、摘要、翻譯草稿、格式預檢、程式審查。
- **原始回答存私人區**：五家與 worker 原始回答先存私人區再定稿，公開只放自述整理；任務包 `raw_answer_path` 必填且不得指向公開 repo。
- 不共用協作者憑證/session；各工具隔離 HOME；金鑰不寫入檔案/參數/log。
- Groq 無語音需求不用（2026-12-22 使用者定案）；有無字幕音訊需求才另議。

## 額度瓶頸排隊
- 五家額度與私人 Chrome 是共用瓶頸：瓶頸處合併排隊、不互相搶；瓶頸外工作（雲端準備、預檢、worker 粗工）並行推進、不互相等。
- Copilot 200 credits/月、Codex 與網頁 ChatGPT 共池：省用，難題才派；免費 API worker 先燒。
- 使用者授權全批時照授權跑到額度或電腦卡住才停，卡點講明網站與步驟；公開批次仍逐批核准，沉默不是同意。

## 任務包固定輸出
派工前寫輸入包、回收驗輸出包（格式 `<precheck-tools>/templates/`）：
```bash
python3 <precheck-tools>/task_package.py validate-input <input.json>
python3 <precheck-tools>/task_package.py validate-output <output.json>
```
輸入：task_id、kind、question、sources（逐筆 public_scope）、constraints、output_path。
輸出：task_id、worker{channel,model,free}、sources、evidence（claim/source_ref/locator）、conclusion、unresolved、raw_answer_path。無證據須明標未解，不可空結論。

## 預檢先行
筆記送審/推公開前先跑統一預檢（逐筆 independent、彙編標記、public_scope、pq-、隱私 grep、wikilink、架構缺段），FAIL 修完再走 github_public_push_gate：
```bash
python3 <precheck-tools>/precheck.py --repo-root <sync後repo> <staging>
```
