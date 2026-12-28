# 有容量上限的鏡像分本、manifest 檢查佮互相驗證

## 先算容量，閣定分本鍵

- 開始進前先查目標系統現行方案的兩層上限：上濟會當開幾个容器、逐个容器上濟囥幾个來源，兩數相乘才是規个鏡像的總容量。方案佮上限會改，逐擺照當下查著的數字算，莫共舊數字當永久規則。
- 分本鍵愛佮查詢方式對齊，毋是照容量硬湊。主題型內容一種分類一本，彼類滿上限才開同類第二本；歷史型內容照時期分本，彼時期滿上限才開下一本。分類猶細、干焦一兩個來源嘛獨立一本，莫為著囥滿共無關係的分類濫做伙。
- 兩種浪費攏愛避：一主題開一本、逐本干焦囥幾个來源，容器數先用完；抑是干焦一本掛目錄佮規範、內文無入去，查詢干焦讀會著目錄，鏡像等於半套。符合入鏡資格的逐頁內文攏愛入鏡像，目錄頁本身嘛是其中一頁，毋是代替規庫。
- 協作者已經分好的部分照伊的分本方式留咧，莫共伊的容器重新安排。家己的方法更正干焦改家己負責的範圍，檢查規則嘛明寫佗一邊的分本由佗一邊定。

## 分工寫入 manifest，檢查交自動化

- 真相層干焦一領，鏡像是單向衍生層，會當丟棄重建，毋反向回寫真相層。鏡像佮真相層差幾版、差幾檔，先用版本對照算出來，差傷濟就整庫換新，莫干焦補新頁講同步。
- 逐頁分工寫入一份 manifest 做分工真相，內容真相猶是真相層彼領，逐列至少標負責人、目標容器、狀態佮鏡像當下的內容 hash。兩个以上的人抑是代理分工鏡像時，逐頁干焦一个負責人，範圍愛無重疊、無空缺，莫重工嘛莫漏。
- 共 manifest 檢查掛入既有 CI 抑是檢查腳本，擋四款：漏列、重複列、單一容器超過來源上限、負責人抑是分類囥毋著本。鏡像了後真相層彼頁閣改，hash 對袂著就列 stale 警告，予逐日同步照清單更新，莫默默當猶新鮮。
- 檢查腳本愛實測才算數：正常清單通過一擺，閣故意做一列重複加一列漏列，確認真的 FAIL。干焦寫好腳本無實測，毋通宣稱自動化已經顧袂漏。

## 宣稱鏡像現況進前先看實際來源清單

- 講鏡像有做、有好好利用抑是已經同步進前，先佇持有登入態的瀏覽器實例內底打開目標系統，逐个容器看實際來源清單佮來源數。容器名稱叫啥物，毋證明內底囥的是啥物，名稱對、內容可能是外來來源，家己的頁一頁攏無嘛有可能。
- 登入態逐瀏覽器實例毋共享，跨日敢猶佇愛當下驗證，莫因為幾日前收進雲端就假設今仔日猶登入咧。查著已登出就照實講盤點卡佇登入佮愛重新登入，莫共查袂著講做無鏡像抑是已經確認。
- 查著既有容器內底有外來抑是來歷不明的來源時，先列清單予使用者決定去留，莫擅自刪除。使用者講先留咧莫動，就佇旁邊新建家己的容器，彼幾本原封不動，閣共這个決定記入 manifest 抑是狀態檔。
- 實際囥來源時逐个容器做煞隨驗證：容器內底來源數佮列表頁顯示的來源數兩處攏對，失敗的來源逐領列出來，莫用替代來源默默補齊。驗證過才共 manifest 狀態改做已鏡像並回填 hash。

## 入鏡資格佮品質等級分開

- 內容的品質等級（草稿、已查證、會當公開宣稱定版）佮敢會當入鏡像查詢，是兩个無仝的軸。草稿入鏡像是予查詢讀會著，回答愛標草稿猶未人工簽核，毋是共草稿講做定版。
- 規範寫草稿毋入鏡像、毋過全庫攏是草稿時，照字面執行鏡像就會空空，這是規則衝突，愛佇囥來源進前共衝突佮後果列出來予使用者裁示。莫家己違反規範硬囥，嘛莫照字面做出空鏡像閣講有同步。
- 裁示了後共新規則寫轉規範佮 manifest 檢查，予兩邊照仝一版執行。某一類內容本來就袂當達到上懸等級時，毋以彼个等級做鏡像門檻，誠實標級就好。

## 互相檢查，毋自查

- 兩邊鏡像的容器用共享連結抑是檢視者權限予對方唯讀看會著，逐本共享狀態愛實際確認並回填 manifest，莫假設開了就自動共享。
- 檢查分工是互相檢查，毋是自查：逐邊開對方的容器，對 manifest 產出的應有來源清單逐項核來源數、名稱抑是 URL、狀態，閣抽問幾題驗證查詢有引用著正確的頁。結果寫入 PR 留言抑是仝款會當稽核的所在。
- 兩層檢查分開講：CI 顧 manifest 本身敢一致，互查顧實際容器佮 manifest 敢一致。CI 綠毋證明容器內底真的囥對，容器囥對嘛毋證明 manifest 無漏列。
- 回報時分開講逐个容器的來源數、失敗幾領、佗幾本猶 pending、佗幾本是既有外來來源無動。干焦做完家己負責的範圍，就干焦講彼範圍，協作者彼邊猶未做的明寫猶未做。
- 真相層 merge 新增頁了後，先前「全部 mirrored」的數字隨過期。重算已鏡像加 pending 兩數才回報，新頁照分工標負責人佮 pending 入 manifest，其他鏡像索引落後幾頁嘛做伙講，莫閣沿用新增進前的全完成講法。

## Available connectors

- [Notion](/opt/hatch/connectors/notion/CONNECTOR.md) for reading and updating Notion mirror pages when the mirror target is Notion.

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading the truth-layer repository, its version diff and the manifest pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [NotebookLM](https://notebooklm.google.com/) for notebook and source inventory and for loading sources when the mirror target is NotebookLM. Carry the container list, the per-container source list and the cap into the browser task, and verify each container source count there and on the home list.

## Alternatives for better results

- 容器上限傷細、分類閣濟時，先照分類大細估逐類會長到幾本，予分本鍵佇庫長大進前就定好，莫等容器用完才整庫重分。

- 目標系統無 manifest 檢查通掛時，至少逐擺同步產出一份應有來源清單檔，予互查彼邊會當逐項對，莫干靠口頭講囥好矣。
