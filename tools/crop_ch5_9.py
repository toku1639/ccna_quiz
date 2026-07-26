"""Crop CCNA quiz figures for chapters 5-9."""
import json
import sys
from pathlib import Path
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

IMG = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures")
DATA = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
OUT.mkdir(parents=True, exist_ok=True)

PREVIEW_W = 900
HALF_W = 1266
SCALE = HALF_W / PREVIEW_W


def pv(side, l, t, r, b, pad=4):
    xoff = 0 if side == "L" else HALF_W
    return [
        int(xoff + l * SCALE) - pad,
        int(t * SCALE) - pad,
        int(xoff + r * SCALE) + pad,
        int(b * SCALE) + pad,
    ]


def absbox(l, t, r, b, pad=2):
    return [l - pad, t - pad, r + pad, b + pad]


# Corrected page mappings + crop boxes (full-image coords).
CROPS = {
    "5-9": ("107", pv("R", 80, 70, 780, 400)),
    "6-10": ("130", absbox(604, 188, 1180, 892, 6)),
    "6-12": ("131", absbox(604, 152, 1180, 456, 6)),
    "7-5": ("136", pv("R", 40, 280, 820, 560)),
    "7-13": ("138", absbox(648, 144, 1180, 272, 6)),
    "7-16": ("139", absbox(648, 144, 1180, 492, 6)),
    "7-20": ("139", absbox(1434, 604, 1966, 864, 6)),
    "8-24": ("148", pv("R", 40, 60, 820, 620)),
    "9-4": ("170", pv("R", 40, 90, 820, 430)),
    "9-11": ("171", absbox(1394, 528, 1966, 720, 6)),
    "9-12": ("172", pv("L", 80, 80, 820, 380)),
    "9-14": ("172", pv("R", 40, 70, 820, 430)),
    "9-15": ("172", pv("R", 40, 520, 850, 820)),
    "9-16": ("173", pv("L", 80, 100, 820, 380)),
    "9-23": ("174", absbox(1434, 456, 1966, 672, 6)),
    "9-24": ("175", absbox(540, 140, 1180, 636, 4)),
    "9-25": ("175", absbox(1350, 168, 1966, 496, 6)),
    "9-29": ("176", absbox(1390, 124, 1966, 496, 6)),
    "9-32": ("177", pv("R", 40, 70, 820, 420)),
    "9-34": ("178", pv("L", 80, 280, 850, 780)),
    "9-35": ("179", absbox(540, 80, 1180, 820, 4)),
    "9-38": ("180", absbox(648, 444, 1180, 616, 6)),
    "9-41": ("180", pv("R", 60, 480, 820, 760)),
}


def main():
    crops_meta = {}
    for key, (page, box) in CROPS.items():
        ch, q = key.split("-")
        fname = f"ch{int(ch):02d}_q{int(q):02d}.png"
        im = Image.open(IMG / f"{page}.png")
        w, h = im.size
        l, t, r, b = box
        l, t, r, b = max(0, l), max(0, t), min(w, r), min(h, b)
        crop = im.crop((l, t, r, b))
        if key == "9-35":
            r2 = im.crop((1350, 76, 1966, 404))
            gap = 8
            combo = Image.new(
                "RGB",
                (max(crop.width, r2.width), crop.height + gap + r2.height),
                (255, 255, 255),
            )
            combo.paste(crop, (0, 0))
            combo.paste(r2, (0, crop.height + gap))
            crop = combo
        crop.save(OUT / fname, optimize=True)
        rel = f"images/figures/{fname}"
        crops_meta[key] = {"page": page, "box": [l, t, r, b], "file": rel}
        print(f"{key}: page={page} box={[l, t, r, b]} size={crop.size} -> {fname}")

    crops_path = DATA / "figure_crops.json"
    existing = {}
    if crops_path.exists():
        existing = json.loads(crops_path.read_text(encoding="utf-8"))
    existing.update(crops_meta)
    crops_path.write_text(
        json.dumps(existing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("wrote", crops_path, "keys", len(existing))

    for key, meta in crops_meta.items():
        ch, q = map(int, key.split("-"))
        chfile = DATA / f"chapter{ch:02d}.json"
        data = json.loads(chfile.read_text(encoding="utf-8"))
        questions = data.get("questions", data if isinstance(data, list) else [])
        for item in questions:
            if item.get("id") == q:
                item["image"] = meta["file"]
                break
        chfile.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(f"updated chapter{ch:02d}.json q{q}")

    fmap_path = DATA / "figure_map.json"
    fmap = json.loads(fmap_path.read_text(encoding="utf-8"))
    for key, meta in crops_meta.items():
        page = meta["page"]
        entry = fmap.get(key, {"source": "manual"})
        entry["page"] = page
        entry["image"] = f"book_images/{page}.png"
        fmap[key] = entry
    fmap_path.write_text(
        json.dumps(fmap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("updated figure_map.json")


if __name__ == "__main__":
    main()
