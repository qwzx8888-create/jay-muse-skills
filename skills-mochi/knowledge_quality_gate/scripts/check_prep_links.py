#!/usr/bin/env python3
"""prep 連結對帳檢查（2026-12-30 taigi-228-talk 漏收 YouTube 連結教訓）。

prep/prompt 內的主題材料外部連結（URL、YouTube 影片 id）必須逐條出現在
定稿筆記的 sources 或正文，漏收 FAIL 擋推。facebook.com 連結屬公開邊界
扣留範圍，另列不擋；--include-facebook 時一併檢查。

用法：
  check_prep_links.py --note <定稿.md> <prep檔...>
exit 0 全收錄；1 有漏收；2 用法/讀檔錯誤。
"""
import argparse
import re
import sys
from urllib.parse import parse_qs, urlparse

URL_RE = re.compile(r"https?://[^\s\)\]\"'<>，。；、]+")
YT_ID_RE = re.compile(
    r"(?:youtu\.be/|youtube\.com/(?:watch\?v=|shorts/|embed/|live/))([A-Za-z0-9_-]{6,20})"
)
YT_BARE_ID_RE = re.compile(r"(?:影片\s*id|video\s*id|YouTube\s*id)\s*[:：]?\s*([A-Za-z0-9_-]{6,20})", re.I)


def norm_url(u: str) -> str:
    u = u.rstrip(".,;，。；")
    p = urlparse(u)
    host = p.netloc.lower().removeprefix("www.")
    path = p.path.rstrip("/")
    qs = parse_qs(p.query)
    keep = {k: v for k, v in qs.items() if k in ("v", "id", "p")}
    q = "&".join(f"{k}={v[0]}" for k, v in sorted(keep.items()))
    return f"{host}{path}" + (f"?{q}" if q else "")


def extract(text: str):
    urls = {norm_url(u): u for u in URL_RE.findall(text)}
    yt_ids = set(YT_ID_RE.findall(text)) | set(YT_BARE_ID_RE.findall(text))
    return urls, yt_ids


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--note", required=True, help="定稿筆記 .md")
    ap.add_argument("--include-facebook", action="store_true",
                    help="facebook.com 連結也檢查（預設另列不擋）")
    ap.add_argument("prep", nargs="+", help="prep/prompt 檔")
    args = ap.parse_args()

    try:
        note = open(args.note, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL exit2：讀不到定稿 {args.note}: {e}", file=sys.stderr)
        return 2
    note_urls, note_yt = extract(note)
    note_norm = set(note_urls)

    missing, fb_skipped, total = [], 0, 0
    for path in args.prep:
        try:
            text = open(path, encoding="utf-8", errors="replace").read()
        except OSError as e:
            print(f"FAIL exit2：讀不到 prep {path}: {e}", file=sys.stderr)
            return 2
        urls, yt_ids = extract(text)
        for norm, raw in sorted(urls.items()):
            if "facebook.com" in norm and not args.include_facebook:
                fb_skipped += 1
                continue
            total += 1
            yt = YT_ID_RE.search(raw)
            if norm in note_norm or (yt and yt.group(1) in note_yt):
                continue
            missing.append((path, raw))
        for vid in sorted(yt_ids):
            if any(vid in u for u in urls.values()):
                continue  # 已由 URL 條目涵蓋
            total += 1
            if vid not in note_yt and vid not in note:
                missing.append((path, f"YouTube影片id {vid}"))

    print(f"prep 連結對帳：檢查 {total} 條（facebook 扣留另列 {fb_skipped} 條），"
          f"漏收 {len(missing)} 條")
    for path, raw in missing:
        print(f"FAIL 漏收：{raw}（prep 出處 {path}）未出現在定稿 sources/正文")
    if missing:
        print("結論：漏收 FAIL，補入 sources（公開連結）或明標扣留理由後重跑，不得推公開。")
        return 1
    print("結論：prep 連結全收錄 PASS。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
