"""Rebuild 9-35 as a tight stitch of the two spread halves."""
import json
import os

from PIL import Image

SRC = r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images"
OUT = r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures"
CROPS = r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data\figure_crops.json"

page = Image.open(os.path.join(SRC, "179.png"))
boxes = [(556, 212, 1192, 822), (1348, 74, 1972, 400)]
parts = [page.crop(b) for b in boxes]

gap = 16
w = max(p.width for p in parts)
h = sum(p.height for p in parts) + gap
sheet = Image.new("RGB", (w, h), "white")
y = 0
for p in parts:
    sheet.paste(p.convert("RGB"), (0, y))
    y += p.height + gap
sheet = sheet.resize((sheet.width * 2, sheet.height * 2), Image.LANCZOS)
sheet.save(os.path.join(OUT, "ch09_q35.png"))

with open(CROPS, encoding="utf-8") as f:
    data = json.load(f)
data["9-35"] = {
    "page": "179",
    "source": "book_images/179.png",
    "box": [list(b) for b in boxes],
    "image": "images/figures/ch09_q35.png",
    "note": "OSPF default route topology + R1/R2 show ip route & running-config (spread stitch)",
}
with open(CROPS, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
print(sheet.size)
