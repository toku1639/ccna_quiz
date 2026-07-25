# -*- coding: utf-8 -*-
"""Recrop chapter 14 figures from question/answer pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"
BOOK = BASE / "book_images"

FINAL = {
    "14-3": {
        "page": "271",
        "box": [620, 800, 1205, 1065],
        "file": "images/figures/ch14_q03.png",
        "note": "RT1-SW1-RT2-RT3-SW5 + HUB1/SW2/SW3/SW4 CDP topology",
        "source": "book_images/271.png",
    },
    "14-3-ans": {
        "page": "280",
        "box": [540, 35, 1185, 1010],
        "file": "images/figures/ch14_q03_ans.png",
        "note": "【show cdp neighbors detailコマンドの出力例】 annotated CDP output",
        "source": "book_images/280.png",
    },
    "14-4": {
        "page": "271",
        "box": [1340, 110, 1985, 310],
        "file": "images/figures/ch14_q04.png",
        "note": "show cdp neighbors output with command redacted",
        "source": "book_images/271.png",
    },
    "14-5": {
        "page": "271",
        "box": [1365, 545, 1985, 860],
        "file": "images/figures/ch14_q05.png",
        "note": "Switch1-Router1-Router2-Switch2 topology + show cdp neighbors blanks ①-④",
        "source": "book_images/271.png",
    },
    "14-7": {
        "page": "272",
        "box": [540, 465, 1175, 760],
        "file": "images/figures/ch14_q07.png",
        "note": "Central-Branch topology + Central#show cdp entry *",
        "source": "book_images/272.png",
    },
    "14-41": {
        "page": "277",
        "box": [620, 480, 1150, 705],
        "file": "images/figures/ch14_q41.png",
        "note": "RT1 Fa0 with NetFlow collector 192.168.1.100 UDP/9996",
        "source": "book_images/277.png",
    },
    "14-41-ans": {
        "page": "291",
        "box": [1340, 170, 1995, 1120],
        "file": "images/figures/ch14_q41_ans.png",
        "note": "【show ip cache flowコマンドの出力例】 annotated NetFlow table",
        "source": "book_images/291.png",
    },
}

Q_IMAGE = {3, 4, 5, 7, 41}
ANS_IMAGE = {3, 41}


def main() -> None:
    pages: dict[str, Image.Image] = {}

    def get(pg: str) -> Image.Image:
        if pg not in pages:
            pages[pg] = Image.open(BOOK / f"{pg}.png")
        return pages[pg]

    FIG.mkdir(parents=True, exist_ok=True)
    for key, meta in FINAL.items():
        box = tuple(meta["box"])
        crop = get(meta["page"]).crop(box)
        out = BASE / meta["file"]
        crop.save(out)
        print(f"wrote {meta['file']} {crop.size} page={meta['page']} box={list(box)}")

    crops_path = DATA / "figure_crops.json"
    crops = json.loads(crops_path.read_text(encoding="utf-8"))
    for k in list(crops.keys()):
        if k == "14" or k.startswith("14-"):
            del crops[k]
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
        json.dumps(crops, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print("updated figure_crops.json (14-* only)")

    ch_path = DATA / "chapter14.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid in Q_IMAGE:
            q["image"] = f"images/figures/ch14_q{qid:02d}.png"
        else:
            q.pop("image", None)
        if qid in ANS_IMAGE:
            q["explanationImage"] = f"images/figures/ch14_q{qid:02d}_ans.png"
        else:
            q.pop("explanationImage", None)
        for key in ("image", "explanationImage"):
            p = q.get(key)
            if p and not (BASE / p).exists():
                raise SystemExit(f"missing file for q{qid} {key}={p}")
    ch_path.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("updated chapter14.json")


if __name__ == "__main__":
    main()
