# CHANGELOG

版號規則：加新主題升 minor、只修錯字升 patch、大改結構升 major。打 tag 加寫 Release 才算一個版本。

## 未發布（待交叉審核 merge 後打 tag）

- 新增 batch_scheduler（skills-mochi/，大批次等待／平行分派：依賴圖 DAG 三型邊、資源池分雲端／私人 Chrome／額度三池、waiting_on＋owner＋機械可判解鎖、仝檔序列化、WIP 背壓 open PR 提醒線 3／佇列上限 20、鏈式回收；臉書一條龍 146 件實跑對照），2026-12-30 使用者核可、阿文專線討論吸收後上架待交叉審核。

## v1.1.0 — 2026-12-29

- github_public_push_gate 1.1.0（skills-mochi/）gate1 接入 Presidio 機械預掃：`presidio_prescan.py` 雙語引擎＋自訂台灣 recognizer（身分證／統編 checksum、台灣電話），結構化命中 exit 1 擋下、工具缺失 exit 2 不靜默放行、regex 降級明示；釘版 presidio-analyzer 2.2.366／spacy 3.8.21／zh·en_core_web_sm 3.8.0（sha256 對 digest、隔離 venv）；合成樣本 14 例雙引擎結構化 14/14（2026-12-29 實測，PR #16，阿文交叉審核 approve）。

- 新增 chat_archive_transfer（聊天室封存轉移十步：統整完成／未完成／等決定、來源登記補齊、總報告更新、脫敏公開 PR、驗證子代理唯讀對帳、補正、三家複審、使用者確認、交接、最後封存），2026-12-29 上架（PR #14，麻糬交叉審核 approve）。

- knowledge_quality_gate（skills-mochi/）validate 形式門檻改現抽 SCHEMA：主文 L2 候選/不及格字數、sources 下限與建議筆數由 `--schema` 解析，抽不到 exit 2 不用寫死值（2026-12-29 修復 promise 落差，使用者核准修復包，PR #13，阿文交叉審核 approve）。

- 新增 shared_tool_evaluation（工具評鑑解析與排名分開）、capped_mirror_sync（容量上限鏡像分本與互查）、social_timeline_corpus（貼文牆逐篇收集與時間線對照）三領技能，2026-12-28 上架（PR #12，麻糬交叉審核 approve）。
- github_solution_learning 1.0.1 加第三方程式碼執行威脅建模檢查表（資產／信任邊界／攻擊路徑／緩解／誠實邊界）；publish_gate 1.1.1 第一關加公開前威脅思考，引用該檢查表（皆 2026-12-28 維護者拍板，PR #11，麻糬交叉審核 approve）。

- 新增 github_solution_learning（GitHub 搜尋解法學習迴圈）、document_ingestion（文件攝入路由）；skill_security_audit 加 SkillSpector 機械掃描層、publish_gate 加 Presidio 機械預掃（皆 2026-12-27 試點後整合，PR #10，麻糬交叉審核 approve）。

- 麻糬技能首批上傳 skills-mochi/，5 領脫敏上架：ai_worker_dispatch、github_public_push_gate、knowledge_quality_gate、taiwan_knowledge_base_verification、email_management_bulk_cleanup（2026-12-22，PR #9，阿文交叉審核 approve）。
- 輕量 CI 佈建完成：新增 scripts/check_skills.py 機械檢查（PR #6）與 skill-ci workflow（PR #7），SKILL-SCHEMA 第 7 節改為已佈建口徑（PR #8），protect-main 將 check 列為 required status check（皆 2026-12-22，麻糬交叉審核 approve）；新增本 CHANGELOG.md 記錄版本（PR #5）。

## v1.0.0 — 2026-12-22

- 技能庫規則全面 review 一次更新（PR #3）：code_pr 合併口徑改交叉互審、llm_wiki_maintain 同步現行 SCHEMA 與 SYNC 全掃、ai_team_consult／cross_modal_eval／publish_gate 同步雲端五家與 worker scope，README 標維護者並新增協作方式與 SCHEMA 適用分界。
- 技能庫專屬規範定版（PR #4）：新增 SKILL-SCHEMA.md（必填欄位、category 九類、S0／S1／S2 分級、description 上限 600 字元、stale 逐季／半年、skills-mochi/ 專屬資料夾、共用技能單一正本），31 領 skill.yaml 欄位補齊，第一批 12 領 security verdict 補跑全清。
- 倉庫設定照 GitHub 協作指導手冊補齊：protect-main ruleset（要求 PR 與交叉審核 approve、禁止 force push／刪除）、Secret scanning／Push protection／Dependabot alerts 與 security updates、Actions 權限最小化。輕量 CI 設計已入規範，workflow 佈建待私人瀏覽器，佈建前不宣稱已有 CI 把關。
