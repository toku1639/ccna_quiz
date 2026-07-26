import json
from pathlib import Path
from PIL import Image

IMG = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures")
DATA = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
HALF = 1266
S = HALF / 900


def pv(side, l, t, r, b):
    xoff = 0 if side == "L" else HALF
    return [int(xoff + l * S), int(t * S), int(xoff + r * S), int(b * S)]


FIXES = {
    # topology only, no A-F choices
    "9-14": ("172", pv("R", 70, 120, 740, 330)),
    # expand right to include full RT2, exclude choice text
    "9-16": ("173", pv("L", 180, 150, 780, 275)),
    # topology gray box only
    "9-32": ("177", pv("R", 70, 105, 720, 285)),
}

meta = json.loads((DATA / "figure_crops.json").read_text(encoding="utf-8"))
for key, (page, box) in FIXES.items():
    ch, q = key.split("-")
    fname = f"ch{int(ch):02d}_q{int(q):02d}.png"
    im = Image.open(IMG / f"{page}.png")
    w, h = im.size
    l, t, r, b = max(0, box[0]), max(0, box[1]), min(w, box[2]), min(h, box[3])
    crop = im.crop((l, t, r, b))
    crop.save(OUT / fname, optimize=True)
    meta[key] = {"page": page, "box": [l, t, r, b], "file": f"images/figures/{fname}"}
    print(key, [l, t, r, b], crop.size)

(DATA / "figure_crops.json").write_text(
    json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)

# verify chapter image pointers for ch5-9
for ch in range(5, 10):
    data = json.loads((DATA / f"chapter{ch:02d}.json").read_text(encoding="utf-8"))
    for item in data.get("questions", []):
        img = item.get("image", "")
        if isinstance(img, str) and img.startswith("images/figures/"):
            print(f"{ch}-{item['id']}: {img}")
