"""Recrop chapter 1 figures from question/answer pages and sync JSON."""
from __future__ import annotations

import json
import os
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"

FINAL = {
    "1-14": {
        "page": "004",
        "box": [530, 365, 1175, 455],
        "file": "images/figures/ch01_q14.png",
        "note": "DIX blank frame from question page",
        "source": "book_images/004.png",
    },
    "1-14-ans": {
        "page": "012",
        "box": [520, 125, 1190, 460],
        "file": "images/figures/ch01_q14_ans.png",
        "note": "DIX filled frame + Type/FCS notes from answer page",
        "source": "book_images/012.png",
    },
    "1-15-ans": {
        "page": "012",
        "box": [530, 905, 1045, 1075],
        "file": "images/figures/ch01_q15_ans.png",
        "note": "MAC address OUI+Serial diagram from answer page",
        "source": "book_images/012.png",
    },
    "1-3-ans": {
        "page": "008",
        "box": [1410, 155, 1995, 505],
        "file": "images/figures/ch01_q03_ans.png",
        "note": "OSI 7-layer table from answer page",
        "source": "book_images/008.png",
    },
    "1-9-ans": {
        "page": "010",
        "box": [530, 165, 1180, 415],
        "file": "images/figures/ch01_q09_ans.png",
        "note": "PDU names diagram from answer page",
        "source": "book_images/010.png",
    },
    "1-12-ans": {
        "page": "011",
        "box": [1350, 50, 1995, 400],
        "file": "images/figures/ch01_q12_ans.png",
        "note": "Decimal-to-binary method2 division from answer page",
        "source": "book_images/011.png",
    },
    "1-18-ans": {
        "page": "013",
        "box": [1405, 315, 1995, 465],
        "file": "images/figures/ch01_q18_ans.png",
        "note": "Collision detection diagram from answer page",
        "source": "book_images/013.png",
    },
    "1-26": {
        "page": "006",
        "box": [1400, 130, 1995, 700],
        "file": "images/figures/ch01_q26.png",
        "note": "SW1 topology + MAC table + frame from question page",
        "source": "book_images/006.png",
    },
    "1-27": {
        "page": "007",
        "box": [530, 100, 1185, 610],
        "file": "images/figures/ch01_q27.png",
        "note": "SW1 topology + MAC table + frame from question page",
        "source": "book_images/007.png",
    },
    "1-29": {
        "page": "007",
        "box": [1400, 430, 1995, 750],
        "file": "images/figures/ch01_q29.png",
        "note": "Router/SW/Internet topology from question page",
        "source": "book_images/007.png",
    },
}

# Question IDs that should only have explanationImage (no question-page figure)
ANS_ONLY = {3, 9, 12, 15, 18}
# Question IDs that should have question image
Q_IMAGE = {14, 26, 27, 29}
# Question IDs that should have explanation image
ANS_IMAGE = {3, 9, 12, 14, 15, 18}


def main() -> None:
    pages: dict[str, Image.Image] = {}

    def get(pg: str) -> Image.Image:
        if pg not in pages:
            pages[pg] = Image.open(BASE / "book_images" / f"{pg}.png")
        return pages[pg]

    for key, meta in FINAL.items():
        box = tuple(meta["box"])
        crop = get(meta["page"]).crop(box)
        out = BASE / meta["file"]
        out.parent.mkdir(parents=True, exist_ok=True)
        crop.save(out)
        print(f"wrote {meta['file']} {crop.size} page={meta['page']} box={box}")

    # Remove obsolete question-side clones
    for fn in ("ch01_q09.png", "ch01_q15.png", "ch01_q18.png"):
        p = FIG / fn
        if p.exists():
            p.unlink()
            print("removed", fn)

    crops_path = DATA / "figure_crops.json"
    crops = json.loads(crops_path.read_text(encoding="utf-8"))
    for obsolete in ("1-9", "1-15", "1-18"):
        if obsolete in crops:
            del crops[obsolete]
            print("removed crop key", obsolete)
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

    ch_path = DATA / "chapter01.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid in Q_IMAGE:
            q["image"] = f"images/figures/ch01_q{qid:02d}.png"
        else:
            q.pop("image", None)
        if qid in ANS_IMAGE:
            q["explanationImage"] = f"images/figures/ch01_q{qid:02d}_ans.png"
        else:
            q.pop("explanationImage", None)

        for key in ("image", "explanationImage"):
            rel = q.get(key)
            if not rel:
                continue
            full = BASE / rel
            if not full.exists():
                raise SystemExit(f"missing file for Q{qid} {key}: {rel}")
            print(f"Q{qid} {key}: OK ({full.stat().st_size} bytes)")

    ch_path.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("chapter01.json synced")


if __name__ == "__main__":
    main()
