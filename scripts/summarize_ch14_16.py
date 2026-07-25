# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "data"
for ch in (14, 15, 16):
    d = json.loads((ROOT / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
    keys = []
    for q in d["questions"]:
        a = ",".join(q["answer"]) if isinstance(q["answer"], list) else str(q["answer"])
        keys.append(f"{q['id']}={a}")
    print(f"=== {d['title']} ({len(d['questions'])}問) ===")
    print(", ".join(keys))
    print()
