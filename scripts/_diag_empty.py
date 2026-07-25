# -*- coding: utf-8 -*-
"""Diagnose empty explanations and OCR coverage."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fill_explanations_from_ocr import MAP, read_pages, split_answers, clean_ocr

DATA = Path(__file__).resolve().parents[1] / "data"

for meta in MAP:
    n = meta["n"]
    doc = json.loads((DATA / f"chapter{n:02d}.json").read_text(encoding="utf-8"))
    empty = [q["id"] for q in doc["questions"] if not (q.get("explanation") or "").strip()]
    if not empty and n not in (9, 10, 11, 12):
        continue
    raw = read_pages(int(meta["aStart"]), int(meta["aEnd"]))
    parts = split_answers(raw, len(doc["questions"]))
    print(f"=== Ch{n} empty={empty} ocr={sorted(parts)} missing_ocr={sorted(set(range(1,len(doc['questions'])+1))-set(parts))} a={meta['aStart']}-{meta['aEnd']}")
    if empty[:3]:
        for qid in empty[:3]:
            print("  sample empty q", qid, "ocr_len", len(parts.get(qid, "")))
