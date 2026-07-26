# -*- coding: utf-8 -*-
"""Apply Chapter 4 explanation overrides into chapter04.json and explanation_overrides.json.

Also crops answer-page figures into images/figures/ and updates figure_crops.json
keys matching 4-* (preserving other chapters' keys; keeps 4-32 / 4-35 question crops).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ch4_explanations_data import (  # noqa: E402
    ANS_CROPS,
    ANS_IMAGE_IDS,
    CH4,
    QUESTION_CROPS_KEEP,
    QUESTION_FIXES,
)

DATA = ROOT / "data"
CH_PATH = DATA / "chapter04.json"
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

    # Remove previous ans-only keys for ch4, keep question crops like 4-32 / 4-35
    for key in list(crops.keys()):
        if key.startswith("4-") and key.endswith("-ans"):
            del crops[key]

    # Ensure question crops remain / are restored
    for key, meta in QUESTION_CROPS_KEEP.items():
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
            "source": meta["source"],
        }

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
    print(f"updated {CROPS_PATH.name} ({len(ANS_CROPS)} ans keys + {len(QUESTION_CROPS_KEEP)} q keys)")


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
    if len(CH4) != 44:
        raise SystemExit(f"expected 44 overrides, got {len(CH4)}")

    ovr = json.loads(OVR_PATH.read_text(encoding="utf-8"))
    ovr["4"] = {str(k): v for k, v in sorted(CH4.items(), key=lambda x: int(x[0]))}
    OVR_PATH.write_text(
        json.dumps(ovr, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote explanation_overrides.json key '4' ({len(CH4)} items)")

    ch = json.loads(CH_PATH.read_text(encoding="utf-8"))
    fixed = apply_question_fixes(ch)

    for q in ch["questions"]:
        qid = str(q["id"])
        if qid not in CH4:
            raise SystemExit(f"missing override for question {qid}")
        ans = format_answer(q["answer"])
        q["explanation"] = f"正解: {ans}\n\n{CH4[qid]}"
        if q["id"] in ANS_IMAGE_IDS:
            q["explanationImage"] = f"images/figures/ch04_q{q['id']:02d}_ans.png"
        elif "explanationImage" in q:
            del q["explanationImage"]

        # Keep existing question images for 32/35
        if q["id"] in (32, 35):
            q["image"] = f"images/figures/ch04_q{q['id']:02d}.png"

    CH_PATH.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"updated chapter04.json ({len(ch['questions'])} questions)")
    print(f"question fixes applied to: {fixed}")
    return fixed


def main() -> None:
    crop_figures()
    apply_explanations()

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

    for qid in (32, 35):
        q = next(x for x in ch["questions"] if x["id"] == qid)
        img = q.get("image")
        if not img or not (ROOT / img).exists():
            raise SystemExit(f"missing question figure for Q{qid}: {img}")

    # preserve other override chapters
    ovr = json.loads(OVR_PATH.read_text(encoding="utf-8"))
    for k in ("1", "2", "3", "12", "15"):
        if k not in ovr:
            raise SystemExit(f"lost override chapter key {k}")

    print("quality OK")


if __name__ == "__main__":
    main()
