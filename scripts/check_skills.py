#!/usr/bin/env python3
"""jay-muse-skills 輕量 CI 機械檢查（SKILL-SCHEMA.md 第 7 節）。

檢查項目：
1. skills/ 與 skills-mochi/ 每領技能含 SKILL.md + skill.yaml，
   skill.yaml 必填欄位齊全（第 1 節）。
2. name 與資料夾同名且為 snake_case。
3. category 在受控詞彙九類內。
4. description 雙段格式（Use when … Do not use …）且 ≤600 字元。
5. depends_on 指向的 skill 存在於本庫（skills/ 或 skills-mochi/）。
6. README 清單與 skills/、skills-mochi/ 資料夾雙向對帳，
   清單標示的維護者與 skill.yaml maintainer 一致。
7. 隱私 pattern grep：信箱、token 樣式、裝置／家目錄路徑等
   通用 pattern（不寫死任何私人值），掃描全庫文字檔。

任一 FAIL 列明並以 exit 1 結束；全過 exit 0。
只用 Python 標準函式庫，不依賴 PyYAML（skill.yaml 為扁平 key: value，
本腳本內建最小解析器，支援引號字串、inline 清單與 block 清單）。
用法：python3 scripts/check_skills.py [repo 根目錄，預設為腳本上層]
"""

import re
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    "name", "title", "description", "include_in_prompt", "category",
    "maintainer", "version", "verified_at", "stale_after", "depends_on",
]
CATEGORIES = {
    "技能工程", "品質閘門", "查證", "派工顧問", "流程排程",
    "網頁搜尋", "網頁自動化", "文件", "第二大腦",
}
# 維護者專屬資料夾（SKILL-SCHEMA 第 5 節）
MAINTAINER_DIRS = {"skills": "阿文", "skills-mochi": "麻糬"}
DESCRIPTION_MAX = 600

# 通用隱私 pattern：只抓形狀，不寫死私人值。
PRIVACY_PATTERNS = [
    ("信箱", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("API key 樣式", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("私鑰區塊", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("Bearer token", re.compile(r"\bBearer [A-Za-z0-9._-]{20,}\b")),
    ("Windows 家目錄路徑", re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9._-]+")),
    ("Unix 家目錄路徑", re.compile(r"/(?:home|Users)/[A-Za-z][A-Za-z0-9._-]*/")),
    ("裝置主機名樣式", re.compile(r"\bDESKTOP-[A-Z0-9]{5,}\b")),
]
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".txt", ".py", ".json"}


def parse_skill_yaml(text):
    """最小扁平 YAML 解析：key: value、引號字串、inline/block 清單。"""
    data = {}
    current_key = None
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        item = re.match(r"^\s+-\s+(.*)$", raw)
        if item and current_key is not None:
            value = item.group(1).strip().strip("\"'")
            if isinstance(data.get(current_key), list):
                data[current_key].append(value)
            continue
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", raw)
        if not match:
            continue
        key, value = match.group(1), match.group(2).strip()
        current_key = key
        if value == "":
            data[key] = []  # block 清單起頭，或空值
        elif value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            data[key] = [v.strip().strip("\"'") for v in inner.split(",") if v.strip()]
        else:
            data[key] = value.strip("\"'")
    return data


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    failures = []

    def fail(msg):
        failures.append(msg)

    # 收集技能
    skills = {}  # name -> (dir_name, folder, yaml dict)
    for dir_name, maintainer in MAINTAINER_DIRS.items():
        base = root / dir_name
        if not base.is_dir():
            fail(f"{dir_name}/ 資料夾不存在")
            continue
        for folder in sorted(p for p in base.iterdir() if p.is_dir()):
            rel = f"{dir_name}/{folder.name}"
            if not (folder / "SKILL.md").is_file():
                fail(f"{rel}：缺 SKILL.md")
            yaml_path = folder / "skill.yaml"
            if not yaml_path.is_file():
                fail(f"{rel}：缺 skill.yaml")
                continue
            data = parse_skill_yaml(yaml_path.read_text(encoding="utf-8"))
            if folder.name in skills:
                fail(f"{rel}：技能名與 {skills[folder.name][0]}/{folder.name} 重複")
            skills[folder.name] = (dir_name, folder, data)

            # 1. 必填欄位
            for field in REQUIRED_FIELDS:
                if field not in data or (field != "depends_on" and data[field] in ("", [])):
                    fail(f"{rel}：skill.yaml 缺必填欄位 {field}")
            # 2. name＝資料夾、snake_case
            name = data.get("name", "")
            if name != folder.name:
                fail(f"{rel}：name「{name}」與資料夾名不一致")
            if not re.fullmatch(r"[a-z][a-z0-9_]*", folder.name):
                fail(f"{rel}：資料夾名非 snake_case")
            # 3. category 九類
            if data.get("category") not in CATEGORIES:
                fail(f"{rel}：category「{data.get('category')}」不在九類受控詞彙內")
            # 4. description 雙段、≤600 字元
            desc = data.get("description", "")
            if not isinstance(desc, str) or "Use when" not in desc or "Do not use" not in desc:
                fail(f"{rel}：description 缺 Use when／Do not use 雙段格式")
            elif len(desc) > DESCRIPTION_MAX:
                fail(f"{rel}：description {len(desc)} 字元，超過上限 {DESCRIPTION_MAX}")
            # maintainer 與專屬資料夾一致（第 5 節）
            if data.get("maintainer") != maintainer:
                fail(f"{rel}：maintainer「{data.get('maintainer')}」與專屬資料夾維護者「{maintainer}」不一致")
            # version semver、日期格式（verified_at 可標待補）
            if not re.fullmatch(r"\d+\.\d+\.\d+", str(data.get("version", ""))):
                fail(f"{rel}：version「{data.get('version')}」非 semver")
            if data.get("verified_at") != "待補" and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(data.get("verified_at", ""))):
                fail(f"{rel}：verified_at「{data.get('verified_at')}」非 YYYY-MM-DD 或待補")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(data.get("stale_after", ""))):
                fail(f"{rel}：stale_after「{data.get('stale_after')}」非 YYYY-MM-DD")

    # 5. depends_on 指向存在
    for name, (dir_name, _folder, data) in skills.items():
        deps = data.get("depends_on", [])
        if not isinstance(deps, list):
            fail(f"{dir_name}/{name}：depends_on 非清單")
            continue
        for dep in deps:
            if dep not in skills:
                fail(f"{dir_name}/{name}：depends_on 指向不存在的 skill「{dep}」")

    # 6. README 清單對帳
    readme_path = root / "README.md"
    if not readme_path.is_file():
        fail("README.md 不存在")
    else:
        listed = {}
        for line in readme_path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^- ([a-z][a-z0-9_]*)[：:]", line)
            if m:
                listed[m.group(1)] = line
        for name, (dir_name, _folder, data) in skills.items():
            if name not in listed:
                fail(f"README 清單缺 {dir_name}/{name}")
            elif f"維護者：{data.get('maintainer')}" not in listed[name]:
                fail(f"README 清單 {name} 維護者標示與 skill.yaml maintainer「{data.get('maintainer')}」不一致")
        for name in listed:
            if name not in skills:
                fail(f"README 清單列了不存在的 skill「{name}」")

    # 7. 隱私 pattern grep（排除 .git 與本腳本自身，pattern 原文不算命中）
    self_path = Path(__file__).resolve()
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        if ".git" in path.parts or path.resolve() == self_path:
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        for lineno, line in enumerate(lines, 1):
            for label, pattern in PRIVACY_PATTERNS:
                if pattern.search(line):
                    fail(f"隱私 pattern 命中（{label}）：{path.relative_to(root)}:{lineno}")

    if failures:
        print(f"FAIL：{len(failures)} 項")
        for msg in failures:
            print(f"  - {msg}")
        return 1
    print(f"PASS：{len(skills)} 領技能全過（欄位／name／category／description／depends_on／README 對帳／隱私 pattern）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
