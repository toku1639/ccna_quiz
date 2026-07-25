"""Recrop chapter 10 ACL figures from question pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"
BOOK = BASE / "book_images"

# Only keys for chapter 10. Concurrent-safe: load → update these → dump.
FINAL = {
    "10-11": {
        "page": "201",
        "box": [650, 155, 1210, 290],
        "file": "images/figures/ch10_q11.png",
        "note": "R2-R1-cloud topology 172.16.30/20/10.0/24",
        "source": "book_images/201.png",
    },
    "10-14": {
        "page": "202",
        "box": [640, 185, 1200, 355],
        "file": "images/figures/ch10_q14.png",
        "note": "192.168.100.64/28 + .80/28 clouds -> R1 Fa0/0,Fa0/1 -> S0/0 Internet",
        "source": "book_images/202.png",
    },
    "10-16": {
        "page": "202",
        "box": [1415, 145, 1990, 365],
        "file": "images/figures/ch10_q16.png",
        "note": "172.31.5.0/27 switch with servers .5/.10, router Fa0/Fa1",
        "source": "book_images/202.png",
    },
    "10-17": {
        "page": "203",
        "box": [535, 200, 1205, 695],
        "file": "images/figures/ch10_q17.png",
        "note": "R1/R2 topology 192.168.20/10.0/26 + R2 ACL100 config",
        "source": "book_images/203.png",
    },
    "10-18": {
        "page": "203",
        "box": [1420, 35, 1995, 335],
        "file": "images/figures/ch10_q18.png",
        "note": "R1 + PC1 172.16.1.100 topology and show ip int brief",
        "source": "book_images/203.png",
    },
    "10-21": {
        "page": "204",
        "box": [1410, 155, 1990, 330],
        "file": "images/figures/ch10_q21.png",
        "note": "show access-lists Extended IP access list TEST",
        "source": "book_images/204.png",
    },
}

Q_IMAGE = {11, 14, 16, 17, 18, 21}


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    pages: dict[str, Image.Image] = {}

    def get(pg: str) -> Image.Image:
        if pg not in pages:
            pages[pg] = Image.open(BOOK / f"{pg}.png").convert("RGB")
        return pages[pg]

    for key, meta in FINAL.items():
        box = tuple(meta["box"])
        im = get(meta["page"])
        w, h = im.size
        l, t, r, b = box
        l, t, r, b = max(0, l), max(0, t), min(w, r), min(h, b)
        crop = im.crop((l, t, r, b))
        out = BASE / meta["file"]
        out.parent.mkdir(parents=True, exist_ok=True)
        crop.save(out)
        print(f"wrote {meta['file']} {crop.size} page={meta['page']} box={[l, t, r, b]}")

    crops_path = DATA / "figure_crops.json"
    crops = json.loads(crops_path.read_text(encoding="utf-8"))
    for key, meta in FINAL.items():
        crops[key] = {
            "box": meta["box"],
            "file": meta["file"],
            "image": meta["file"],
            "note": meta["note"],
            "page": meta["page"],
            "source": meta["source"],
        }
    crops_path.write_text(
        json.dumps(crops, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("updated figure_crops.json keys", sorted(FINAL))

    ch_path = DATA / "chapter10.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid in Q_IMAGE:
            q["image"] = f"images/figures/ch10_q{qid:02d}.png"
        for key in ("image", "explanationImage"):
            p = q.get(key)
            if p and not (BASE / p).exists():
                raise SystemExit(f"missing file for Q{qid} {key}: {p}")
    ch_path.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("synced chapter10.json")


if __name__ == "__main__":
    main()
