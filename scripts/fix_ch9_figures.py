"""Recrop chapter 9 OSPF figures from question/answer pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"
BOOK = BASE / "book_images"

# Only keys for chapter 9. Concurrent-safe: load → update these → dump.
FINAL = {
    "9-4": {
        "page": "170",
        "box": [1400, 125, 1995, 405],
        "file": "images/figures/ch09_q04.png",
        "note": "hierarchical OSPF AS areas 0-3 + external AS topology",
        "source": "book_images/170.png",
    },
    "9-11": {
        "page": "171",
        "box": [1380, 515, 1965, 720],
        "file": "images/figures/ch09_q11.png",
        "note": "RT1 show ip interface brief CLI",
        "source": "book_images/171.png",
    },
    "9-12": {
        "page": "172",
        "box": [610, 148, 1120, 405],
        "file": "images/figures/ch09_q12.png",
        "note": "multi-access switch with RT1-RT5, DR/BDR labels",
        "source": "book_images/172.png",
    },
    "9-14": {
        "page": "172",
        "box": [1385, 45, 1995, 365],
        "file": "images/figures/ch09_q14.png",
        "note": "OSPF Area 0 topology RT1-RT6 + ISP (blank question diagram)",
        "source": "book_images/172.png",
    },
    "9-14-ans": {
        "page": "186",
        "box": [1395, 290, 1995, 710],
        "file": "images/figures/ch09_q14_ans.png",
        "note": "DR/BDR election annotated topology with multi-access legend",
        "source": "book_images/186.png",
    },
    "9-15": {
        "page": "172",
        "box": [1410, 630, 1995, 875],
        "file": "images/figures/ch09_q15.png",
        "note": "RouterA-E multi-access segment with priority and DR/BDR",
        "source": "book_images/172.png",
    },
    "9-16": {
        "page": "173",
        "box": [630, 125, 1140, 345],
        "file": "images/figures/ch09_q16.png",
        "note": "OSPF Area 0 RT1/RT2/RT3 on shared switch",
        "source": "book_images/173.png",
    },
    "9-23": {
        "page": "174",
        "box": [1415, 435, 1965, 690],
        "file": "images/figures/ch09_q23.png",
        "note": "show ip route OSPF cost excerpt",
        "source": "book_images/174.png",
    },
    "9-23-ans": {
        "page": "189",
        "box": [1395, 95, 1995, 555],
        "file": "images/figures/ch09_q23_ans.png",
        "note": "OSPF path cost calculation topology with totals",
        "source": "book_images/189.png",
    },
    "9-24": {
        "page": "175",
        "box": [535, 165, 1195, 640],
        "file": "images/figures/ch09_q24.png",
        "note": "R1-R2 dual-link topology + show ip route ECMP",
        "source": "book_images/175.png",
    },
    "9-25": {
        "page": "175",
        "box": [1355, 155, 1985, 525],
        "file": "images/figures/ch09_q25.png",
        "note": "R1 show ip route with O/D/S routes",
        "source": "book_images/175.png",
    },
    "9-29": {
        "page": "176",
        "box": [1390, 105, 1985, 500],
        "file": "images/figures/ch09_q29.png",
        "note": "partial show ip ospf interface output (DR/BDR/timers)",
        "source": "book_images/176.png",
    },
    "9-32": {
        "page": "177",
        "box": [1380, 120, 1990, 400],
        "file": "images/figures/ch09_q32.png",
        "note": "OSPF Area 0 R1-R4 topology with subnets",
        "source": "book_images/177.png",
    },
    "9-34": {
        "page": "178",
        "box": [560, 400, 1175, 795],
        "file": "images/figures/ch09_q34.png",
        "note": "ISP-RT1-RT2 Area10 topology + RT1/RT2 OSPF configs",
        "source": "book_images/178.png",
    },
    "9-35": {
        "page": "179",
        "box": [535, 190, 1195, 815],
        "box2": [1345, 40, 1985, 415],
        "file": "images/figures/ch09_q35.png",
        "note": "topology+R1 CLI stitched above R2 CLI",
        "source": "book_images/179.png",
    },
    "9-35-ans": {
        "page": "194",
        "box": [610, 280, 1205, 895],
        "file": "images/figures/ch09_q35_ans.png",
        "note": "default-information originate with/without default route",
        "source": "book_images/194.png",
    },
    "9-38": {
        "page": "180",
        "box": [620, 415, 1190, 575],
        "file": "images/figures/ch09_q38.png",
        "note": "Core-Ro show ip ospf neighbor table",
        "source": "book_images/180.png",
    },
    "9-41": {
        "page": "180",
        "box": [1395, 715, 1985, 915],
        "file": "images/figures/ch09_q41.png",
        "note": "RT1-RT2 Area1 cost/MTU mismatch topology",
        "source": "book_images/180.png",
    },
}

Q_IMAGE = {4, 11, 12, 14, 15, 16, 23, 24, 25, 29, 32, 34, 35, 38, 41}
ANS_IMAGE = {14, 23, 35}


def get_page(cache: dict[str, Image.Image], pg: str) -> Image.Image:
    if pg not in cache:
        cache[pg] = Image.open(BOOK / f"{pg}.png").convert("RGB")
    return cache[pg]


def crop_box(im: Image.Image, box: list[int]) -> Image.Image:
    w, h = im.size
    l, t, r, b = box
    l, t = max(0, l), max(0, t)
    r, b = min(w, r), min(h, b)
    return im.crop((l, t, r, b))


def stitch_35(im: Image.Image, box: list[int], box2: list[int]) -> Image.Image:
    top = crop_box(im, box)
    bottom = crop_box(im, box2)
    gap = 10
    out = Image.new(
        "RGB",
        (max(top.width, bottom.width), top.height + gap + bottom.height),
        (255, 255, 255),
    )
    out.paste(top, (0, 0))
    out.paste(bottom, (0, top.height + gap))
    return out


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    pages: dict[str, Image.Image] = {}

    for key, meta in FINAL.items():
        im = get_page(pages, meta["page"])
        if key == "9-35":
            crop = stitch_35(im, meta["box"], meta["box2"])
        else:
            crop = crop_box(im, meta["box"])
        out = BASE / meta["file"]
        out.parent.mkdir(parents=True, exist_ok=True)
        crop.save(out)
        print(f"wrote {meta['file']} {crop.size} page={meta['page']} box={meta['box']}")

    crops_path = DATA / "figure_crops.json"
    crops = json.loads(crops_path.read_text(encoding="utf-8"))
    for key, meta in FINAL.items():
        entry = {
            "box": meta["box"],
            "file": meta["file"],
            "image": meta["file"],
            "note": meta["note"],
            "page": meta["page"],
            "source": meta["source"],
        }
        if "box2" in meta:
            entry["box2"] = meta["box2"]
        crops[key] = entry
    crops_path.write_text(
        json.dumps(crops, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("updated figure_crops.json keys", sorted(k for k in FINAL))

    ch_path = DATA / "chapter09.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid in Q_IMAGE:
            q["image"] = f"images/figures/ch09_q{qid:02d}.png"
        if qid in ANS_IMAGE:
            q["explanationImage"] = f"images/figures/ch09_q{qid:02d}_ans.png"
        for key in ("image", "explanationImage"):
            p = q.get(key)
            if p and not (BASE / p).exists():
                raise SystemExit(f"missing file for Q{qid} {key}: {p}")
    ch_path.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("synced chapter09.json")


if __name__ == "__main__":
    main()
