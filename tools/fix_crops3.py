from PIL import Image
import numpy as np
from pathlib import Path
import json

SRC = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures")
PREV = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\_preview")
crops_path = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data\figure_crops.json")
crops = json.loads(crops_path.read_text(encoding="utf-8"))

img177 = Image.open(SRC / "177.png")
arr = np.array(img177.convert("L"))
for y in [200, 250, 300, 350]:
    vals = arr[y, 2000:2300]
    for i in range(len(vals) - 5):
        if vals[i] > 245 and vals[i + 1] > 245 and vals[i + 2] > 245:
            if i > 0 and vals[i - 1] < 240:
                print(f"y={y} white starts at x={2000 + i} prev={vals[i - 1]}")
                break

for y in [350, 380]:
    dark = np.where(arr[y, 2100:2400] < 60)[0]
    if len(dark):
        print(f"chapter bar y={y} starts", 2100 + dark[0])

fixes = {
    "9-14": ("172.png", [1360, 140, 2205, 410], "ch09_q14.png"),
    "9-16": ("173.png", [300, 205, 1255, 372], "ch09_q16.png"),
    "9-32": ("177.png", [1364, 147, 2160, 400], "ch09_q32.png"),
}

for key, (page, box, fname) in fixes.items():
    img = Image.open(SRC / page)
    c = img.crop(tuple(box))
    c.save(OUT / fname)
    safe = key.replace("-", "_")
    c.save(PREV / f"final_{safe}.png")
    crops[key] = {
        "page": page.replace(".png", ""),
        "box": box,
        "file": f"images/figures/{fname}",
    }
    print(key, box, c.size)

crops_path.write_text(
    json.dumps(crops, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print("ok")
