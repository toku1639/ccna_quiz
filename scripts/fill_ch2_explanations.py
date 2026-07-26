# -*- coding: utf-8 -*-
"""Apply Chapter 2 explanation overrides into chapter02.json and explanation_overrides.json.

Also crops answer-page figures into images/figures/ and updates figure_crops.json
keys matching 2-*-ans (preserving all other keys).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ch2_explanations_data import ANS_CROPS, ANS_IMAGE_IDS, CH2  # noqa: E402

DATA = ROOT / "data"
CH_PATH = DATA / "chapter02.json"
OVR_PATH = DATA / "explanation_overrides.json"
CROPS_PATH = DATA / "figure_crops.json"


def format_answer(answer: list[str]) -> str:
    return "、".join(answer)


def crop_figures() -> None:
    pages: dict[str, Image.Image] = {}

    def get(pg: str) -> Image.Image:
        if pg not in pages:
            pages[pg] = Image.open(ROOT / "book_images" / f"{pg}.png")
        return pages[pg]

    crops = json.loads(CROPS_PATH.read_text(encoding="utf-8"))
    for key, meta in ANS_CROPS.items():
        box = tuple(meta["box"])
        out = ROOT / meta["file"]
        out.parent.mkdir(parents=True, exist_ok=True)
        img = get(meta["page"]).crop(box)
        img.save(out)
        print(f"wrote {meta['file']} {img.size}")
        crops[key] = {
            "box": list(box),
            "file": meta["file"],
            "image": meta["file"],
            "note": meta["note"],
            "page": meta["page"],
            "source": f"book_images/{meta['page']}.png",
        }
    CROPS_PATH.write_text(
        json.dumps(crops, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"updated {CROPS_PATH.name} ({len(ANS_CROPS)} ans keys)")


def apply_explanations() -> None:
    if len(CH2) != 57:
        raise SystemExit(f"expected 57 overrides, got {len(CH2)}")

    ovr = json.loads(OVR_PATH.read_text(encoding="utf-8"))
    ovr["2"] = {str(k): v for k, v in sorted(CH2.items(), key=lambda x: int(x[0]))}
    OVR_PATH.write_text(
        json.dumps(ovr, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote explanation_overrides.json key '2' ({len(CH2)} items)")

    ch = json.loads(CH_PATH.read_text(encoding="utf-8"))
    for q in ch["questions"]:
        qid = str(q["id"])
        if qid not in CH2:
            raise SystemExit(f"missing override for question {qid}")
        ans = format_answer(q["answer"])
        q["explanation"] = f"正解: {ans}\n\n{CH2[qid]}"
        if q["id"] in ANS_IMAGE_IDS:
            q["explanationImage"] = f"images/figures/ch02_q{q['id']:02d}_ans.png"
        elif "explanationImage" in q and q["id"] not in ANS_IMAGE_IDS:
            # keep existing only if still in ANS set; otherwise leave as-is for non-ans
            pass
    CH_PATH.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"updated chapter02.json ({len(ch['questions'])} questions)")


def main() -> None:
    crop_figures()
    apply_explanations()
    # quick quality scan
    ch = json.loads(CH_PATH.read_text(encoding="utf-8"))
    bad = []
    for q in ch["questions"]:
        exp = q.get("explanation", "")
        if "設問の条件に合う" in exp or "設問の条件・用語" in exp:
            bad.append(q["id"])
        if "炉は" in exp or "甲v4" in exp or "TC明P" in exp:
            bad.append(q["id"])
    if bad:
        raise SystemExit(f"quality flags on: {bad}")
    missing_img = [
        q["id"]
        for q in ch["questions"]
        if q["id"] in ANS_IMAGE_IDS
        and not (ROOT / q.get("explanationImage", "")).exists()
    ]
    if missing_img:
        raise SystemExit(f"missing explanationImage files for: {missing_img}")
    print("quality OK")


if __name__ == "__main__":
    main()
