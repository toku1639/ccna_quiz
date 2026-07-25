# -*- coding: utf-8 -*-
"""Fix wrong answer keys in chapter11/12 and build_ch9_12 META."""
import json
from pathlib import Path

DATA = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
BUILD = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\build_ch9_12.py")

# Verified against ccna_images answer pages 243–245, 252–254 and OCR
FIXES = {
    11: {
        8: ["B", "D"],  # 223.png / OCR: B、D（省略表記）
    },
    12: {
        11: ["A", "B", "C"],  # 243.png
        12: ["B"],            # 243.png ダイナミックNAT
        13: ["A"],            # 244.png NAPT/PAT
        14: ["C"],            # 244.png overload
        15: ["B"],            # 244.png show ip nat translations
        16: ["C", "E", "F", "H", "I"],  # 244.png
        18: ["E"],            # 245.png overload
        36: ["A", "B", "E", "F"],  # 252.png
        38: ["E"],            # 253.png トンネル設定
    },
}


def patch_chapter(ch: int, ans_map: dict) -> list[str]:
    path = DATA / f"chapter{ch:02d}.json"
    doc = json.loads(path.read_text(encoding="utf-8"))
    by = {q["id"]: q for q in doc["questions"]}
    logs = []
    for qid, ans in ans_map.items():
        q = by[qid]
        old = list(q.get("answer") or [])
        q["answer"] = ans
        if q.get("type") not in ("mapping", "ordered"):
            q["selectCount"] = len(ans)
        logs.append(f"Ch{ch} Q{qid}: {''.join(old)} → {''.join(ans)} (selectCount={q['selectCount']})")
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return logs


def patch_build_meta() -> list[str]:
    text = BUILD.read_text(encoding="utf-8")
    logs = []
    # Chapter 11 Q8
    old11 = '            8: ["B"],'
    new11 = '            8: ["B", "D"],'
    # Only replace within chapter 11 block — find by unique neighbor
    marker11 = '            7: ["C", "D", "E"],\n            8: ["B"],\n            9: ["B", "E"],'
    repl11 = '            7: ["C", "D", "E"],\n            8: ["B", "D"],\n            9: ["B", "E"],'
    if marker11 in text:
        text = text.replace(marker11, repl11, 1)
        logs.append("META Ch11 Q8: B → B,D")
    else:
        logs.append("WARN: Ch11 Q8 META marker not found")

    replacements = [
        (
            '            11: ["D"],\n            12: ["C"],\n            13: ["C"],\n            14: ["B"],\n            15: ["A"],\n            16: ["C", "E"],',
            '            11: ["A", "B", "C"],\n            12: ["B"],\n            13: ["A"],\n            14: ["C"],\n            15: ["B"],\n            16: ["C", "E", "F", "H", "I"],',
            "META Ch12 Q11–16",
        ),
        (
            '            17: ["E"],\n            18: ["D"],\n            19: ["A"],',
            '            17: ["E"],\n            18: ["E"],\n            19: ["A"],',
            "META Ch12 Q18",
        ),
        (
            '            36: ["B", "E", "F"],\n            37: ["A"],\n            38: ["A", "B"],\n            39: ["B", "E", "F"],',
            '            36: ["A", "B", "E", "F"],\n            37: ["A"],\n            38: ["E"],\n            39: ["B", "E", "F"],',
            "META Ch12 Q36/38",
        ),
    ]
    for old, new, label in replacements:
        if old in text:
            text = text.replace(old, new, 1)
            logs.append(f"{label}: updated")
        else:
            logs.append(f"WARN: {label} marker not found")

    BUILD.write_text(text, encoding="utf-8")
    return logs


def verify():
    import re

    issues = []
    for ch, ans_map in FIXES.items():
        doc = json.loads((DATA / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
        by = {q["id"]: q for q in doc["questions"]}
        for qid, ans in ans_map.items():
            q = by[qid]
            if q["answer"] != ans:
                issues.append(f"Ch{ch}Q{qid} still {q['answer']}")
            m = re.search(r"（(\d+)つ選択）", q.get("question") or "")
            if m and int(m.group(1)) != len(q["answer"]):
                issues.append(f"Ch{ch}Q{qid} text count mismatch")
            if q.get("type") not in ("mapping", "ordered") and q.get("selectCount") != len(q["answer"]):
                issues.append(f"Ch{ch}Q{qid} selectCount mismatch")
    return issues


if __name__ == "__main__":
    for ch, ans_map in FIXES.items():
        for line in patch_chapter(ch, ans_map):
            print(line)
    for line in patch_build_meta():
        print(line)
    issues = verify()
    print("verify:", "OK" if not issues else issues)
