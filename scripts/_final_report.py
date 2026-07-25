# -*- coding: utf-8 -*-
"""Final report: empty counts, median length, explanationImage coverage."""
import json
import statistics
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
DATA = ROOT / "data"
FIG = ROOT / "images" / "figures"

print("=== Per-chapter explanation stats ===")
print(f"{'Ch':>4} {'n':>4} {'empty':>6} {'median':>7} {'min':>5} {'max':>5} {'>200':>5} {'explImg':>7}")
totals = {"n": 0, "empty": 0, "updated_like": 0, "explImg": 0}
for n in range(1, 17):
    doc = json.loads((DATA / f"chapter{n:02d}.json").read_text(encoding="utf-8"))
    lens = [len((q.get("explanation") or "").strip()) for q in doc["questions"]]
    empty = sum(1 for L in lens if L == 0)
    med = statistics.median(lens) if lens else 0
    gt200 = sum(1 for L in lens if L > 200)
    imgs = sum(1 for q in doc["questions"] if q.get("explanationImage"))
    print(
        f"{n:4d} {len(lens):4d} {empty:6d} {med:7.0f} {min(lens):5d} {max(lens):5d} {gt200:5d} {imgs:7d}"
    )
    totals["n"] += len(lens)
    totals["empty"] += empty
    totals["explImg"] += imgs

ans_pngs = sorted(FIG.glob("ch*_q*_ans.png"))
print(f"\nAnswer figure files: {len(ans_pngs)}")
for p in ans_pngs:
    print(" ", p.name)

# Sample priority explanations
for ch, qid in [(1, 1), (1, 6), (12, 2), (12, 15), (15, 1), (15, 10)]:
    doc = json.loads((DATA / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
    q = next(x for x in doc["questions"] if x["id"] == qid)
    e = (q.get("explanation") or "")[:120].replace("\n", " / ")
    print(f"\nch{ch} q{qid} len={len(q.get('explanation') or '')} img={q.get('explanationImage')}")
    print(" ", e)
