"""Manual precision crops for 9-14, 9-16, 9-32 with verification strips."""
from PIL import Image
from pathlib import Path
import json

SRC = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures")
PREV = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\_preview")
crops_path = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data\figure_crops.json")
crops = json.loads(crops_path.read_text(encoding="utf-8"))

# Empirically tuned from page region vision + earlier good partial crops:
# 9-14: include ISP + full oval; stop above A/B/C choices; stop before chapter bar
# 9-16: full oval with RT1-3; stop above choice A; include full RT2 (extends near gutter)
# 9-32: gray rounded rect only

candidates = {
    "9-14": [
        [1345, 145, 2100, 405],
        [1345, 145, 2085, 400],
        [1355, 150, 2095, 402],
    ],
    "9-16": [
        [480, 175, 1220, 365],
        [500, 170, 1240, 360],
        [460, 168, 1230, 358],
    ],
    "9-32": [
        [1425, 145, 2015, 398],
        [1430, 148, 2010, 395],
        [1410, 145, 2018, 400],
    ],
}

pages = {"9-14": "172.png", "9-16": "173.png", "9-32": "177.png"}
files = {"9-14": "ch09_q14.png", "9-16": "ch09_q16.png", "9-32": "ch09_q32.png"}

# pick middle candidate as primary, save all for vision
for key, boxes in candidates.items():
    img = Image.open(SRC / pages[key])
    for i, box in enumerate(boxes):
        c = img.crop(tuple(box))
        c.save(PREV / f"cand_{key.replace('-', '_')}_{i}.png")
        print(key, i, box, c.size)
    # use candidate 0 as working output
    box = boxes[0]
    c = img.crop(tuple(box))
    c.save(OUT / files[key])
    crops[key] = {
        "page": pages[key].replace(".png", ""),
        "box": box,
        "file": f"images/figures/{files[key]}",
    }

crops_path.write_text(
    json.dumps(crops, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print("wrote primary candidates")
