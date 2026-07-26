# -*- coding: utf-8 -*-
"""Apply Chapter 9 explanation overrides into chapter09.json and explanation_overrides.json.

Rebuilds questions to match book pages 170–181 (44 items), crops answer/question
figures into images/figures/, and updates figure_crops.json keys matching 9-* only.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ch9_explanations_data import (  # noqa: E402
    ANS_CROPS,
    ANS_IMAGE_IDS,
    CH9,
    QUESTION_CROPS,
    QUESTION_IMAGE_IDS,
    QUESTIONS,
)

DATA = ROOT / "data"
CH_PATH = DATA / "chapter09.json"
OVR_PATH = DATA / "explanation_overrides.json"
CROPS_PATH = DATA / "figure_crops.json"


def format_answer(answer: list[str]) -> str:
    return "、".join(answer)


def open_page(pg: str) -> Image.Image:
    for ext in (".png", ".jpeg", ".jpg"):
        path = ROOT / "book_images" / f"{pg}{ext}"
        if path.exists():
            return Image.open(path).convert("RGB")
    raise FileNotFoundError(f"book page {pg} not found")


def crop_figures() -> None:
    pages: dict[str, Image.Image] = {}

    def get(pg: str) -> Image.Image:
        if pg not in pages:
            pages[pg] = open_page(pg)
        return pages[pg]

    crops = json.loads(CROPS_PATH.read_text(encoding="utf-8"))

    for key in list(crops.keys()):
        if key.startswith("9-"):
            del crops[key]

    for key, meta in QUESTION_CROPS.items():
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
        src_ext = (
            ".jpeg"
            if not (ROOT / "book_images" / f"{meta['page']}.png").exists()
            else ".png"
        )
        crops[key] = {
            "box": list(box),
            "file": meta["file"],
            "image": meta["file"],
            "note": meta["note"],
            "page": meta["page"],
            "source": f"book_images/{meta['page']}{src_ext}",
        }

    CROPS_PATH.write_text(
        json.dumps(crops, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"updated {CROPS_PATH.name} "
        f"({len(ANS_CROPS)} ans keys + {len(QUESTION_CROPS)} q keys)"
    )


def build_chapter() -> dict:
    if len(CH9) != 44:
        raise SystemExit(f"expected 44 overrides, got {len(CH9)}")
    if len(QUESTIONS) != 44:
        raise SystemExit(f"expected 44 questions, got {len(QUESTIONS)}")

    questions = []
    for base in QUESTIONS:
        q = dict(base)
        qid = str(q["id"])
        if qid not in CH9:
            raise SystemExit(f"missing override for question {qid}")
        ans = format_answer(q["answer"])
        q["explanation"] = f"正解: {ans}\n\n{CH9[qid]}"
        if q["id"] in ANS_IMAGE_IDS:
            q["explanationImage"] = f"images/figures/ch09_q{q['id']:02d}_ans.png"
        if q["id"] in QUESTION_IMAGE_IDS:
            q["image"] = f"images/figures/ch09_q{q['id']:02d}.png"
        questions.append(q)

    return {
        "chapter": 9,
        "title": "OSPF",
        "topics": [
            "ディスタンスベクターとリンクステート",
            "OSPFの動作とネイバー",
            "DR/BDRとネットワークタイプ",
            "メトリックと設定",
            "OSPFv3",
        ],
        "questions": questions,
    }


def apply_explanations() -> None:
    ovr = json.loads(OVR_PATH.read_text(encoding="utf-8"))
    ovr["9"] = {str(k): v for k, v in sorted(CH9.items(), key=lambda x: int(x[0]))}
    OVR_PATH.write_text(
        json.dumps(ovr, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote explanation_overrides.json key '9' ({len(CH9)} items)")

    ch = build_chapter()
    CH_PATH.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"updated chapter09.json ({len(ch['questions'])} questions)")


def main() -> None:
    crop_figures()
    apply_explanations()

    ch = json.loads(CH_PATH.read_text(encoding="utf-8"))
    bad: list[int] = []
    for q in ch["questions"]:
        exp = q.get("explanation", "")
        if "設問の条件に合う" in exp or "設問の条件・用語" in exp:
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

    for qid in QUESTION_IMAGE_IDS:
        q = next(x for x in ch["questions"] if x["id"] == qid)
        img = q.get("image")
        if not img or not (ROOT / img).exists():
            raise SystemExit(f"missing question figure for Q{qid}: {img}")

    ovr = json.loads(OVR_PATH.read_text(encoding="utf-8"))
    for k in ("1", "2", "3", "4", "5", "6", "7", "8"):
        if k not in ovr:
            raise SystemExit(f"lost override chapter key {k}")
    if "9" not in ovr or len(ovr["9"]) != 44:
        raise SystemExit("chapter 9 overrides missing or incomplete")

    crops = json.loads(CROPS_PATH.read_text(encoding="utf-8"))
    if "7-5" not in crops or "8-7" not in crops:
        raise SystemExit("unexpected: lost other chapter crop keys")

    print("quality OK")


if __name__ == "__main__":
    main()
