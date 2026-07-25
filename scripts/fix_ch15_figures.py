# -*- coding: utf-8 -*-
"""Recrop chapter 15 explanation figures from answer pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"
BOOK = BASE / "book_images"

# Chapter 15 targets are explanationImage-only (answer pages).
FINAL = {
    "15-1-ans": {
        "page": "299",
        "box": [630, 515, 1205, 805],
        "file": "images/figures/ch15_q01_ans.png",
        "note": "【サーバ仮想化の導入効果】 before/after management cost diagram",
        "source": "book_images/299.png",
    },
    "15-2-ans": {
        "page": "300",
        "box": [555, 35, 1060, 390],
        "file": "images/figures/ch15_q02_ans.png",
        "note": "【仮想スイッチの仕組み】 VM/vNIC/vSwitch/physical NIC",
        "source": "book_images/300.png",
    },
    "15-10-ans": {
        "page": "302",
        "box": [525, 400, 1135, 840],
        "file": "images/figures/ch15_q10_ans.png",
        "note": "【SDNアーキテクチャコンポーネント】 NBI/SBI layers",
        "source": "book_images/302.png",
    },
    "15-12-ans": {
        "page": "303",
        "box": [520, 455, 1135, 770],
        "file": "images/figures/ch15_q12_ans.png",
        "note": "【SDNの導入効果】 traditional vs controller management",
        "source": "book_images/303.png",
    },
    "15-16-ans": {
        "page": "304",
        "box": [545, 545, 1185, 835],
        "file": "images/figures/ch15_q16_ans.png",
        "note": "【スパイン／リーフ構成】 ACI spine/leaf + scale note",
        "source": "book_images/304.png",
    },
    "15-22-ans": {
        "page": "306",
        "box": [1335, 355, 1995, 1005],
        "file": "images/figures/ch15_q22_ans.png",
        "note": "【レイヤ2マーキング (CoS値)】 802.1Q tag + field defs",
        "source": "book_images/306.png",
    },
    "15-24-ans": {
        "page": "308",
        "box": [1340, 35, 1990, 700],
        "file": "images/figures/ch15_q24_ans.png",
        "note": "【テールドロップ】 + 【WRED】 congestion diagrams",
        "source": "book_images/308.png",
    },
    "15-27-ans": {
        "page": "309",
        "box": [1375, 630, 1965, 860],
        "file": "images/figures/ch15_q27_ans.png",
        "note": "【設定の自動化（Ansibleの場合）】 Playbook apply diagram",
        "source": "book_images/309.png",
    },
    "15-28-ans": {
        "page": "310",
        "box": [525, 485, 1205, 905],
        "file": "images/figures/ch15_q28_ans.png",
        "note": "【JSONの記述例】 + 【XMLの記述例】 annotated samples",
        "source": "book_images/310.png",
    },
    "15-30-ans": {
        "page": "310",
        "box": [1365, 575, 1985, 810],
        "file": "images/figures/ch15_q30_ans.png",
        "note": "【REST APIの概要】 HTTP request/response + JSON/XML",
        "source": "book_images/310.png",
    },
    "15-31-ans": {
        "page": "311",
        "box": [540, 560, 1100, 800],
        "file": "images/figures/ch15_q31_ans.png",
        "note": "【CRUDとHTTPメソッド】 Create/Read/Update/Delete table",
        "source": "book_images/311.png",
    },
}

ANS_IMAGE = {1, 2, 10, 12, 16, 22, 24, 27, 28, 30, 31}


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
        if k == "15" or k.startswith("15-"):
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
    print("updated figure_crops.json (15-* only)")

    ch_path = DATA / "chapter15.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = q["id"]
        if qid not in ANS_IMAGE:
            continue
        # Known Ch15 figure targets are explanationImage-only
        q.pop("image", None)
        q["explanationImage"] = f"images/figures/ch15_q{qid:02d}_ans.png"
        p = q["explanationImage"]
        if not (BASE / p).exists():
            raise SystemExit(f"missing file for q{qid} explanationImage={p}")
    ch_path.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("updated chapter15.json")


if __name__ == "__main__":
    main()
