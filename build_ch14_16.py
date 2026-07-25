# -*- coding: utf-8 -*-
"""Build chapter14-16.json from OCR + verified answer keys."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import build_ch9_12 as base  # noqa: E402

OCR = base.OCR
OUT = base.OUT
despace = base.despace
parse_ocr_questions = base.parse_ocr_questions
load_explanations = base.load_explanations

META = {
    14: {
        "title": "ネットワークデバイスの管理",
        "topics": [
            "CDP/LLDP",
            "Telnet/Syslog/デバッグ",
            "NTP/バックアップ",
            "SNMP/NetFlow/IP SLA",
        ],
        "q_pages": range(272, 280),
        "a_pages": range(278, 294),
        "count": 46,
    },
    15: {
        "title": "仮想化とインテリジェントネットワーク",
        "topics": [
            "サーバ仮想化とクラウド",
            "SDN",
            "DNA CenterとQoS",
            "ネットワーク自動化とREST",
        ],
        "q_pages": range(294, 299),
        "a_pages": range(299, 312),
        "count": 31,
    },
    16: {
        "title": "ネットワークデバイスのセキュリティ機能",
        "topics": [
            "パスワードとリモートアクセス",
            "SSHとVTY",
            "ポートセキュリティ",
            "AAA/DAI/DHCPスヌーピング",
        ],
        "q_pages": range(312, 320),
        "a_pages": range(320, 339),
        "count": 37,
    },
}

# Verified from 解答 OCR (ccna_quiz/ocr 278-338, 299-311)
ANSWERS = {
    14: {
        1: ["A", "G", "H"],
        2: ["A"],
        3: ["SW1", "SW2", "RT3"],
        4: ["D"],
        5: ["B", "E", "F", "G"],
        6: ["A", "D"],
        7: ["C", "D", "E"],
        8: ["C"],
        9: ["A", "E"],
        10: ["A"],
        11: ["D"],
        12: ["A"],
        13: ["B"],
        14: ["D"],
        15: ["C"],
        16: ["D"],
        17: ["D", "C", "E", "A", "F", "B"],
        18: ["B", "E", "F"],
        19: ["C"],
        20: ["A"],
        21: ["C"],
        22: ["A"],
        23: ["B", "C", "D", "L", "A", "E", "I", "F", "H", "J", "G", "K"],
        24: ["A"],
        25: ["B"],
        26: ["C"],
        27: ["B"],
        28: ["C"],
        29: ["A", "C"],
        30: ["A", "C"],
        31: ["A", "B", "E"],
        32: ["D"],
        33: ["A", "B"],
        34: ["E"],
        35: ["A"],
        36: ["A", "B"],
        37: ["A", "C", "F"],
        38: ["D"],
        39: ["A", "D", "E"],
        40: ["A", "C", "E", "G"],
        41: ["C"],
        42: ["B"],
        43: ["A"],
        44: ["A", "B"],
        45: ["C"],
        46: ["D"],
    },
    15: {
        1: ["B"],
        2: ["C"],
        3: ["D"],
        4: ["C"],
        5: ["D"],
        6: ["D"],
        7: ["C"],
        8: ["A"],
        9: ["A", "C", "E"],
        10: ["B", "C"],
        11: ["A"],
        12: ["B", "D"],
        13: ["A", "E"],
        14: ["C"],
        15: ["A"],
        16: ["D"],
        17: ["E"],
        18: ["A"],
        19: ["A"],
        20: ["A", "D", "F"],
        21: ["A"],
        22: ["B", "E"],
        23: ["B"],
        24: ["A", "D"],
        25: ["A"],
        26: ["A", "C"],
        27: ["A", "B"],
        28: ["C"],
        29: ["C"],
        30: ["B", "E"],
        31: ["A", "D"],
    },
    16: {
        1: ["D"],
        2: ["A"],
        3: ["B", "C"],
        4: ["B"],
        5: ["E"],
        6: ["D"],
        7: ["C"],
        8: ["A", "E"],
        9: ["C"],
        10: ["A", "C", "E"],
        11: ["B", "C"],
        12: ["D"],
        13: ["C"],
        14: ["D"],
        15: ["D", "E"],
        16: ["B"],
        17: ["D"],
        18: ["C", "E"],
        19: ["B"],
        20: ["B"],
        21: ["E"],
        22: ["B"],
        23: ["A", "D", "F"],
        24: ["B"],
        25: ["A", "E"],
        26: ["C"],
        27: ["B", "C"],
        28: ["C", "E"],
        29: ["B", "C"],
        30: ["E"],
        31: ["E"],
        32: ["C", "E"],
        33: ["D"],
        34: ["B", "D"],
        35: ["A", "B", "E"],
        36: ["C"],
        37: ["A"],
    },
}

TYPES = {
    (14, 3): "multiselect_text",
    (14, 5): "mapping",
    (14, 17): "ordered",
    (14, 23): "mapping",
    (15, 28): "json_format",
    (15, 29): "json_format",
}


def load_q_text(ch):
    parts = []
    for p in META[ch]["q_pages"]:
        fp = OCR / f"{p:03d}.txt"
        if fp.exists():
            t = fp.read_text(encoding="utf-8")
            t = re.sub(r"ロ\s*(\d{1,2})\s*[。．]", r"\n\1.", t)
            t = re.sub(r"^\s*(\d{1,2})\s*[。．]", r"\n\1.", t, flags=re.M)
            parts.append(t)
    return "\n".join(parts)


def load_explanations_ch(ch):
    lines = []
    for p in META[ch]["a_pages"]:
        fp = OCR / f"{p:03d}.txt"
        if fp.exists():
            lines.extend(fp.read_text(encoding="utf-8").splitlines())
    expl = {}
    qn = None
    buf = []
    for raw in lines:
        line = despace(raw.strip())
        m = re.match(r"^(\d{1,2})\s*[\.\．]\s*$", line)
        if not m:
            m = re.match(r"^(\d{1,2})\s*[\.\．]\s*(.+)$", line)
        if m:
            if qn and buf:
                body = " ".join(buf)
                body = re.sub(r"P\d+.*", "", body)
                body = re.sub(r"試験対策.*", "", body)
                if len(body) > 35:
                    expl[qn] = body[:650]
            qn = int(m.group(1))
            buf = []
            if m.lastindex and m.lastindex >= 2:
                rest = m.group(2)
                if re.match(r"^[A-J①SW]", rest):
                    pass
            continue
        if qn and line and not line.startswith("第") and "解答" not in line[:8]:
            if not re.match(r"^\d{3}$", line):
                buf.append(line)
    if qn and buf:
        body = " ".join(buf)
        if len(body) > 35:
            expl[qn] = body[:650]
    return expl


def answer_meta(raw, qid, ch):
    if (ch, qid) in TYPES:
        t = TYPES[(ch, qid)]
        if t == "ordered":
            return raw, len(raw), "ordered"
        if t == "mapping" and qid == 23:
            return raw, len(raw), "mapping"
        if t == "mapping":
            return raw, len(raw), "mapping"
    sc = len(raw) if isinstance(raw, list) else 1
    return raw, sc, TYPES.get((ch, qid))


def fallback_explanation(ch, qid, ans):
    if ch == 14 and qid == 3:
        return "RT2からCDPで直接検出できるのはSW1、SW2、RT3。HUBやCDP非対応機器越しの遠隔デバイスは検出されない。"
    if ch == 14 and qid == 5:
        return "show cdp neighbors出力: ①Router1のプラットフォームはCisco1760(B)、②Switch2接続ポートFa0/12(E)、③実行ルータRouter2(F)、④Router1接続ポートS1/1(G)。"
    if ch == 14 and qid == 23:
        return "ROM/POST/ブートストラップ(①BCDL)、RAM/running-config等(②AEI)、NVRAM/startup-config等(③FHJ)、FLASH/IOS(④GK)。"
    return f"正解: {', '.join(str(x) for x in ans)}。"


def build():
    ovr_path = ROOT / "data" / "ch14_16_manual.json"
    file_ovr = {}
    if ovr_path.exists():
        raw = json.loads(ovr_path.read_text(encoding="utf-8"))
        for ck, qs in raw.items():
            file_ovr[int(ck)] = {int(qid): v for qid, v in qs.items()}

    for ch, meta in META.items():
        ocr_q = parse_ocr_questions(load_q_text(ch), meta["count"])
        expl = load_explanations_ch(ch)
        questions = []
        for qid in range(1, meta["count"] + 1):
            base_q = dict(ocr_q.get(qid, {}))
            if ch in file_ovr and qid in file_ovr[ch]:
                base_q.update(file_ovr[ch][qid])
            ans_raw = ANSWERS[ch][qid]
            ans, sc, atype = answer_meta(ans_raw, qid, ch)
            if base_q.get("selectCount"):
                sc = base_q["selectCount"]
            elif not base_q.get("selectCount"):
                sc = len(ans) if isinstance(ans, list) else 1
            explanation = expl.get(qid) or base_q.get("explanation") or ""
            if len(explanation) < 20:
                explanation = fallback_explanation(ch, qid, ans)
            q = {
                "id": qid,
                "question": base_q.get("question") or f"第{ch}章 問題{qid}",
                "choices": base_q.get("choices") or {"A": "（選択肢A）", "B": "（選択肢B）"},
                "answer": ans,
                "selectCount": sc,
                "explanation": explanation,
            }
            if atype or base_q.get("type"):
                q["type"] = atype or base_q.get("type")
            if base_q.get("mappingLabels"):
                q["mappingLabels"] = base_q["mappingLabels"]
            if base_q.get("imageNote"):
                q["imageNote"] = base_q["imageNote"]
            questions.append(q)
        doc = {
            "chapter": ch,
            "title": meta["title"],
            "topics": meta["topics"],
            "questions": questions,
        }
        path = OUT / f"chapter{ch:02d}.json"
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        inc = sum(
            1
            for q in questions
            if not q["question"].startswith("第")
            and q["choices"].get("A") != "（選択肢A）"
        )
        print(f"chapter{ch:02d}.json: {len(questions)} questions, {inc} full OCR/overrides")


if __name__ == "__main__":
    build()
