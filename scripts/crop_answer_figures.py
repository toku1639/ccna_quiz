# -*- coding: utf-8 -*-
"""Restore overwritten question crops and write answer-page *_ans.png crops."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

SRC = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\images\figures")
CROPS = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data\figure_crops.json")
OUT.mkdir(parents=True, exist_ok=True)


def save_crop(page: int, box: list[int], name: str, upscale: int = 2) -> Path:
    im = Image.open(SRC / f"{page:03d}.png").crop(tuple(box))
    if upscale != 1:
        im = im.resize((im.width * upscale, im.height * upscale), Image.LANCZOS)
    dest = OUT / name
    im.save(dest)
    print(dest, im.size)
    return dest


def main():
    data = json.loads(CROPS.read_text(encoding="utf-8"))
    for key in ("1-14", "1-15", "1-26", "1-27", "1-29"):
        info = data.get(key)
        if not info:
            print("missing", key)
            continue
        page = int(info["page"])
        box = info["box"]
        ch, q = key.split("-")
        name = f"ch{int(ch):02d}_q{int(q):02d}.png"
        save_crop(page, box, name)

    ans = [
        (10, [500, 200, 1180, 400], "ch01_q09_ans.png"),
        (12, [470, 160, 1180, 380], "ch01_q14_ans.png"),
        (12, [480, 880, 900, 1050], "ch01_q15_ans.png"),
        (13, [1746, 200, 2416, 520], "ch01_q18_ans.png"),
        (8, [1746, 80, 2416, 560], "ch01_q03_ans.png"),
        (11, [1746, 200, 2416, 700], "ch01_q12_ans.png"),
        (299, [480, 520, 1000, 800], "ch15_q01_ans.png"),
        (300, [480, 40, 1150, 340], "ch15_q02_ans.png"),
        (302, [450, 120, 1180, 560], "ch15_q10_ans.png"),
        (239, [1666, 250, 2416, 780], "ch12_q02_ans.png"),
        (243, [1666, 40, 2416, 560], "ch12_q11_ans.png"),
        (244, [450, 180, 1150, 420], "ch12_q15_ans.png"),
    ]
    for page, box, name in ans:
        save_crop(page, box, name)

    # Record ans crops into figure_crops.json
    for page, box, name in ans:
        # parse ch/q from name ch01_q09_ans.png
        parts = name.replace(".png", "").split("_")
        ch = int(parts[0][2:])
        q = int(parts[1][1:])
        key = f"{ch}-{q}-ans"
        data[key] = {
            "page": f"{page:03d}",
            "box": box,
            "file": f"images/figures/{name}",
            "image": f"images/figures/{name}",
            "note": "answer-page figure",
        }
    CROPS.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("updated figure_crops.json")


if __name__ == "__main__":
    main()
