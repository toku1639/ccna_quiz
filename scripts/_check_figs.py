# -*- coding: utf-8 -*-
import json
from pathlib import Path

b = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
q = next(
    x
    for x in json.loads((b / "chapter01.json").read_text(encoding="utf-8"))["questions"]
    if x["id"] == 14
)
print("Q14 image=", q.get("image"), "note=", q.get("imageNote"))
fm = json.loads((b / "figure_map.json").read_text(encoding="utf-8"))
miss = [(k, v) for k, v in fm.items() if not v.get("page")]
ok = [(k, v) for k, v in fm.items() if v.get("page")]
print("attached", len(ok), "missing", len(miss))
for k, v in miss:
    print(f"MISS {k}: needle={v.get('needle')!r} q={v.get('question')}")
print("junction", (Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz") / "book_images").exists())
