"""Helpers for previewing dual-page scans and cutting figure-only crops."""
import json
import os
import sys

from PIL import Image, ImageDraw

SRC = r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images"
OUT = r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures"
WORK = r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\_work"
CROPS = r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data\figure_crops.json"


def page(num):
    return Image.open(os.path.join(SRC, "%s.png" % str(num).zfill(3)))


def preview(num, half=None, grid=True, scale=1.0):
    """Write a gridded preview of a page (or one half) into the work dir."""
    os.makedirs(WORK, exist_ok=True)
    im = page(num)
    w, h = im.size
    ox = 0
    if half == "L":
        im = im.crop((0, 0, w // 2, h))
        ox = 0
    elif half == "R":
        im = im.crop((w // 2, 0, w, h))
        ox = w // 2
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    if grid:
        im = im.convert("RGB")
        d = ImageDraw.Draw(im)
        step = int(100 * scale)
        for x in range(0, im.width, step):
            real = int(x / scale) + ox
            d.line([(x, 0), (x, im.height)], fill=(255, 0, 0), width=1)
            d.text((x + 2, 2), str(real), fill=(255, 0, 0))
        for y in range(0, im.height, step):
            real = int(y / scale)
            d.line([(0, y), (im.width, y)], fill=(0, 0, 255), width=1)
            d.text((2, y + 2), str(real), fill=(0, 0, 255))
    name = "p%s%s.png" % (str(num).zfill(3), "_" + half if half else "")
    p = os.path.join(WORK, name)
    im.save(p)
    print(p, im.size)
    return p


def crop(num, box, key, note="", upscale=2):
    """Crop [l,t,r,b] out of a page and save as ch{NN}_q{MM}.png."""
    ch, q = key.split("-")
    name = "ch%s_q%s.png" % (ch.zfill(2), q.zfill(2))
    im = page(num).crop(tuple(box))
    if upscale and upscale != 1:
        im = im.resize((im.width * upscale, im.height * upscale), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    im.save(p)
    data = {}
    if os.path.exists(CROPS):
        with open(CROPS, encoding="utf-8") as f:
            data = json.load(f)
    data[key] = {
        "page": str(num).zfill(3),
        "source": "book_images/%s.png" % str(num).zfill(3),
        "box": list(box),
        "image": "images/figures/" + name,
        "note": note,
    }
    with open(CROPS, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
    print(p, im.size)
    return p


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    elif cmd == "crop":
        crop(int(sys.argv[2]), json.loads(sys.argv[3]), sys.argv[4])
