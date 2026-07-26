# -*- coding: utf-8 -*-
import json
from pathlib import Path

d = json.loads(Path("data/chapter04.json").read_text(encoding="utf-8"))
lines = []
for q in d["questions"]:
    lines.append(f"===== Q{q['id']} select={q.get('selectCount')} type={q.get('type')} =====")
    lines.append(f"Q: {q.get('question')}")
    lines.append("CHOICES:")
    for k, v in (q.get("choices") or {}).items():
        lines.append(f"  {k}: {v}")
    lines.append(f"ANS: {q.get('answer')}")
    lines.append(f"MAP: {q.get('mappingLabels')}")
    lines.append(f"IMG: {q.get('image')} EIMG: {q.get('explanationImage')}")
    lines.append("EXP:")
    lines.append(q.get("explanation") or "")
    lines.append("")
Path("_tmp_ch4_clean.txt").write_text("\n".join(lines), encoding="utf-8")
print("ok", len(d["questions"]))
