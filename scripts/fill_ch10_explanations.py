# -*- coding: utf-8 -*-
"""Apply Chapter 10 explanation overrides into chapter10.json and explanation_overrides.json.

Rebuilds questions to match book pages 199–204 / answers 205–214 (22 items),
crops answer/question figures into images/figures/, and updates figure_crops.json
keys matching 10-* only.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ch10_explanations_data import (  # noqa: E402
    ANS_CROPS,
    ANS_IMAGE_IDS,
    CH10,
    QUESTION_CROPS,
    QUESTION_IMAGE_IDS,
    QUESTIONS,
)

DATA = ROOT / "data"
CH_PATH = DATA / "chapter10.json"
OVR_PATH = DATA / "explanation_overrides.json"
CROPS_PATH = DATA / "figure_crops.json"


def format_answer(q: dict) -> str:
    ans = q["answer"]
    if q.get("type") == "mapping" and q["id"] == 8:
        labels = ["①", "②", "③"]
        return "、".join(f"{lab}{a}" for lab, a in zip(labels, ans))
    return "、".join(ans)


def open_page(pg: str) -> Image.Image:
    for ext in (".png", ".jpeg", ".jpg"):
        path = ROOT / "book_images" / f"{pg}{ext}"
        if path.exists():
            return Image.open(path).convert("RGB")
    raise FileNotFoundError(f"book page {pg} not found")


def crop_box(im: Image.Image, box: list[int]) -> Image.Image:
    w, h = im.size
    l, t, r, b = box
    l, t = max(0, l), max(0, t)
    r, b = min(w, r), min(h, b)
    return im.crop((l, t, r, b))


def stitch_boxes(im: Image.Image, box: list[int], box2: list[int]) -> Image.Image:
    top = crop_box(im, box)
    bottom = crop_box(im, box2)
    gap = 10
    out = Image.new(
        "RGB",
        (max(top.width, bottom.width), top.height + gap + bottom.height),
        (255, 255, 255),
    )
    out.paste(top, (0, 0))
    out.paste(bottom, (0, top.height + gap))
    return out


def crop_figures() -> None:
    pages: dict[str, Image.Image] = {}

    def get(pg: str) -> Image.Image:
        if pg not in pages:
            pages[pg] = open_page(pg)
        return pages[pg]

    crops = json.loads(CROPS_PATH.read_text(encoding="utf-8"))

    for key in list(crops.keys()):
        if key.startswith("10-"):
            del crops[key]

    for key, meta in QUESTION_CROPS.items():
        box = list(meta["box"])
        out = ROOT / meta["file"]
        out.parent.mkdir(parents=True, exist_ok=True)
        im = get(meta["page"])
        if "box2" in meta:
            img = stitch_boxes(im, box, list(meta["box2"]))
        else:
            img = crop_box(im, box)
        img.save(out)
        print(f"wrote {meta['file']} {img.size}")
        entry = {
            "box": box,
            "file": meta["file"],
            "image": meta["file"],
            "note": meta["note"],
            "page": meta["page"],
            "source": meta["source"],
        }
        if "box2" in meta:
            entry["box2"] = list(meta["box2"])
        crops[key] = entry

    for key, meta in ANS_CROPS.items():
        box = list(meta["box"])
        out = ROOT / meta["file"]
        out.parent.mkdir(parents=True, exist_ok=True)
        img = crop_box(get(meta["page"]), box)
        img.save(out)
        print(f"wrote {meta['file']} {img.size}")
        src_ext = (
            ".jpeg"
            if not (ROOT / "book_images" / f"{meta['page']}.png").exists()
            else ".png"
        )
        crops[key] = {
            "box": box,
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
    if len(CH10) != 22:
        raise SystemExit(f"expected 22 overrides, got {len(CH10)}")
    if len(QUESTIONS) != 22:
        raise SystemExit(f"expected 22 questions, got {len(QUESTIONS)}")

    questions = []
    for base in QUESTIONS:
        q = dict(base)
        qid = str(q["id"])
        if qid not in CH10:
            raise SystemExit(f"missing override for question {qid}")
        ans = format_answer(q)
        q["explanation"] = f"正解: {ans}\n\n{CH10[qid]}"
        if q["id"] in ANS_IMAGE_IDS:
            q["explanationImage"] = f"images/figures/ch10_q{q['id']:02d}_ans.png"
        else:
            q.pop("explanationImage", None)
        if q["id"] in QUESTION_IMAGE_IDS:
            q["image"] = f"images/figures/ch10_q{q['id']:02d}.png"
        else:
            q.pop("image", None)
        questions.append(q)

    return {
        "chapter": 10,
        "title": "IPv4アクセスリスト",
        "topics": [
            "IPv4アクセスリストの概要",
            "番号付き標準ACL",
            "番号付き拡張ACL",
            "名前付きACL",
            "ACLの検証",
        ],
        "questions": questions,
    }


def apply_explanations() -> None:
    ovr = json.loads(OVR_PATH.read_text(encoding="utf-8"))
    ovr["10"] = {str(k): v for k, v in sorted(CH10.items(), key=lambda x: int(x[0]))}
    OVR_PATH.write_text(
        json.dumps(ovr, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote explanation_overrides.json key '10' ({len(CH10)} items)")

    ch = build_chapter()
    CH_PATH.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"updated chapter10.json ({len(ch['questions'])} questions)")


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
    for k in ("1", "2", "3", "4", "5", "6", "7", "8", "9"):
        if k not in ovr:
            raise SystemExit(f"lost override chapter key {k}")
    if "10" not in ovr or len(ovr["10"]) != 22:
        raise SystemExit("chapter 10 overrides missing or incomplete")

    crops = json.loads(CROPS_PATH.read_text(encoding="utf-8"))
    if "9-4" not in crops or "8-7" not in crops:
        raise SystemExit("unexpected: lost other chapter crop keys")

    print("quality OK")


if __name__ == "__main__":
    main()
