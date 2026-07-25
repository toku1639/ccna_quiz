# -*- coding: utf-8 -*-
import json
from pathlib import Path

root = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
keys = ["8-24"] + [f"9-{i}" for i in [4, 11, 12, 14, 15, 16, 23, 24, 25, 29, 32, 34, 35, 38, 41]]
miss = []
for key in keys:
    ch, qid = map(int, key.split("-"))
    doc = json.loads((root / "data" / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
    q = next(x for x in doc["questions"] if x["id"] == qid)
    img = q.get("image") or ""
    p = root / img if img else None
    ok = bool(img) and p.exists() and not img.startswith("book_images/")
    if not ok:
        miss.append((key, img))
    if key in ("9-14", "9-23", "9-35"):
        ans = q.get("explanationImage")
        print(key, "explImg", ans, "exists", (root / ans).exists() if ans else False)

print("bad", miss or "none")
q24 = next(
    x
    for x in json.loads((root / "data" / "chapter08.json").read_text(encoding="utf-8"))["questions"]
    if x["id"] == 24
)
print("q24", q24["question"][:50], "ans", q24["answer"])
print("q24 choice A", list(q24["choices"].values())[0][:40])

still = []
for n in range(1, 17):
    d = json.loads((root / "data" / f"chapter{n:02d}.json").read_text(encoding="utf-8"))
    for q in d["questions"]:
        if (q.get("image") or "").startswith("book_images/"):
            still.append(f"{n}-{q['id']}")
print("fullpage", still or "none")
