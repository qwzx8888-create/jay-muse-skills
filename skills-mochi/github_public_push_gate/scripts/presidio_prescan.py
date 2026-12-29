#!/usr/bin/env python3
"""publish_gate gate1 機械預掃（Presidio，2026-12-29 接入推公開門）。

定位（不可逾越，見 publish_gate SKILL.md「第一關機械預掃」節）：
- 結構化識別碼（TW_ID／TW_UBN／PHONE_NUMBER／EMAIL_ADDRESS／CREDIT_CARD）
  命中即 P0 候選，exit 1，必須人工處置後才算清。
- PERSON／LOCATION 僅弱提示（中文姓名／地址 recall 有限），不擋 exit，
  未命中不代表沒有；allowlist 只抑制這兩類，不得放行結構化識別碼。
- 預掃通過不改變放行條件，取代不了 grep 與人工／顧問複查；
  組合暴露（路徑＋帳號＋裝置）不在其能力範圍。

引擎：
- presidio（預設）：zh_core_web_sm + en_core_web_sm 雙語各跑、合併去重；
  自訂台灣 recognizer（TW_ID／TW_UBN checksum、台灣電話 pattern）雙語各註冊
  一份；實體白名單只收 PERSON／LOCATION／EMAIL_ADDRESS／PHONE_NUMBER／
  CREDIT_CARD／TW_ID／TW_UBN。Presidio 未安裝或模型缺失時 exit 2 擋下，
  不靜默放行。
- regex（降級備援）：純標準函式庫，同一組 pattern＋checksum 只掃結構化
  類型，PERSON／LOCATION 不掃。證據記錄必須註明 engine=regex 與降級原因；
  結構化命中處置不變，弱提示缺席由 grep＋人工補。

記錄格式：只印類型與位置（start/end），不印命中原文，避免把私人識別碼
抄進公開證據或 PR。--show-weak-text 只在本機人工掃 PERSON／LOCATION
提示時用，輸出不得貼進公開證據。

釘版（2026-12-29 實測，隔離 venv + 隔離 HOME，見同目錄
presidio-requirements.txt）：presidio-analyzer 2.2.366（MIT，Microsoft
Presidio；wheel sha256 ae5f29b9…，與 PyPI digest 相符）、spacy 3.8.21、
zh/en_core_web_sm 3.8.0（wheel sha256 見 requirements 註解）。
安裝是人工步驟，本腳本不自動安裝任何套件或 skill、不連網路。

用法：
  python3 presidio_prescan.py [--engine presidio|regex] [--allowlist 檔]
          [--structured-only] [--json] <檔案或目錄> [...]
exit：0 無結構化命中；1 結構化命中（P0 候選）；2 工具／組態錯誤擋下。
"""

import argparse
import json
import re
import sys
from pathlib import Path

STRUCTURED = {"TW_ID", "TW_UBN", "PHONE_NUMBER", "EMAIL_ADDRESS", "CREDIT_CARD"}
WEAK = {"PERSON", "LOCATION"}
WHITELIST = sorted(STRUCTURED | WEAK)
TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".py", ".csv", ".html"}

# --- 台灣 checksum（合成測試資料以同一演算法生成，標 synthetic） ---

_TW_ID_LETTER = {
    "A": 10, "B": 11, "C": 12, "D": 13, "E": 14, "F": 15, "G": 16, "H": 17,
    "J": 18, "K": 19, "L": 20, "M": 21, "N": 22, "P": 23, "Q": 24, "R": 25,
    "S": 26, "T": 27, "U": 28, "V": 29, "X": 30, "Y": 31, "W": 32, "Z": 33,
    "I": 34, "O": 35,
}


def tw_id_checksum_ok(value: str) -> bool:
    if not re.fullmatch(r"[A-Z][12]\d{8}", value):
        return False
    letter = _TW_ID_LETTER[value[0]]
    total = (letter // 10) + (letter % 10) * 9
    weights = [8, 7, 6, 5, 4, 3, 2, 1, 1]
    total += sum(int(d) * w for d, w in zip(value[1:], weights))
    return total % 10 == 0


def tw_ubn_checksum_ok(value: str) -> bool:
    if not re.fullmatch(r"\d{8}", value):
        return False
    weights = [1, 2, 1, 2, 1, 2, 4, 1]
    total = 0
    for d, w in zip(value, weights):
        product = int(d) * w
        total += product // 10 + product % 10
    # 現行檢核：總和能被 5 整除；第 7 碼為 7 時（7*4=28，位數和 10 可取 1）
    # 總和 +1 能被 5 整除亦可。
    if total % 5 == 0:
        return True
    return value[6] == "7" and (total + 1) % 5 == 0


def luhn_ok(value: str) -> bool:
    digits = [int(c) for c in value if c.isdigit()]
    if not 13 <= len(digits) <= 19:
        return False
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


# --- 結構化 pattern（presidio 與 regex 兩引擎共用同一組） ---

PATTERNS = [
    # (entity, pattern 名, regex, 基礎分數, context)
    ("TW_ID", "tw_id", r"\b[A-Z][12]\d{8}\b", 0.85,
     ["身分證", "證號", "申請人", "id"]),
    ("TW_UBN", "tw_ubn", r"(?<!\d)\d{8}(?!\d)", 0.6,
     ["統一編號", "統編", "發票", "ubn"]),
    ("PHONE_NUMBER", "tw_mobile", r"(?<!\d)09\d{2}[- ]?\d{3}[- ]?\d{3}(?!\d)",
     0.85, ["手機", "電話", "聯絡", "mobile", "phone"]),
    ("PHONE_NUMBER", "tw_mobile_intl",
     r"\+886[- ]?9\d{2}[- ]?\d{3}[- ]?\d{3}(?!\d)", 0.85,
     ["手機", "電話", "聯絡", "mobile", "phone"]),
    ("PHONE_NUMBER", "tw_landline",
     r"(?<!\d)0[2-8][- ]?\d{3,4}[- ]?\d{4}(?!\d)", 0.7,
     ["市話", "電話", "聯絡", "tel", "phone"]),
    ("EMAIL_ADDRESS", "email",
     r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", 0.9,
     ["信箱", "email", "mail"]),
    ("CREDIT_CARD", "credit_card",
     r"(?<!\d)(?:\d{4}[- ]?){3}\d{4}(?!\d)", 0.85,
     ["信用卡", "卡號", "credit", "card"]),
]

VALIDATORS = {
    "TW_ID": tw_id_checksum_ok,
    "TW_UBN": tw_ubn_checksum_ok,
    "CREDIT_CARD": luhn_ok,
}


def regex_scan(text: str):
    """降級引擎：只掃結構化，checksum 驗證後才算命中。"""
    hits = []
    for entity, _name, regex, score, _ctx in PATTERNS:
        for m in re.finditer(regex, text):
            validator = VALIDATORS.get(entity)
            if validator and not validator(m.group()):
                continue
            hits.append({"entity": entity, "start": m.start(), "end": m.end(),
                         "score": score})
    return hits


# --- Presidio 引擎 ---

def _build_engines(structured_only: bool):
    """回傳 [(lang, AnalyzerEngine)]；缺套件／模型 raise RuntimeError。"""
    try:
        from presidio_analyzer import AnalyzerEngine, Pattern, PatternRecognizer
        from presidio_analyzer.nlp_engine import NlpEngineProvider
    except ImportError as exc:
        raise RuntimeError(
            f"presidio-analyzer 未安裝（{exc}）；照 presidio-requirements.txt "
            "釘版裝入隔離 venv，或明示 --engine regex 降級並在證據註明"
        ) from exc

    class _ChecksumRecognizer(PatternRecognizer):
        def validate_result(self, pattern_text):
            validator = VALIDATORS.get(self.supported_entities[0])
            return validator(pattern_text) if validator else None

    engines = []
    for lang, model in (("zh", "zh_core_web_sm"), ("en", "en_core_web_sm")):
        provider = NlpEngineProvider(nlp_configuration={
            "nlp_engine_name": "spacy",
            "models": [{"lang_code": lang, "model_name": model}],
        })
        try:
            nlp_engine = provider.create_engine()
        except Exception as exc:  # 模型缺失等
            raise RuntimeError(
                f"spaCy 模型 {model} 載入失敗（{exc}）；照 "
                "presidio-requirements.txt 釘版安裝，或明示 --engine regex 降級"
            ) from exc
        engine = AnalyzerEngine(nlp_engine=nlp_engine,
                                supported_languages=[lang])
        # 移除預設電話 recognizer：台灣號碼以自訂 pattern 為準，
        # 避免預設 phonenumbers 對台灣市話／統編形狀的噪音。
        for rec in list(engine.registry.recognizers):
            if rec.name == "PhoneRecognizer":
                engine.registry.remove_recognizer(rec.name)
        for entity, name, regex, score, context in PATTERNS:
            engine.registry.add_recognizer(_ChecksumRecognizer(
                supported_entity=entity,
                name=f"{name}_{lang}",
                patterns=[Pattern(name=name, regex=regex, score=score)],
                context=context,
                supported_language=lang,
            ))
        engines.append((lang, engine))
    return engines


def presidio_scan(engines, text: str, structured_only: bool):
    entities = sorted(STRUCTURED) if structured_only else WHITELIST
    hits = []
    for lang, engine in engines:
        for r in engine.analyze(text=text, language=lang, entities=entities):
            if r.entity_type not in WHITELIST:
                continue
            # 自訂 recognizer 已 checksum 驗證；預設 recognizer 的
            # CREDIT_CARD／EMAIL 再過一次同一驗證，擋 Luhn 不符的誤報。
            validator = VALIDATORS.get(r.entity_type)
            if validator and not validator(text[r.start:r.end]):
                continue
            hits.append({"entity": r.entity_type, "start": r.start,
                         "end": r.end, "score": round(r.score, 3)})
    return hits


def weak_hint_plausible(span: str, entity: str) -> bool:
    """弱提示垃圾過濾（2026-12-29 實測）：spaCy zh/en 對 Hanlo／技能文件
    會吐長句、markdown 碎片、拉丁詞等 PERSON／LOCATION 誤報，未過濾
    6.1／千字（超過退出門檻 5），過濾後約 2.9／千字，合成姓名／地址
    提示（王小明／台北市）保留。弱提示本來就只供人工掃，寧可少報垃圾、
    不可淹沒人工；結構化命中不受此過濾影響。"""
    if "\n" in span or re.search(r"[*`#\[\]()/。．，、：；「」『』\s]", span):
        return False
    if len(re.findall(r"[\u4e00-\u9fff]", span)) < 2:
        return False
    if entity == "PERSON" and len(span) > 10:
        return False
    if entity == "LOCATION" and len(span) > 25:
        return False
    return True


def dedupe(hits):
    """合併去重：同類型重疊保留較長者（同長保留高分）；短的被包含者丟棄。"""
    ordered = sorted(hits, key=lambda h: (-(h["end"] - h["start"]),
                                           -h["score"], h["start"]))
    kept = []
    for hit in ordered:
        overlapped = any(
            k["entity"] == hit["entity"]
            and hit["start"] < k["end"] and k["start"] < hit["end"]
            for k in kept
        )
        if not overlapped:
            kept.append(hit)
    # 不同類型同位置（如統編形狀同時命中電話）：結構化優先序保留一領，
    # 避免同一串數字重複計 P0；優先序 TW_ID > TW_UBN > PHONE > CARD > EMAIL。
    priority = {"TW_ID": 0, "TW_UBN": 1, "PHONE_NUMBER": 2,
                "CREDIT_CARD": 3, "EMAIL_ADDRESS": 4,
                "PERSON": 5, "LOCATION": 6}
    kept.sort(key=lambda h: (priority.get(h["entity"], 9),
                             -(h["end"] - h["start"])))
    final = []
    for hit in kept:
        contained = any(
            hit["start"] >= k["start"] and hit["end"] <= k["end"]
            and hit is not k
            for k in final
        )
        if not contained:
            final.append(hit)
    return sorted(final, key=lambda h: (h["start"], h["entity"]))


def collect_files(paths):
    files = []
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            files.extend(sorted(
                f for f in p.rglob("*")
                if f.is_file() and f.suffix.lower() in TEXT_SUFFIXES
                and ".git" not in f.parts
            ))
        elif p.is_file():
            files.append(p)
        else:
            raise RuntimeError(f"路徑不存在：{raw}")
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(description="publish_gate gate1 機械預掃")
    parser.add_argument("--engine", choices=["presidio", "regex"],
                        default="presidio")
    parser.add_argument("--allowlist", help="PERSON／LOCATION 精確字串清單檔")
    parser.add_argument("--structured-only", action="store_true",
                        help="只跑結構化（弱提示 FP 超門檻時的降級，見退出條件）")
    parser.add_argument("--show-weak-text", action="store_true",
                        help="本機人工掃弱提示用；輸出不得貼進公開證據")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args(argv)

    allowlist = set()
    if args.allowlist:
        allowlist = {
            line.strip()
            for line in Path(args.allowlist).read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")
        }

    try:
        files = collect_files(args.paths)
        engines = None
        if args.engine == "presidio":
            engines = _build_engines(args.structured_only)
    except RuntimeError as exc:
        print(f"FAIL exit2：{exc}", file=sys.stderr)
        return 2

    report = []
    structured_total = 0
    weak_total = 0
    for path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        if args.engine == "presidio":
            hits = presidio_scan(engines, text, args.structured_only)
        else:
            hits = regex_scan(text)
        hits = dedupe(hits)
        hits = [
            h for h in hits
            if h["entity"] not in WEAK
            or weak_hint_plausible(text[h["start"]:h["end"]], h["entity"])
        ]
        # allowlist 只抑制 PERSON／LOCATION 精確字串
        hits = [
            h for h in hits
            if not (h["entity"] in WEAK and text[h["start"]:h["end"]] in allowlist)
        ]
        structured = [h for h in hits if h["entity"] in STRUCTURED]
        weak = [h for h in hits if h["entity"] in WEAK]
        structured_total += len(structured)
        weak_total += len(weak)
        entry = {"file": str(path), "engine": args.engine,
                 "structured_hits": structured, "weak_hints": weak}
        if args.show_weak_text:
            entry["weak_texts"] = [text[h["start"]:h["end"]] for h in weak]
        report.append(entry)

    if args.json:
        print(json.dumps({"engine": args.engine, "files": report,
                          "structured_total": structured_total,
                          "weak_total": weak_total}, ensure_ascii=False))
    else:
        for entry in report:
            for h in entry["structured_hits"]:
                print(f"P0候選 {entry['file']}:{h['start']}-{h['end']} "
                      f"{h['entity']} score={h['score']}")
            weak_note = ""
            if args.show_weak_text and entry.get("weak_texts"):
                weak_note = f"（本機弱提示原文：{entry['weak_texts']}）"
            print(f"{entry['file']}：結構化命中 {len(entry['structured_hits'])}、"
                  f"PERSON／LOCATION 弱提示 {len(entry['weak_hints'])}{weak_note}")
        print(f"engine={args.engine} 結構化命中合計 {structured_total}、"
              f"弱提示合計 {weak_total}")
        if structured_total:
            print("結論：擋下來，結構化命中逐領人工處置後重跑；"
                  "記錄只寫類型與位置，不抄命中原文進公開證據。")
        else:
            print("結論：結構化零命中；仍須 grep＋人工／顧問複查，"
                  "弱提示人工掃過、未命中不代表沒有。")
    return 1 if structured_total else 0


if __name__ == "__main__":
    sys.exit(main())
