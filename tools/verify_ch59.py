"""Verify ch5-9 crops, chapter image fields, and figure_map sync."""
import json
from pathlib import Path

ROOT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
DATA = ROOT / "data"
FIGS = ROOT / "images" / "figures"

crops = json.loads((DATA / "figure_crops.json").read_text(encoding="utf-8"))
fmap = json.loads((DATA / "figure_map.json").read_text(encoding="utf-8"))


def parse_key(k: str):
    parts = k.split("-")
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        return 999, 999


keys = sorted(
    [k for k in fmap if parse_key(k)[0] in range(5, 10) and not k.endswith("-ans")],
    key=parse_key,
)

print("=== figure_map ch5-9 ===")
missing = []
for k in keys:
    ch, qid = parse_key(k)
    expected = f"images/figures/ch{ch:02d}_q{qid:02d}.png"
    c = crops.get(k)
    fpath = ROOT / expected
    ok_file = fpath.exists()
    ok_crop = bool(c) and c.get("file") == expected
    # sync figure_map cropped
    fmap[k]["cropped"] = expected
    if c and "page" in c:
        fmap[k]["page"] = str(c["page"]).zfill(3) if str(c["page"]).isdigit() else c["page"]
        fmap[k]["image"] = f"book_images/{fmap[k]['page']}.png"
    print(
        f"{k}: page={fmap[k].get('page')} crop_ok={ok_crop} file_ok={ok_file} box={c.get('box') if c else None}"
    )
    if not ok_file or not c:
        missing.append(k)

print("\n=== chapter JSON image fields ===")
for ch in range(5, 10):
    path = DATA / f"chapter{ch:02d}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    qs = data["questions"] if isinstance(data, dict) and "questions" in data else data
    changed = False
    for q in qs:
        qid = q.get("id")
        key = f"{ch}-{qid}"
        if key not in fmap:
            continue
        expected = f"images/figures/ch{ch:02d}_q{qid:02d}.png"
        if q.get("image") != expected:
            print(f"FIX {key}: {q.get('image')} -> {expected}")
            q["image"] = expected
            changed = True
        else:
            print(f"OK  {key}: {q.get('image')}")
    if changed:
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

(DATA / "figure_map.json").write_text(
    json.dumps(fmap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print("\nmissing:", missing)
print("figure files ch05-09:", sorted(p.name for p in FIGS.glob("ch0[5-9]_q*.png") if "_ans" not in p.name))
