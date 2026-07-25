import json
from pathlib import Path

base = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
for ch in [9, 10, 11, 12]:
    d = json.loads((base / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
    miss = [q["id"] for q in d["questions"] if not q.get("choices")]
    print(f"=== Ch{ch} {d['title']} | {len(d['questions'])} questions | choices missing: {miss}")
    for q in d["questions"]:
        ans = q["answer"]
        if isinstance(ans, list):
            a = ",".join(str(x) for x in ans)
        else:
            a = str(ans)
        print(f"  {q['id']}: {a}")
