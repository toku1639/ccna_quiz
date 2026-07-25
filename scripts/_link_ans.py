# -*- coding: utf-8 -*-
import json
import re
from pathlib import Path

DATA = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
FIG = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures")
pat = re.compile(r"(正解|答えは|解答は)")
changed = 0
for n in range(1, 17):
    p = DATA / f"chapter{n:02d}.json"
    doc = json.loads(p.read_text(encoding="utf-8"))
    dirty = False
    for q in doc["questions"]:
        ans = FIG / f"ch{n:02d}_q{q['id']:02d}_ans.png"
        rel = f"images/figures/{ans.name}"
        if ans.exists() and q.get("explanationImage") != rel:
            q["explanationImage"] = rel
            dirty = True
            changed += 1
        note = q.get("imageNote")
        if note and pat.search(str(note)):
            q["imageNote"] = pat.sub("", str(note)).strip(" ・") or None
            dirty = True
    if dirty:
        p.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("linked/changed", changed)
