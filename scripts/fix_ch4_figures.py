"""Recrop chapter 4 figures from question/answer pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"

FINAL = {
    "4-32": {
        "page": "083",
        "box": [1420, 130, 1990, 440],
        "file": "images/figures/ch04_q32.png",
        "note": "RT1/SW1/SW2 VLAN2/VLAN3 trunk topology from question page",
        "source": "book_images/083.png",
    },
    "4-32-ans": {
        "page": "099",
        "box": [1390, 745, 1985, 1100],
        "file": "images/figures/ch04_q32_ans.png",
        "note": "Router-on-a-stick with Fa0/0.2/.3 + trunk encapsulation notes",
        "source": "book_images/099.png",
    },
    "4-35": {
        "page": "085",
        "box": [1415, 160, 1975, 475],
        "file": "images/figures/ch04_q35.png",
        "note": "R1-SW1-SW2 topology + SW trunk CLI from question page (sidebar trimmed)",
        "source": "book_images/085.png",
    },
}

Q_IMAGE = {32, 35}
ANS_IMAGE = {32}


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

    ch_path = DATA / "chapter04.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid in Q_IMAGE:
            q["image"] = f"images/figures/ch04_q{qid:02d}.png"
        else:
            q.pop("image", None)
        if qid in ANS_IMAGE:
            q["explanationImage"] = f"images/figures/ch04_q{qid:02d}_ans.png"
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
    print("chapter04.json synced")


if __name__ == "__main__":
    main()
