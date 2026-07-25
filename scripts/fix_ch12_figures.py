# -*- coding: utf-8 -*-
"""Recrop chapter 12 figures from question/answer pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"
BOOK = BASE / "book_images"

# Separate keys only (no ans_box nesting). Pages are book_images scan IDs.
FINAL = {
    "12-2": {
        "page": "231",
        "box": [560, 305, 1065, 575],
        "file": "images/figures/ch12_q02.png",
        "note": "DHCP client/server blank message exchange ①-④",
        "source": "book_images/231.png",
    },
    "12-2-ans": {
        "page": "239",
        "box": [1340, 145, 1995, 900],
        "file": "images/figures/ch12_q02_ans.png",
        "note": "DHCP message table + 【DHCPの動作】 sequence diagram",
        "source": "book_images/239.png",
    },
    "12-11-ans": {
        "page": "243",
        "box": [1340, 95, 1995, 725],
        "file": "images/figures/ch12_q11_ans.png",
        "note": "【スタティックNATの設定例】 diagram + NAT table + CLI (A/B/C)",
        "source": "book_images/243.png",
    },
    "12-15": {
        "page": "233",
        "box": [1365, 120, 1980, 235],
        "file": "images/figures/ch12_q15.png",
        "note": "show ip nat translations static entry (question CLI)",
        "source": "book_images/233.png",
    },
    "12-15-ans": {
        "page": "244",
        "box": [1350, 200, 1975, 405],
        "file": "images/figures/ch12_q15_ans.png",
        "note": "annotated show ip nat translations (内部グローバル/内部ローカル)",
        "source": "book_images/244.png",
    },
    "12-19": {
        "page": "234",
        "box": [1340, 410, 1980, 525],
        "file": "images/figures/ch12_q19.png",
        "note": "show ip nat translations after PAT (172.18.100.1)",
        "source": "book_images/234.png",
    },
    "12-19-ans": {
        "page": "246",
        "box": [450, 240, 1185, 785],
        "file": "images/figures/ch12_q19_ans.png",
        "note": "【PAT変換後の送信元IPアドレス】 NAT flow diagram",
        "source": "book_images/246.png",
    },
    "12-20": {
        "page": "234",
        "box": [1340, 780, 1980, 905],
        "file": "images/figures/ch12_q20.png",
        "note": "show ip nat translations after PAT (192.18.111.1)",
        "source": "book_images/234.png",
    },
    "12-20-ans": {
        "page": "246",
        "box": [1395, 245, 1985, 805],
        "file": "images/figures/ch12_q20_ans.png",
        "note": "【PAT変換後の宛先IPアドレス】 NAT flow diagram",
        "source": "book_images/246.png",
    },
    "12-27": {
        "page": "236",
        "box": [560, 300, 1185, 565],
        "file": "images/figures/ch12_q27.png",
        "note": "R1-R2 PPP topology + both running configs",
        "source": "book_images/236.png",
    },
    "12-38": {
        "page": "238",
        "box": [635, 185, 1195, 400],
        "file": "images/figures/ch12_q38.png",
        "note": "GRE tunnel topology RT1/RT2 + OSPF config",
        "source": "book_images/238.png",
    },
    "12-38-ans": {
        "page": "253",
        "box": [440, 55, 1180, 335],
        "file": "images/figures/ch12_q38_ans.png",
        "note": "【GREトンネルの概要】 encapsulation diagram",
        "source": "book_images/253.png",
    },
}

Q_IMAGE = {2, 15, 19, 20, 27, 38}
ANS_IMAGE = {2, 11, 15, 19, 20, 38}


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
    # Drop only our chapter keys, then rewrite finals (preserve other chapters)
    for k in list(crops.keys()):
        if k == "12" or k.startswith("12-"):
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
    print("updated figure_crops.json (12-* only)")

    ch_path = DATA / "chapter12.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid in Q_IMAGE:
            q["image"] = f"images/figures/ch12_q{qid:02d}.png"
        else:
            q.pop("image", None)
        if qid in ANS_IMAGE:
            q["explanationImage"] = f"images/figures/ch12_q{qid:02d}_ans.png"
        else:
            q.pop("explanationImage", None)
        for key in ("image", "explanationImage"):
            p = q.get(key)
            if p and not (BASE / p).exists():
                raise SystemExit(f"missing file for q{qid} {key}={p}")
    ch_path.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("updated chapter12.json")


if __name__ == "__main__":
    main()
