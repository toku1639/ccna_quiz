# -*- coding: utf-8 -*-
"""Render chapter15.json from curated items + OCR answer keys/explanations."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build_ch14_16 as b16  # noqa: E402
from scripts.ch15_items import CH15  # noqa: E402

OUT = ROOT / "data" / "chapter15.json"
META = b16.META[15]
ANS = b16.ANSWERS[15]
EXPL = b16.load_explanations_ch(15)


def main():
    questions = []
    for it in CH15:
        qid = it["id"]
        ans = ANS[qid]
        sc = it.get("selectCount", len(ans))
        explanation = EXPL.get(qid, "")
        if len(explanation) < 25:
            explanation = (
                f"解答OCR（p.299–311）より: 正解は {', '.join(ans)}。"
                "各選択肢の根拠は問題集第15章解答を参照。"
            )
        q = {
            "id": qid,
            "question": it["question"],
            "choices": it["choices"],
            "answer": ans,
            "selectCount": sc,
            "explanation": explanation,
        }
        if it.get("type"):
            q["type"] = it["type"]
        questions.append(q)
    doc = {
        "chapter": 15,
        "title": META["title"],
        "topics": META["topics"],
        "questions": questions,
    }
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Wrote", OUT, len(questions), "questions")


if __name__ == "__main__":
    main()
