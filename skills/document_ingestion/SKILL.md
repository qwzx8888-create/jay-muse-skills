# 文件攝入（PDF/DOCX 轉 Markdown）

2026-12-27 照第一梯隊機械層試點裁決整合（維護者拍板）。證據：本機試點報告（三方對照實測與裁決表，未隨技能公開）。合成單頁測試只證明管線與閱讀順序，不證明真實多頁史料（混排、印章、手寫）品質，使用時抽查。

## 路由（先偵測文字層，再選工具）

1. **偵測文字層**：用 pypdfium2 計每頁字元數。無文字層（掃描件）直接進待 OCR 佇列（見下），不硬轉。
2. **有文字層、橫式 PDF 或 DOCX → MarkItDown 0.1.10（主力）**
   - 實測：橫式 CER 0、表格保留、註腳保留；DOCX CER 0、#／## 標題層級正確、表格保留。venv 275M、單檔 1.1–4.1 秒、MIT、無模型下載。
   - 已知邊界：橫式 PDF 標題無 # 層級；直式會橫向逐列誤讀成假表格（CER 0.973，順序全錯），直式禁用此路；無 OCR，掃描件輸出 0 字元。
3. **直式史料或閱讀順序異常 → docling 2.159.2 native pipeline（備援）**
   - 實測：直式 CER 0、閱讀順序完全正確，是三方唯一順序正確者；橫式與 DOCX 亦 CER 0，但表格攤平成逐格段落、標題無層級（DOCX 層級整體降一級）。venv 1.9G、單檔含啟動 18.3–29.5 秒（實際轉換 0.1–2.35 秒，載入 torch 佔大頭）、MIT。
   - 後處理必做：直式輸出逐字一段，須依欄併字還原欄文後才可讀；併欄結果抽查欄序（右至左）與欄內順序（上而下）。
   - 只用 native pipeline。standard pipeline（layout／table／OCR 模型）2026-12-27 實測卡在 HuggingFace 匿名下載限流未驗證，且雲端 VM 載入模型時可用記憶體跌至約 99MB 接近 OOM；未另案驗證前不得宣稱 standard 品質，重型批次適合私人電腦。
4. **掃描無文字層 → agy 雲端 OCR（2026-12-27 實測補齊，本機試點報告）**
   - 本機三方 OCR 未驗證（MarkItDown 無 OCR；docling standard 與 MinerU 模型下載卡 HF 限流），雲端 OCR 擇一裁決用 agy：掃描橫式 99 字與直式 74 字 CER 皆 0、直式欄序正確、兩頁批次 16.7 秒、無幻覺補字（乾淨合成小樣本，不可外推噪點/異體字/手寫/表格）。
   - 路線：pdftoppm 200dpi 轉頁圖 → agy prompt 寫圖片絕對路徑要求讀取轉錄（無圖片旗標，agy 以工具讀圖）→ NFKC → L0 候選。prompt 固定加「看不清用 □ 不要猜測」。
   - 邊界：圖片送雲端帳號，僅限公開/非敏感文件；私人文件送出前先經使用者核准。不得把整頁圖 base64 內嵌進 Markdown。

## 安裝（隔離 venv、鎖版成對）

不裝進正式系統；每套工具獨立 venv，用完可刪，指令可重現：

```bash
python3 -m venv venv-markitdown
venv-markitdown/bin/pip install "markitdown[pdf,docx]==0.1.10"

python3 -m venv venv-docling
# 先裝 CPU 版 torch＋torchvision 成對，再裝 docling；
# PyPI 預設 torchvision 與 CPU torch 不匹配（torchvision::nms 不存在），順序反了會壞
venv-docling/bin/pip install torch==2.16.0+cpu torchvision==0.29.2+cpu --index-url https://download.pytorch.org/whl/cpu
venv-docling/bin/pip install docling==2.159.2
```

版本升級須重跑合成測試集（本機試點 inputs 與 score.py）確認 CER 未退化，才更新鎖版。

## 產出處理

1. **NFKC 正規化**：轉換後做 Unicode NFKC。實測字型會把「理／例／年」等映射為相容表意字，NFKC 後與原文一致；不正規化會污染搜尋與比對。
2. **只進 L0 候選**：產出 Markdown 是攝入候選，不是事實。原始檔保留不刪；經 knowledge_quality_gate 分級、查證後才入條目主文，不得直接當事實引用。
3. **登記**：每份產出在 sources 登記附工具、版本、耗時、CER 抽查結果（抽 1–2 頁與原檔逐字比對），順序或表格異常就改走備援路或標人工校對。
4. 私人文件不送外部 OCR／轉換服務；雲端 OCR 若日後採用，私人史料送出前先經使用者同意。

## MinerU 雲端不用（理由）

MinerU 4.5.6：4.x 改為常駐 server＋SQLite 文件庫＋telemetry，本地 parse 預設 disabled、預設指向遠端 mineru.net，與「真相在 Markdown+git、工具可丟棄」原則反向；模型下載卡 HF 限流、ModelScope 逾時，未完成任何轉換量測；Apache-2.0 附加條款（商用／線上服務額外條件）未逐條核對。裁決：雲端不用，私人電腦再觀察；即使日後試用也只隔離跑、產出即搬走，不讓它當文件庫。

## 退出條件

- 兩路皆產純 Markdown、無資料庫鎖定，隨時可換工具，產出與登記不依賴工具存活。
- MarkItDown 或 docling 升級後 CER 退化、或真實史料抽查錯誤率高到需逐頁人工校對，該路降為人工處理並回學習帳本記錄。
- agy OCR 為雲端通道：額度（週限額）或登入失效時掃描件回待 OCR 佇列登記，不得宣稱已轉換；真實史料噪點品質待首批實件驗證後回填。
