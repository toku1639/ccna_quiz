# -*- coding: utf-8 -*-
import json
from pathlib import Path

root = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
checks = {
    "12-2": True,
    "12-15": True,
    "12-19": True,
    "12-20": True,
    "12-27": False,
    "12-38": True,
    "14-3": True,
    "14-4": False,
    "14-5": False,
    "14-7": False,
    "14-41": True,
}
# True = expect explanationImage
bad = []
for key, need_expl in checks.items():
    ch, qid = map(int, key.split("-"))
    doc = json.loads((root / "data" / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
    q = next(x for x in doc["questions"] if x["id"] == qid)
    img = q.get("image") or ""
    expl = q.get("explanationImage")
    if not img or not (root / img).exists() or img.startswith("book_images/"):
        bad.append((key, "image", img))
    if need_expl:
        if not expl or not (root / expl).exists():
            bad.append((key, "explanationImage", expl))
    print(f"{key}: image={img} expl={expl}")

print("bad", bad or "none")
# fullpage leftover
still = []
for n in (12, 14):
    d = json.loads((root / "data" / f"chapter{n:02d}.json").read_text(encoding="utf-8"))
    for q in d["questions"]:
        if (q.get("image") or "").startswith("book_images/"):
            still.append(f"{n}-{q['id']}")
print("fullpage", still or "none")
