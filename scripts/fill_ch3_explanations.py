# -*- coding: utf-8 -*-
"""Apply Chapter 3 explanation overrides into chapter03.json and explanation_overrides.json.

Also crops answer-page figures into images/figures/ and updates figure_crops.json
keys matching 3-*-ans (preserving all other keys, including existing 3-N question crops).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ch3_explanations_data import (  # noqa: E402
    ANS_CROPS,
    ANS_IMAGE_IDS,
    CH3,
    QUESTION_FIXES,
)

DATA = ROOT / "data"
CH_PATH = DATA / "chapter03.json"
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
    # Remove previous ans-only keys for ch3, keep question crops like 3-8
    for key in list(crops.keys()):
        if key.startswith("3-") and key.endswith("-ans"):
            del crops[key]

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


def apply_question_fixes(ch: dict) -> list[int]:
    fixed: list[int] = []
    by_id = {q["id"]: q for q in ch["questions"]}
    for qid, patch in QUESTION_FIXES.items():
        q = by_id.get(qid)
        if not q:
            raise SystemExit(f"QUESTION_FIXES references missing id {qid}")
        changed = False
        for k, v in patch.items():
            if q.get(k) != v:
                q[k] = v
                changed = True
        if changed and qid not in fixed:
            fixed.append(qid)
    return fixed


def apply_explanations() -> list[int]:
    if len(CH3) != 44:
        raise SystemExit(f"expected 44 overrides, got {len(CH3)}")

    ovr = json.loads(OVR_PATH.read_text(encoding="utf-8"))
    ovr["3"] = {str(k): v for k, v in sorted(CH3.items(), key=lambda x: int(x[0]))}
    OVR_PATH.write_text(
        json.dumps(ovr, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote explanation_overrides.json key '3' ({len(CH3)} items)")

    ch = json.loads(CH_PATH.read_text(encoding="utf-8"))
    fixed = apply_question_fixes(ch)

    for q in ch["questions"]:
        qid = str(q["id"])
        if qid not in CH3:
            raise SystemExit(f"missing override for question {qid}")
        ans = format_answer(q["answer"])
        q["explanation"] = f"正解: {ans}\n\n{CH3[qid]}"
        if q["id"] in ANS_IMAGE_IDS:
            q["explanationImage"] = f"images/figures/ch03_q{q['id']:02d}_ans.png"
        elif "explanationImage" in q:
            # Drop stale ans image if no longer in set
            del q["explanationImage"]

    CH_PATH.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"updated chapter03.json ({len(ch['questions'])} questions)")
    print(f"question fixes applied to: {fixed}")
    return fixed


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
        if "炉は" in exp or "甲v4" in exp or "TC明P" in exp or "ケープル" in exp:
            bad.append(q["id"])
        if not exp.startswith("正解:"):
            bad.append(q["id"])
    if bad:
        raise SystemExit(f"quality flags on: {sorted(set(bad))}")
    missing_img = [
        q["id"]
        for q in ch["questions"]
        if q["id"] in ANS_IMAGE_IDS
        and not (ROOT / q.get("explanationImage", "")).exists()
    ]
    if missing_img:
        raise SystemExit(f"missing explanationImage files for: {missing_img}")
    # preserve question figures
    for qid in (8, 11, 19, 36, 39, 43, 44):
        q = next(x for x in ch["questions"] if x["id"] == qid)
        img = q.get("image")
        if not img or not (ROOT / img).exists():
            raise SystemExit(f"missing question figure for Q{qid}: {img}")
    print("quality OK")


if __name__ == "__main__":
    main()
