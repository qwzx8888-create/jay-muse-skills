#!/usr/bin/env python3
"""推公開前 manifest 覆蓋檢查（2026-12-30 PR #153-#182 教訓）。

根因：github_public_push_gate 清單與 lint 皆無 mirror-manifest 檢查，
新頁未列 manifest 就推 PR，CI 才擋，30 領全紅。本腳本機械擋下：
本批每一新頁（repo 相對路徑）在「本分支將推的 manifest」恰好一列，
owner 符合分工（notes/taiwan-culture/ = mochi，其餘 arwen），
所屬筆記本列數 <=50。任一不過 exit 1，不推、不開 PR。

用法：
  check_manifest_coverage.py --manifest <本分支mirror-manifest.json> \
      notes/taiwan-culture/xxx.md [更多新頁...]
  check_manifest_coverage.py --manifest <...> --pages-file <每行一頁>
manifest 讀不到/格式錯 exit 2 擋下，不靜默放行。
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

MAX_SOURCES = 50


def expected_owner(rel: str) -> str:
    return "mochi" if rel.startswith("notes/taiwan-culture/") else "arwen"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--pages-file")
    ap.add_argument("pages", nargs="*")
    args = ap.parse_args()

    pages = list(args.pages)
    if args.pages_file:
        pages += [ln.strip() for ln in Path(args.pages_file).read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not pages:
        print("FAIL: 未給本批新頁清單，無法檢查 manifest 覆蓋，擋下不推")
        return 2
    try:
        entries = json.loads(Path(args.manifest).read_text(encoding="utf-8"))["entries"]
    except Exception as e:  # noqa: BLE001
        print(f"FAIL: manifest 讀不到/格式錯（{e}），擋下不推")
        return 2

    by_path = {}
    for e in entries:
        by_path.setdefault(e["path"], []).append(e)
    nb_counts = Counter(e["notebook"] for e in entries)

    errors = []
    for page in pages:
        rows = by_path.get(page, [])
        if not rows:
            errors.append(f"{page}: 未列入 mirror-manifest（漏分工），補列後才推")
            continue
        if len(rows) > 1:
            errors.append(f"{page}: manifest 重複 {len(rows)} 列（重工）")
        e = rows[0]
        want = expected_owner(page)
        if e.get("owner") != want:
            errors.append(f"{page}: owner={e.get('owner')}，分工規則應為 {want}")
        if nb_counts[e["notebook"]] > MAX_SOURCES:
            errors.append(f"{page}: 筆記本 {e['notebook']} {nb_counts[e['notebook']]} 來源 > {MAX_SOURCES}，開第二本")
        if e.get("status") not in ("pending", "mirrored"):
            errors.append(f"{page}: status={e.get('status')} 不合法（pending|mirrored）")

    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        print(f"manifest 覆蓋檢查 FAIL {len(errors)} 項，擋下不推、不開 PR")
        return 1
    print(f"manifest 覆蓋檢查 PASS：本批 {len(pages)} 頁全列入、owner/上限/status 合規")
    return 0


if __name__ == "__main__":
    sys.exit(main())
