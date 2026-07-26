# -*- coding: utf-8 -*-
import json
from pathlib import Path

d = json.loads(Path("data/chapter02.json").read_text(encoding="utf-8"))
for q in d["questions"]:
    exp = q.get("explanation", "")
    bad = (
        ("設問の条件に合う" in exp)
        or ("設問の条件・用語" in exp)
        or ("炉は" in exp)
        or ("プリッジ" in exp)
    )
    flag = "BAD" if bad else ("OK" if len(exp) > 120 else "THIN")
    img = "img" if q.get("image") else "-"
    eimg = "eimg" if q.get("explanationImage") else "-"
    ans = ",".join(q["answer"])
    preview = exp.replace("\n", " ")[:70]
    print(f"Q{q['id']:02d} {flag:4} {ans:10} {img:3} {eimg:4} {preview}")
