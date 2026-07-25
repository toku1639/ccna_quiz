import json
import pathlib

d = pathlib.Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
for name in ["chapter09.json", "chapter10.json", "chapter11.json", "chapter12.json"]:
    p = d / name
    data = json.loads(p.read_text(encoding="utf-8"))
    print("===", name, "===")
    for q in data["questions"]:
        issues = []
        if not q.get("question"):
            issues.append("noQ")
        if not q.get("choices"):
            issues.append("noChoices")
        if not q.get("answer"):
            issues.append("noAns")
        if issues:
            print(f"  Q{q.get('id')}: {issues} ans={q.get('answer')} q={str(q.get('question'))[:40]}")
