# -*- coding: utf-8 -*-
"""Point chapter JSON image fields at existing cropped figures."""
import json
import re
from pathlib import Path

root = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
fig_dir = root / "images" / "figures"
crops_path = root / "data" / "figure_crops.json"
crops = json.loads(crops_path.read_text(encoding="utf-8")) if crops_path.exists() else {}

pat = re.compile(r"^ch(\d{2})_q(\d{2})\.png$", re.I)
updated = []
for f in sorted(fig_dir.glob("ch*_q*.png")):
    m = pat.match(f.name)
    if not m:
        continue
    ch, qid = int(m.group(1)), int(m.group(2))
    key = f"{ch}-{qid}"
    rel = f"images/figures/{f.name}"
    chapter = root / "data" / f"chapter{ch:02d}.json"
    doc = json.loads(chapter.read_text(encoding="utf-8"))
    q = next((x for x in doc["questions"] if x["id"] == qid), None)
    if not q:
        print("no question", key)
        continue
    if q.get("image") != rel:
        q["image"] = rel
        q["imageNote"] = None
        chapter.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        updated.append(key)
    entry = crops.get(key, {})
    entry.update({"file": rel})
    if "page" not in entry:
        entry["page"] = None
    crops[key] = entry

crops_path.write_text(json.dumps(crops, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("updated", updated or "none (already linked)")
