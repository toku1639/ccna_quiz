"""Detect oval/figure bounds and finalize 9-14, 9-16, 9-32 crops."""
from PIL import Image
import numpy as np
from pathlib import Path
import json

SRC = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures")
PREV = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\_preview")
crops_path = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data\figure_crops.json")
crops = json.loads(crops_path.read_text(encoding="utf-8"))

PREV.mkdir(parents=True, exist_ok=True)

# --- 9-14: right half of 172, find gray oval ---
img172 = Image.open(SRC / "172.png")
arr = np.array(img172.convert("RGB"))
# gray oval fill is roughly R≈G≈B in 200-230 range, not pure white
gray = (
    (np.abs(arr[:, :, 0].astype(int) - arr[:, :, 1]) < 12)
    & (np.abs(arr[:, :, 1].astype(int) - arr[:, :, 2]) < 12)
    & (arr[:, :, 0] > 185)
    & (arr[:, :, 0] < 235)
)
# restrict to right page upper area (question 14 figure)
roi = gray[100:450, 1300:2300]
ys, xs = np.where(roi)
print("9-14 gray pixels", len(xs))
if len(xs):
    l, t, r, b = xs.min() + 1300, ys.min() + 100, xs.max() + 1300, ys.max() + 100
    print("9-14 auto oval", [l, t, r, b])
    # pad slightly
    box14 = [max(1300, l - 8), max(100, t - 8), min(2300, r + 8), min(450, b + 5)]
else:
    box14 = [1360, 140, 2180, 408]

# exclude chapter bar: anything with very dark pixels near right
# force right edge left of vertical divider (~2260?) by scanning
col_dark = np.mean(arr[140:420, 2100:2350, 0] < 40, axis=0)
div = np.where(col_dark > 0.3)[0]
if len(div):
    divider_x = 2100 + int(div[0])
    print("9-14 divider", divider_x)
    box14[2] = min(box14[2], divider_x - 5)

print("9-14 final box", box14)

# --- 9-16: left half of 173 ---
img173 = Image.open(SRC / "173.png")
arr173 = np.array(img173.convert("RGB"))
gray16 = (
    (np.abs(arr173[:, :, 0].astype(int) - arr173[:, :, 1]) < 12)
    & (np.abs(arr173[:, :, 1].astype(int) - arr173[:, :, 2]) < 12)
    & (arr173[:, :, 0] > 185)
    & (arr173[:, :, 0] < 235)
)
roi16 = gray16[180:420, 200:1260]
ys, xs = np.where(roi16)
print("9-16 gray pixels", len(xs))
if len(xs):
    l, t, r, b = xs.min() + 200, ys.min() + 180, xs.max() + 200, ys.max() + 180
    print("9-16 auto oval", [l, t, r, b])
    box16 = [max(200, l - 5), max(180, t - 5), min(1260, r + 8), min(420, b + 3)]
else:
    box16 = [300, 205, 1255, 372]
print("9-16 final box", box16)

# --- 9-32: find rounded rect by near-black border ---
img177 = Image.open(SRC / "177.png")
arr177 = np.array(img177.convert("L"))
# border pixels of the box are dark gray/black
border = (arr177 > 40) & (arr177 < 120)
roi32 = border[130:420, 1350:2150]
# also use fill detection for light gray box fill
fill = (arr177 > 200) & (arr177 < 230)
roi_fill = fill[130:420, 1350:2150]
# combine: any non-white content in figure region
content = arr177[130:420, 1350:2100] < 245
ys, xs = np.where(content)
print("9-32 content pixels", len(xs))
if len(xs):
    l, t, r, b = xs.min() + 1350, ys.min() + 130, xs.max() + 1350, ys.max() + 130
    print("9-32 auto", [l, t, r, b])
    box32 = [l - 3, t - 3, r + 5, b + 3]
else:
    box32 = [1364, 147, 2020, 400]
print("9-32 final box", box32)

fixes = {
    "9-14": ("172.png", box14, "ch09_q14.png"),
    "9-16": ("173.png", box16, "ch09_q16.png"),
    "9-32": ("177.png", box32, "ch09_q32.png"),
}

for key, (page, box, fname) in fixes.items():
    box = [int(x) for x in box]
    img = Image.open(SRC / page)
    c = img.crop(tuple(box))
    c.save(OUT / fname)
    c.save(PREV / f"v4_{key.replace('-', '_')}.png")
    crops[key] = {
        "page": page.replace(".png", ""),
        "box": box,
        "file": f"images/figures/{fname}",
    }
    print(key, box, c.size)

crops_path.write_text(
    json.dumps(crops, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print("saved")
