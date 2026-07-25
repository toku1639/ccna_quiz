import json
from pathlib import Path

d = Path(__file__).resolve().parents[1] / "data"
for ch in (9, 10, 11, 12):
    data = json.loads((d / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
    qs = data["questions"]
    mismatch = []
    for q in qs:
        if q.get("type") not in ("mapping", "ordered"):
            if len(q.get("answer", [])) != q.get("selectCount"):
                mismatch.append(q["id"])
    sample = {q["id"]: q["answer"] for q in (qs[:2] + qs[-2:])}
    print(
        f"Chapter {ch} ({data['title']}): total={len(qs)}, "
        f"selectCount_mismatch={mismatch or 'none'}, sample={sample}"
    )
