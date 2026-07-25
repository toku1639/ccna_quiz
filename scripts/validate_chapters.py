import json
import pathlib

d = pathlib.Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
for p in sorted(d.glob("chapter*.json")):
    if p.name in ("chapters.json", "chapter_map.json", "chapter_hits.json"):
        continue
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        qs = data.get("questions", [])
        print(f"{p.name}: ch={data.get('chapter')} title={data.get('title')} q={len(qs)}")
        if qs:
            bad = 0
            for q in qs:
                if not q.get("answer") or not q.get("question") or not q.get("choices"):
                    bad += 1
            print(
                f"  incomplete={bad} first_ans={qs[0].get('answer')} last_id={qs[-1].get('id')}"
            )
    except Exception as e:
        print(p.name, "ERR", e)
