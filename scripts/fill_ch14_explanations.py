# -*- coding: utf-8 -*-
"""Apply Chapter 14 explanation overrides into chapter14.json and explanation_overrides.json.

Rebuilds questions to match book pages 271–278L / answers 278R–293L (46 items),
crops answer/question figures into images/figures/, and updates figure_crops.json
keys matching 14-* only.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from ch14_explanations_data import (  # noqa: E402
    ANS_CROPS,
    ANS_IMAGE_IDS,
    CH14,
    QUESTION_CROPS,
    QUESTION_IMAGE_IDS,
    QUESTIONS,
)

DATA = ROOT / "data"
CH_PATH = DATA / "chapter14.json"
OVR_PATH = DATA / "explanation_overrides.json"
CROPS_PATH = DATA / "figure_crops.json"


def format_answer(q: dict) -> str:
    ans = q["answer"]
    if q.get("type") == "mapping" and q["id"] == 5:
        labels = ["①", "②", "③", "④"]
        return "、".join(f"{lab}{a}" for lab, a in zip(labels, ans))
    if q.get("type") == "ordered" and q["id"] == 17:
        return "、".join(ans)
    if q.get("type") == "mapping" and q["id"] == 23:
        labels = ["①", "②", "③", "④"]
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
        if key.startswith("14-"):
            del crops[key]

    for key, meta in {**QUESTION_CROPS, **ANS_CROPS}.items():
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
        src_ext = (
            ".jpeg"
            if not (ROOT / "book_images" / f"{meta['page']}.png").exists()
            else ".png"
        )
        entry = {
            "box": box,
            "file": meta["file"],
            "image": meta["file"],
            "note": meta["note"],
            "page": meta["page"],
            "source": meta.get("source", f"book_images/{meta['page']}{src_ext}"),
        }
        if "box2" in meta:
            entry["box2"] = list(meta["box2"])
        crops[key] = entry

    # Remove obsolete misplaced files if present
    for obsolete in (
        "images/figures/ch14_q03_ans.png",
        "images/figures/ch14_q41_ans.png",
    ):
        p = ROOT / obsolete
        if p.exists():
            p.unlink()
            print(f"removed obsolete {obsolete}")

    CROPS_PATH.write_text(
        json.dumps(crops, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"updated {CROPS_PATH.name} "
        f"({len(ANS_CROPS)} ans keys + {len(QUESTION_CROPS)} q keys)"
    )


def build_chapter() -> dict:
    if len(CH14) != 46:
        raise SystemExit(f"expected 46 overrides, got {len(CH14)}")
    if len(QUESTIONS) != 46:
        raise SystemExit(f"expected 46 questions, got {len(QUESTIONS)}")

    questions = []
    for base in QUESTIONS:
        q = dict(base)
        qid = str(q["id"])
        if qid not in CH14:
            raise SystemExit(f"missing override for question {qid}")
        ans = format_answer(q)
        q["explanation"] = f"正解: {ans}\n\n{CH14[qid]}"
        if q["id"] in ANS_IMAGE_IDS:
            q["explanationImage"] = f"images/figures/ch14_q{q['id']:02d}_ans.png"
        else:
            q.pop("explanationImage", None)
        if q["id"] in QUESTION_IMAGE_IDS:
            q["image"] = f"images/figures/ch14_q{q['id']:02d}.png"
        else:
            q.pop("image", None)
        questions.append(q)

    return {
        "chapter": 14,
        "title": "ネットワークデバイスの管理",
        "topics": [
            "デバイスの検出(CDP/LLDP)",
            "デバイスへのアクセスとsyslog",
            "デバイスのメンテナンス(NTP/ファイル管理)",
            "デバイスのモニタリング(SNMP/NetFlow/IP SLA)",
        ],
        "questions": questions,
    }


def apply_explanations() -> None:
    ovr = json.loads(OVR_PATH.read_text(encoding="utf-8"))
    ovr["14"] = {str(k): v for k, v in sorted(CH14.items(), key=lambda x: int(x[0]))}
    OVR_PATH.write_text(
        json.dumps(ovr, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote explanation_overrides.json key '14' ({len(CH14)} items)")

    ch = build_chapter()
    CH_PATH.write_text(
        json.dumps(ch, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"updated chapter14.json ({len(ch['questions'])} questions)")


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
    for k in ("1", "2", "11", "12", "13"):
        if k not in ovr:
            raise SystemExit(f"lost override chapter key {k}")
    if "14" not in ovr or len(ovr["14"]) != 46:
        raise SystemExit("chapter 14 overrides missing or incomplete")

    crops = json.loads(CROPS_PATH.read_text(encoding="utf-8"))
    if "13-6-ans" not in crops or "12-2" not in crops:
        raise SystemExit("unexpected: lost other chapter crop keys")
    if any(k.startswith("14-3-ans") or k.startswith("14-41-ans") for k in crops):
        raise SystemExit("obsolete 14-3-ans / 14-41-ans keys still present")

    print("quality OK")


if __name__ == "__main__":
    main()
