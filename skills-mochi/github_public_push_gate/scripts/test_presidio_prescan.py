#!/usr/bin/env python3
"""presidio_prescan 合成樣本回歸測試（全部 synthetic，禁用真實私人資料）。

身分證／統編以 checksum 演算法生成虛構號碼；手機／市話用全零尾碼；
email 用 example.invalid 保留網域（字串拼接，避免隱私 grep 誤判）；
信用卡用公開測試卡號形狀。跑法：
  python3 test_presidio_prescan.py            # regex 引擎必跑
  <presidio venv>/bin/python test_presidio_prescan.py   # 加跑 presidio 引擎
Presidio 未安裝時明標 SKIP，不假裝通過。
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import presidio_prescan as ps  # noqa: E402


def make_tw_id(letter="A", gender="1", body="2345678"):
    """以 checksum 演算法生成 synthetic 身分證字號（虛構）。"""
    prefix = letter + gender + body
    for check in "0123456789":
        candidate = prefix + check
        if ps.tw_id_checksum_ok(candidate):
            return candidate
    raise AssertionError("無法生成 synthetic TW_ID")


def make_tw_ubn(body="1234567"):
    for check in "0123456789":
        candidate = body + check
        if ps.tw_ubn_checksum_ok(candidate):
            return candidate
    raise AssertionError("無法生成 synthetic TW_UBN")


SYNTHETIC_EMAIL = "synthetic.prescan" + "@" + "example.invalid"

# (案例名, 文本, 應命中結構化類型集合)
def cases():
    tw_id = make_tw_id()
    tw_id_bad = tw_id[:-1] + str((int(tw_id[-1]) + 1) % 10)
    ubn = make_tw_ubn()
    ubn_bad = ubn[:-1] + str((int(ubn[-1]) + 1) % 10)
    # 確保壞例真的 checksum 不符（+1 可能仍符 %5 規則時換一位）
    while ps.tw_ubn_checksum_ok(ubn_bad):
        ubn_bad = str((int(ubn_bad[0]) + 1) % 10) + ubn_bad[1:]
    return [
        ("tw_id_命中", f"申請人身分證字號 {tw_id}（synthetic）", {"TW_ID"}),
        ("tw_id_checksum錯誤不命中", f"編號 {tw_id_bad}（synthetic 壞例）", set()),
        ("tw_ubn_命中", f"統一編號 {ubn}（synthetic）", {"TW_UBN"}),
        ("tw_ubn_checksum錯誤不命中", f"訂單編號 {ubn_bad}（synthetic 壞例）", set()),
        ("手機_命中", "聯絡手機 0900-000-000（synthetic）", {"PHONE_NUMBER"}),
        ("手機國際格式_命中", "mobile +886 900 000 000（synthetic）",
         {"PHONE_NUMBER"}),
        ("市話_命中", "市話 02-0000-0000（synthetic）", {"PHONE_NUMBER"}),
        ("email_命中", f"信箱 {SYNTHETIC_EMAIL}（synthetic）",
         {"EMAIL_ADDRESS"}),
        ("信用卡_命中", "測試卡號 4111 1111 1111 1111（synthetic）",
         {"CREDIT_CARD"}),
        ("信用卡_luhn錯誤不命中", "編號 4111 1111 1111 1112（synthetic 壞例）",
         set()),
        ("地址姓名_結構化零命中",
         "王小明住佇台北市中正區範例路一段1號（synthetic 虛構人物地址）", set()),
        ("史料文本_結構化零命中",
         "蔣渭水 1921 年創立台灣文化協會，佇台北大稻埕活動。", set()),
        ("hanlo乾淨段落_零命中",
         "這領技能是公開進前上尾一關，兩關攏過、使用者核准，才會當公開。",
         set()),
        ("混合_多類型命中",
         f"申請人 {tw_id}，手機 0900-000-000，信箱 {SYNTHETIC_EMAIL}"
         "（synthetic）",
         {"TW_ID", "PHONE_NUMBER", "EMAIL_ADDRESS"}),
    ]


def run_engine(name, scan_fn):
    failures = []
    for case_name, text, expected in cases():
        hits = ps.dedupe(scan_fn(text))
        got = {h["entity"] for h in hits if h["entity"] in ps.STRUCTURED}
        status = "PASS" if got == expected else "FAIL"
        if got != expected:
            failures.append(case_name)
        print(f"[{name}] {status} {case_name}：期望 {sorted(expected)}"
              f"、實得 {sorted(got)}")
    return failures


def main():
    failures = run_engine("regex", ps.regex_scan)
    try:
        engines = ps._build_engines(structured_only=False)
    except RuntimeError as exc:
        print(f"[presidio] SKIP（未安裝／模型缺失）：{exc}")
    else:
        failures += run_engine(
            "presidio", lambda t: ps.presidio_scan(engines, t, False))
        # 弱提示與 allowlist：史料人名提示可被 allowlist 抑制，
        # 結構化命中不得被 allowlist 放行（以 dedupe 後過濾邏輯驗證）。
        text = "蔣渭水佇台北大稻埕演講（synthetic 測試句）"
        weak = [h for h in ps.dedupe(ps.presidio_scan(engines, text, False))
                if h["entity"] in ps.WEAK
                and ps.weak_hint_plausible(text[h["start"]:h["end"]],
                                           h["entity"])]
        print(f"[presidio] 弱提示（PERSON／LOCATION）：{len(weak)} 領"
              f" {[(h['entity'], text[h['start']:h['end']]) for h in weak]}")
    if failures:
        print(f"FAIL：{failures}")
        return 1
    print("PASS：合成樣本結構化命中／漏報全對（弱提示僅記錄、不計成敗）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
