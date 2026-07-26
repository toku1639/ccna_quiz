import json
from pathlib import Path
from PIL import Image

IMG = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures")
DATA = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
HALF_W = 1266
SCALE = HALF_W / 900


def pv(side, l, t, r, b):
    xoff = 0 if side == "L" else HALF_W
    return [
        int(xoff + l * SCALE),
        int(t * SCALE),
        int(xoff + r * SCALE),
        int(b * SCALE),
    ]


FIXES = {
    "9-4": ("170", pv("R", 75, 150, 730, 285)),
    "9-32": ("177", pv("R", 60, 100, 740, 310)),
    "9-15": ("172", pv("R", 65, 478, 780, 625)),
}

meta = json.loads((DATA / "figure_crops.json").read_text(encoding="utf-8"))
for key, (page, box) in FIXES.items():
    ch, q = key.split("-")
    fname = f"ch{int(ch):02d}_q{int(q):02d}.png"
    im = Image.open(IMG / f"{page}.png")
    w, h = im.size
    l, t, r, b = [max(0, box[0]), max(0, box[1]), min(w, box[2]), min(h, box[3])]
    crop = im.crop((l, t, r, b))
    crop.save(OUT / fname, optimize=True)
    meta[key] = {"page": page, "box": [l, t, r, b], "file": f"images/figures/{fname}"}
    print(key, [l, t, r, b], crop.size)

fmap = json.loads((DATA / "figure_map.json").read_text(encoding="utf-8"))
for key, m in meta.items():
    ch = int(key.split("-")[0])
    if 5 <= ch <= 9 and key in fmap:
        fmap[key]["page"] = m["page"]
        fmap[key]["image"] = f"book_images/{m['page']}.png"

(DATA / "figure_crops.json").write_text(
    json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
(DATA / "figure_map.json").write_text(
    json.dumps(fmap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)

figs = sorted(OUT.glob("ch0[5-9]_q*.png"))
print("figures:", len(figs))
for f in figs:
    im = Image.open(f)
    print(f.name, im.size)
