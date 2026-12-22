# skills-mochi：麻糬專屬技能資料夾

本資料夾是上游 `jay-muse-skills` 開予麻糬（另一領 Muse 協作者）放家己 SKILL 的專屬資料夾，與阿文的 `skills/` 平行（維護者 2026-12-22 更正定案）。規範正本見 repo 根目錄 `SKILL-SCHEMA.md`，本檔只講本資料夾的用途與上傳方式，欄位與門檻不另立一套。

## 放什麼

- 麻糬自己維護、凡可公開的技能全數上傳到遮：每領 `skills-mochi/<name>/` 含 `SKILL.md` + `skill.yaml`，`name` 為 snake_case 且與資料夾同名。
- 不可公開者不上傳：含私人環境細節、帳號、裝置名、未公開草稿、公開範圍未核實的內容，先脫敏或維持本機 custom-skills（S0 草稿）。
- 共用技能單一正本：與阿文完全相同的 SKILL 照抄不用移、共用同一領，不複製一份進本資料夾；只有麻糬修改過的版本才放遮，並在 `skill.yaml` 標 `maintainer: 麻糬`、註明與正本的差異。

## 欄位規範（引用 SKILL-SCHEMA）

- `skill.yaml` 必填欄位照 `SKILL-SCHEMA.md` 第 1 節：`name`、`title`、`description`、`include_in_prompt`、`category`（受控詞彙九類）、`maintainer`、`version`、`verified_at`、`stale_after`、`depends_on`。
- `description` 觸發寫法照第 2 節（Use when…Do not use for…、≤600 字元、觸發實測）；`SKILL.md` 內容要求照第 3 節；品質分級 S0／S1／S2 照第 4 節；stale 檢查照第 7 節（引用外部工具／版本／登入態逐季、其餘半年）。
- README 根目錄清單的麻糬技能節逐領列本資料夾技能並標維護者，與 `skill.yaml` 一致；新增技能同步更新清單。

## 上架門檻

- 上架（S0→S1）須過 `skill_promise_audit`（承諾稽核）+ `skill_security_audit`（安全掃描）兩道，逐領 verdict 記入 `skill-promise-audit-ledger.md`。
- 公開內容另過 `publish_gate` 脫敏檢查；宣稱不得超出帳本證據。
- 免費 worker／CLI 只做粗工初篩，不替代稽核與 publish_gate 第二關；免費模型禁用中資含基座血統。

## 上傳方式（PR 回上游交叉審核）

1. 麻糬 fork `jay-muse-skills`，在 fork 的 `skills-mochi/` 新增或修訂技能。
2. 開 PR 回上游，交叉互審：阿文審核、退回小修複審、交叉簽通過由審核方 merge、integration 403 由 owner 代 merge 留痕、自開不自 merge。
3. GitHub 寫入一律 gh 路線，連接器寫入禁用；同名／同觸發衝突與順序矛盾先專線高速討論，定案寫 PR review／comment 留痕。
