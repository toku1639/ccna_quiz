"""Recrop chapter 2 figures from question/answer pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"

FINAL = {
    "2-7": {
        "page": "018",
        "box": [645, 120, 1155, 385],
        "file": "images/figures/ch02_q07.png",
        "note": "TCP 3-way handshake blanks (①②③) from question page",
        "source": "book_images/018.png",
    },
    "2-7-ans": {
        "page": "029",
        "box": [545, 390, 1175, 720],
        "file": "images/figures/ch02_q07_ans.png",
        "note": "TCP 3-way handshake with SYN/ACK bits and seq/ack filled",
        "source": "book_images/029.png",
    },
    "2-14": {
        "page": "019",
        "box": [605, 845, 1188, 1025],
        "file": "images/figures/ch02_q14.png",
        "note": "HostA/B-SW-R1-R2-Server topology from question page",
        "source": "book_images/019.png",
    },
    "2-26": {
        "page": "021",
        "box": [645, 170, 1195, 355],
        "file": "images/figures/ch02_q26.png",
        "note": "DHCP DISCOVER broadcast stopped at router from question page",
        "source": "book_images/021.png",
    },
    "2-26-ans": {
        "page": "035",
        "box": [550, 465, 1170, 710],
        "file": "images/figures/ch02_q26_ans.png",
        "note": "DHCP relay agent broadcast→unicast diagram from answer page",
        "source": "book_images/035.png",
    },
    "2-53": {
        "page": "025",
        "box": [1415, 690, 1995, 870],
        "file": "images/figures/ch02_q53.png",
        "note": "R1/R2 dual-site topology with Host A/C addressing from question page",
        "source": "book_images/025.png",
    },
    "2-53-ans": {
        "page": "047",
        "box": [545, 200, 1175, 695],
        "file": "images/figures/ch02_q53_ans.png",
        "note": "R1/R2 /21 subnet binary calc and host ranges from answer page",
        "source": "book_images/047.png",
    },
    "2-54": {
        "page": "026",
        "box": [645, 125, 1170, 310],
        "file": "images/figures/ch02_q54.png",
        "note": "SW1/R1/Internet topology 172.31.122.6/22 from question page",
        "source": "book_images/026.png",
    },
    "2-54-ans": {
        "page": "047",
        "box": [1405, 265, 1985, 500],
        "file": "images/figures/ch02_q54_ans.png",
        "note": "/22 binary calc and host range 172.31.120.1-123.254 from answer page",
        "source": "book_images/047.png",
    },
}

Q_IMAGE = {7, 14, 26, 53, 54}
ANS_IMAGE = {7, 26, 53, 54}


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

    ch_path = DATA / "chapter02.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid in Q_IMAGE:
            q["image"] = f"images/figures/ch02_q{qid:02d}.png"
        else:
            q.pop("image", None)
        if qid in ANS_IMAGE:
            q["explanationImage"] = f"images/figures/ch02_q{qid:02d}_ans.png"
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
    print("chapter02.json synced")


if __name__ == "__main__":
    main()
