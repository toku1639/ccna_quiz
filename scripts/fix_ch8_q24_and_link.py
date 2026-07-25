# -*- coding: utf-8 -*-
"""Fix Ch8 Q24 text/choices; link remaining crops; wire explanationImage."""
import json
import re
from pathlib import Path

root = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
data = root / "data"
fig = root / "images" / "figures"

# --- Fix chapter 8 Q24 to match book page 152 ---
ch8 = json.loads((data / "chapter08.json").read_text(encoding="utf-8"))
for q in ch8["questions"]:
    if q["id"] != 24:
        continue
    q["question"] = "次の出力を参照して、説明が正しいものを選択してください。（3つ選択）"
    q["choices"] = {
        "A": "RT1では3つの物理インターフェイスがアクティブである",
        "B": "RT1では少なくとも1つのルーティングプロトコルが動作している",
        "C": "ip route 192.168.1.0 255.255.255.0 172.16.1.2コマンドを設定している",
        "D": "ネットワーク172.17.2.0/24のメトリック値は110である",
        "E": "宛先IPアドレスが172.16.2.10のパケットを受信した場合、そのパケットを172.16.1.2へ転送する",
        "F": "宛先IPアドレスが172.16.4.3のパケットを受信した場合、そのパケットを破棄する",
    }
    q["answer"] = ["B", "C", "F"]
    q["selectCount"] = 3
    q["image"] = "images/figures/ch08_q24.png"
    q["imageNote"] = None
    # keep explanation if long; else leave for enricher
(data / "chapter08.json").write_text(json.dumps(ch8, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("fixed ch8 q24")

# --- Link all ch*_q*.png and *_ans.png ---
crops_path = data / "figure_crops.json"
crops = json.loads(crops_path.read_text(encoding="utf-8")) if crops_path.exists() else {}
pat = re.compile(r"^ch(\d{2})_q(\d{2})(?:_ans)?\.png$", re.I)
linked = []
ans_linked = []
for f in sorted(fig.glob("ch*_q*.png")):
    m = pat.match(f.name)
    if not m:
        continue
    ch, qid = int(m.group(1)), int(m.group(2))
    key = f"{ch}-{qid}"
    rel = f"images/figures/{f.name}"
    chapter = data / f"chapter{ch:02d}.json"
    if not chapter.exists():
        continue
    doc = json.loads(chapter.read_text(encoding="utf-8"))
    q = next((x for x in doc["questions"] if x["id"] == qid), None)
    if not q:
        continue
    if f.name.endswith("_ans.png"):
        if q.get("explanationImage") != rel:
            q["explanationImage"] = rel
            chapter.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            ans_linked.append(key)
        crops.setdefault(key, {})["explanationImage"] = rel
    else:
        if q.get("image") != rel:
            q["image"] = rel
            q["imageNote"] = None
            chapter.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            linked.append(key)
        crops.setdefault(key, {})["file"] = rel
crops_path.write_text(json.dumps(crops, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("linked images", linked)
print("linked expl images", ans_linked)

# remaining full page?
still = []
for n in range(1, 17):
    doc = json.loads((data / f"chapter{n:02d}.json").read_text(encoding="utf-8"))
    for q in doc["questions"]:
        img = q.get("image") or ""
        if img.startswith("book_images/"):
            still.append(f"{n}-{q['id']}")
print("still full-page", len(still), still)
