# -*- coding: utf-8 -*-
import json
from pathlib import Path
from statistics import median

root = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
data = root / "data"
empty_total = 0
short = []
missing_expl_img = []
for n in range(1, 17):
    d = json.loads((data / f"chapter{n:02d}.json").read_text(encoding="utf-8"))
    lens = []
    for q in d["questions"]:
        expl = (q.get("explanation") or "").strip()
        lens.append(len(expl))
        if not expl:
            empty_total += 1
        if len(expl) < 60:
            short.append(f"{n}-{q['id']}:{len(expl)}")
        ei = q.get("explanationImage")
        if ei and not (root / ei).exists():
            missing_expl_img.append((f"{n}-{q['id']}", ei))
    print(f"Ch{n}: empty={sum(1 for x in lens if x==0)} med={int(median(lens))} min={min(lens)} max={max(lens)} n={len(lens)}")
print("empty_total", empty_total)
print("missing_expl_img", missing_expl_img or "none")
print("very_short(<60)", len(short), short[:25])
# spot-check ch12 q11 answer still ABC after enrich
d12 = json.loads((data / "chapter12.json").read_text(encoding="utf-8"))
for i in (3, 4, 11, 16, 31):
    q = next(x for x in d12["questions"] if x["id"] == i)
    print("ch12", i, "".join(q["answer"]), "expl_len", len(q.get("explanation") or ""))
