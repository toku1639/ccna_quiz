# -*- coding: utf-8 -*-
"""Map 図付き問題 to book page images via OCR + manual overrides."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
DATA = ROOT / "data"
OCR = ROOT / "ocr"
IMG = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
MAP_FILE = DATA / "chapter_map.json"
FIG_MAP_OUT = DATA / "figure_map.json"

SPACE_RE = re.compile(r"\s+")

# Verified page numbers (book scan filenames without extension)
MANUAL = {
    "1-14": "004",
    "1-26": "006",
    "1-27": "006",
    "1-29": "007",
    "2-7": "018",
    "2-14": "020",
    "2-26": "023",
    "2-28": "024",
    "3-8": "052",
    "3-11": "053",
    "4-32": "084",
    "4-35": "085",
    "5-9": "108",
    "7-5": "137",
    "8-24": "153",
    "9-4": "171",
    "9-12": "174",
    "9-14": "175",
    "9-15": "175",
    "9-16": "176",
    "9-34": "179",
    "12-2": "231",
    "12-19": "234",
    "12-20": "234",
    "12-38": "238",
    "14-3": "273",
    "14-5": "273",
    "3-36": "057",
    "3-43": "059",
    "3-44": "059",
    "9-11": "171",
}


def collapse(s: str) -> str:
    s = SPACE_RE.sub("", s or "")
    # OCR confusions
    trans = str.maketrans(
        {
            "Ⅸ": "IX",
            "ⅹ": "x",
            "〇": "0",
            "Ｏ": "O",
            "０": "0",
            "１": "1",
            "２": "2",
            "３": "3",
            "４": "4",
            "５": "5",
            "６": "6",
            "７": "7",
            "８": "8",
            "９": "9",
            "－": "-",
            "〜": "~",
            "～": "~",
        }
    )
    return s.translate(trans)


def load_map():
    return {c["n"]: c for c in json.loads(MAP_FILE.read_text(encoding="utf-8"))["chapters"]}


def page_list(start: str, end: str, pad: int = 1) -> list[str]:
    a, b = max(1, int(start) - pad), int(end) + pad
    return [f"{i:03d}" for i in range(a, b + 1)]


def read_ocr(page: str) -> str:
    p = OCR / f"{page}.txt"
    if not p.exists():
        return ""
    return collapse(p.read_text(encoding="utf-8", errors="ignore"))


def needles_for(question: str) -> list[str]:
    q = collapse(question)
    out = []
    # Keep digits; strip only parenthetical select hints
    base = re.sub(r"（[^）]*選択）", "", q)
    base = re.sub(r"（\d+つ選択）", "", base)
    m = re.search(r"図.{6,36}", base)
    if m:
        out.append(m.group(0)[:30])
    # Unique mid chunks without 図
    for frag in re.findall(r"[ぁ-んァ-ヶ一-龥A-Za-z0-9]{10,22}", base):
        if frag not in out:
            out.append(frag)
        if len(out) >= 6:
            break
    # Leading portion
    lead = re.sub(r"[①-⑳\.．\s]+", "", base)[:22]
    if lead and lead not in out:
        out.append(lead)
    return out


def find_page(question: str, pages: list[str]) -> str | None:
    texts = {p: read_ocr(p) for p in pages}
    for needle in needles_for(question):
        n = collapse(needle)
        if len(n) < 6:
            continue
        for p, text in texts.items():
            if n in text:
                return p
        # shorter
        short = n[:10]
        if len(short) >= 8:
            for p, text in texts.items():
                if short in text:
                    return p
    return None


def needs_figure(q: dict) -> bool:
    text = q.get("question") or ""
    if "図" in text:
        return True
    if re.search(r"(次の出力|出力を参照|次の表|出力と図)", text):
        return True
    return False


def clean_image_note(note: str | None) -> str | None:
    if not note:
        return None
    cleaned = re.sub(r"[①-⑳][^①-⑳]*?\([A-J](?:,[A-J])*\)", "", note)
    cleaned = re.sub(r"\s{2,}", " ", cleaned).strip(" 。.")
    if len(cleaned) < 8:
        return None
    if re.fullmatch(r"[A-J0-9,、\s①-⑳→\-/]+", cleaned):
        return None
    return cleaned


def resolve_image(page: str) -> str | None:
    if (IMG / f"{page}.png").exists():
        return f"book_images/{page}.png"
    if (IMG / f"{page}.jpeg").exists():
        return f"book_images/{page}.jpeg"
    if (IMG / f"{page}.jpg").exists():
        return f"book_images/{page}.jpg"
    return None


def ensure_junction():
    link = ROOT / "book_images"
    if link.exists():
        return
    r = subprocess.run(
        ["cmd", "/c", "mklink", "/J", str(link), str(IMG)],
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        raise SystemExit(f"junction failed: {r.stdout}\n{r.stderr}")


def main():
    ensure_junction()
    by_n = load_map()
    figure_map = {}
    stats = {"attached": 0, "missing": 0, "manual": 0, "spoiler_cleared": 0}

    for n in range(1, 17):
        path = DATA / f"chapter{n:02d}.json"
        doc = json.loads(path.read_text(encoding="utf-8"))
        meta = by_n[n]
        pages = page_list(meta["qStart"], meta["qEnd"], pad=2)
        changed = False
        for q in doc["questions"]:
            key = f"{n}-{q['id']}"
            if not needs_figure(q):
                note = q.get("imageNote")
                cleaned = clean_image_note(note) if note else None
                if note and cleaned != note:
                    q["imageNote"] = cleaned
                    stats["spoiler_cleared"] += 1
                    changed = True
                # drop stale image if any
                continue

            page = MANUAL.get(key) or find_page(q["question"], pages)
            img = resolve_image(page) if page else None
            if img:
                q["image"] = img
                figure_map[key] = {
                    "page": page,
                    "image": img,
                    "source": "manual" if key in MANUAL else "ocr",
                }
                stats["attached"] += 1
                if key in MANUAL:
                    stats["manual"] += 1
                note = q.get("imageNote")
                if note and re.search(r"\([A-J](?:,[A-J])*\)", note):
                    q["imageNote"] = None
                    stats["spoiler_cleared"] += 1
                else:
                    cleaned = clean_image_note(note)
                    if cleaned != note:
                        q["imageNote"] = cleaned
                changed = True
            else:
                figure_map[key] = {
                    "page": None,
                    "needles": needles_for(q["question"])[:3],
                    "question": (q.get("question") or "")[:70],
                }
                stats["missing"] += 1
                # keep text note as fallback but strip spoilers
                note = q.get("imageNote")
                cleaned = clean_image_note(note) if note else None
                if note and cleaned != note:
                    # For missing image, keep non-spoiler structural note if useful
                    if cleaned and not re.search(r"\([A-J]\)", note or ""):
                        q["imageNote"] = cleaned
                    elif re.search(r"\([A-J](?:,[A-J])*\)", note or ""):
                        # spoiler-only — keep structure before first ① answer
                        structural = re.split(r"[①-⑳][^①-⑳]*?\([A-J]", note)[0].strip(" 。")
                        q["imageNote"] = structural or None
                    stats["spoiler_cleared"] += 1
                    changed = True

        if changed:
            path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("updated", path.name)

    FIG_MAP_OUT.write_text(json.dumps(figure_map, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("stats", stats)


if __name__ == "__main__":
    main()
