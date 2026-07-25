"""Recrop chapter 3 figures from question pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"

FINAL = {
    "3-8": {
        "page": "051",
        "box": [645, 430, 1200, 850],
        "file": "images/figures/ch03_q08.png",
        "note": "SW-R1-R2-R3-TFTP topology + ping 80%/100% CLI from question page",
        "source": "book_images/051.png",
    },
    "3-11": {
        "page": "051",
        "box": [1425, 675, 1990, 1035],
        "file": "images/figures/ch03_q11.png",
        "note": "Diamond R1-R4/TFTP topology + traceroute CLI from question page",
        "source": "book_images/051.png",
    },
    "3-19": {
        "page": "053",
        "box": [590, 620, 1210, 940],
        "file": "images/figures/ch03_q19.png",
        "note": "SW1#show interfaces status table from question page",
        "source": "book_images/053.png",
    },
    "3-36": {
        "page": "057",
        "box": [625, 170, 1210, 505],
        "file": "images/figures/ch03_q36.png",
        "note": "RT1-RT2-RT3 topology + show ip int brief (cmd redacted) from question page",
        "source": "book_images/057.png",
    },
    "3-39": {
        "page": "058",
        "box": [625, 140, 1215, 1045],
        "file": "images/figures/ch03_q39.png",
        "note": "RT1-SW1 topology + show interfaces Fa0 + CDP duplex mismatch from question page",
        "source": "book_images/058.png",
    },
    "3-43": {
        "page": "059",
        "box": [570, 455, 1215, 725],
        "file": "images/figures/ch03_q43.png",
        "note": "Linux ip route / ip addr show eth0 CLI from question page",
        "source": "book_images/059.png",
    },
    "3-44": {
        "page": "059",
        "box": [1365, 115, 1985, 710],
        "file": "images/figures/ch03_q44.png",
        "note": "Windows route print CLI from question page (sidebar trimmed)",
        "source": "book_images/059.png",
    },
}

Q_IMAGE = {8, 11, 19, 36, 39, 43, 44}
ANS_IMAGE: set[int] = set()  # no useful answer-page diagrams for these targets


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

    ch_path = DATA / "chapter03.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid in Q_IMAGE:
            q["image"] = f"images/figures/ch03_q{qid:02d}.png"
        else:
            q.pop("image", None)
        if qid in ANS_IMAGE:
            q["explanationImage"] = f"images/figures/ch03_q{qid:02d}_ans.png"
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
    print("chapter03.json synced")


if __name__ == "__main__":
    main()
