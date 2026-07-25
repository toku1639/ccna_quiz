# -*- coding: utf-8 -*-
import json
from pathlib import Path

root = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
crops = json.loads((root / "data" / "figure_crops.json").read_text(encoding="utf-8"))
keys_14 = [k for k in crops if k.startswith(("1-", "2-", "3-", "4-"))]
print("crops ch1-4", len(keys_14))
miss_file = []
bad_path = []
for k in sorted(keys_14, key=lambda x: (int(x.split("-")[0]), int(x.split("-")[1]))):
    v = crops[k]
    f = root / v["file"]
    if not f.exists():
        miss_file.append(k)
    ch, qid = map(int, k.split("-"))
    doc = json.loads((root / "data" / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
    q = next(x for x in doc["questions"] if x["id"] == qid)
    if q.get("image") != v["file"]:
        bad_path.append((k, q.get("image"), v["file"]))
print("missing files", miss_file or "none")
print("json mismatches", bad_path or "none")
figs = list((root / "images" / "figures").glob("ch*.png"))
print("figure png count", len(figs))
still = []
for n in range(1, 17):
    doc = json.loads((root / "data" / f"chapter{n:02d}.json").read_text(encoding="utf-8"))
    for q in doc["questions"]:
        img = q.get("image") or ""
        if img.startswith("book_images/"):
            still.append(f"{n}-{q['id']}")
print("still full-page refs", len(still))
print(",".join(still))
