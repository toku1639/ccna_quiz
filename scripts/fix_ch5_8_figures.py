"""Recrop chapters 5–8 figures from question/answer pages and sync JSON."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parents[1]
FIG = BASE / "images" / "figures"
DATA = BASE / "data"
BOOK = BASE / "book_images"

# box = [left, top, right, bottom] on 2532×1170 spreads
FINAL = {
    # --- Ch5 ---
    "5-9": {
        "page": "107",
        "box": [1410, 155, 2000, 405],
        "file": "images/figures/ch05_q09.png",
        "note": "SW1-3 triangle topology (blank) from question page",
    },
    "5-9-ans": {
        "page": "116",
        "box": [545, 490, 1175, 875],
        "file": "images/figures/ch05_q09_ans.png",
        "note": "Designated-port selection with RP/DP labels from answer page",
    },
    "5-10": {
        "page": "107",
        "box": [1415, 700, 1995, 1010],
        "file": "images/figures/ch05_q10.png",
        "note": "4-switch topology + Bridge ID table from question page",
    },
    "5-10-ans": {
        "page": "117",
        "box": [1365, 210, 1995, 700],
        "file": "images/figures/ch05_q10_ans.png",
        "note": "Port roles DP/RP/NDP labeled topology from answer page",
    },
    # --- Ch6 ---
    "6-10": {
        "page": "130",
        "box": [590, 175, 1185, 895],
        "file": "images/figures/ch06_q10.png",
        "note": "show etherchannel + show interfaces fa0/1-2 from question page",
    },
    "6-10-ans": {
        "page": "134",
        "box": [545, 390, 1180, 700],
        "file": "images/figures/ch06_q10_ans.png",
        "note": "Annotated show etherchannel output from answer page",
    },
    "6-12": {
        "page": "131",
        "box": [555, 135, 1185, 450],
        "file": "images/figures/ch06_q12.png",
        "note": "show lacp neighbor (blank) from question page (file 131)",
    },
    "6-12-ans": {
        "page": "135",
        "box": [545, 155, 1180, 555],
        "file": "images/figures/ch06_q12_ans.png",
        "note": "Annotated show lacp neighbor (P=passive) from answer page",
    },
    # --- Ch7 ---
    "7-5": {
        "page": "136",
        "box": [1405, 485, 2000, 680],
        "file": "images/figures/ch07_q05.png",
        "note": "HSRP dual-router topology from question page",
    },
    "7-13": {
        "page": "138",
        "box": [640, 140, 1185, 275],
        "file": "images/figures/ch07_q13.png",
        "note": "show standby brief from question page",
    },
    "7-13-ans": {
        "page": "143",
        "box": [545, 600, 1185, 980],
        "file": "images/figures/ch07_q13_ans.png",
        "note": "show standby brief with numbered column legend from answer page",
    },
    "7-16": {
        "page": "139",
        "box": [635, 130, 1185, 505],
        "file": "images/figures/ch07_q16.png",
        "note": "show standby detailed from question page",
    },
    "7-16-ans": {
        "page": "144",
        "box": [545, 620, 1185, 1120],
        "file": "images/figures/ch07_q16_ans.png",
        "note": "Annotated show standby output from answer page",
    },
    "7-20": {
        "page": "139",
        "box": [1415, 590, 1985, 880],
        "file": "images/figures/ch07_q20.png",
        "note": "show vrrp from question page",
    },
    "7-20-ans": {
        "page": "145",
        "box": [1365, 155, 2000, 505],
        "file": "images/figures/ch07_q20_ans.png",
        "note": "Annotated show vrrp output from answer page",
    },
    # --- Ch8 ---
    "8-24": {
        "page": "152",
        "box": [1340, 95, 2000, 650],
        "file": "images/figures/ch08_q24.png",
        "note": "RT1 show ip route from question page (was wrongly cropped from p148)",
    },
    "8-24-ans": {
        "page": "164",
        "box": [545, 175, 1185, 700],
        "file": "images/figures/ch08_q24_ans.png",
        "note": "Annotated routing table (fields 1-12) from answer page",
    },
}

# Per-chapter question IDs
Q_IMAGE = {
    5: {9, 10},
    6: {10, 12},
    7: {5, 13, 16, 20},
    8: {24},
}
ANS_IMAGE = {
    5: {9, 10},
    6: {10, 12},
    7: {13, 16, 20},
    8: {24},
}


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
    for key, meta in FINAL.items():
        crops[key] = {
            "box": meta["box"],
            "file": meta["file"],
            "image": meta["file"],
            "note": meta["note"],
            "page": meta["page"],
            "source": f"book_images/{meta['page']}.png",
        }
    crops_path.write_text(
        json.dumps(crops, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("updated figure_crops.json")

    fmap_path = DATA / "figure_map.json"
    fmap = json.loads(fmap_path.read_text(encoding="utf-8")) if fmap_path.exists() else {}
    for key, meta in FINAL.items():
        base_key = key.replace("-ans", "")
        entry = fmap.get(base_key, {})
        if key.endswith("-ans"):
            entry["explanationImage"] = meta["file"]
            entry["answer_page"] = meta["page"]
        else:
            entry["cropped"] = meta["file"]
            entry["image"] = f"book_images/{meta['page']}.png"
            entry["page"] = meta["page"]
            entry["source"] = "manual-crop"
        fmap[base_key] = entry
    fmap_path.write_text(
        json.dumps(fmap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("updated figure_map.json")

    for ch in (5, 6, 7, 8):
        ch_path = DATA / f"chapter{ch:02d}.json"
        doc = json.loads(ch_path.read_text(encoding="utf-8"))
        q_ids = Q_IMAGE[ch]
        a_ids = ANS_IMAGE[ch]
        for q in doc["questions"]:
            qid = q["id"]
            if qid in q_ids:
                q["image"] = f"images/figures/ch{ch:02d}_q{qid:02d}.png"
                q["imageNote"] = None
            elif "image" in q and isinstance(q["image"], str) and q["image"].startswith(
                f"images/figures/ch{ch:02d}_"
            ):
                # leave unrelated images alone; only clear if it was one of our keys removed
                pass

            if qid in a_ids:
                q["explanationImage"] = f"images/figures/ch{ch:02d}_q{qid:02d}_ans.png"
            elif q.get("explanationImage", "").startswith(f"images/figures/ch{ch:02d}_"):
                # keep if present for other reasons; only pop ours when not in set
                pass

            for key in ("image", "explanationImage"):
                path = q.get(key)
                if path and not (BASE / path).exists():
                    print(f"WARN missing {ch}-{qid} {key}={path}")

        # Explicitly set/clear for known IDs
        for q in doc["questions"]:
            qid = q["id"]
            if qid in q_ids:
                q["image"] = f"images/figures/ch{ch:02d}_q{qid:02d}.png"
                q["imageNote"] = None
            if qid in a_ids:
                q["explanationImage"] = f"images/figures/ch{ch:02d}_q{qid:02d}_ans.png"
            elif qid in Q_IMAGE[ch] | ANS_IMAGE.get(ch, set()):
                pass
            # Remove explanationImage only for our managed qids that shouldn't have one
            if qid in q_ids and qid not in a_ids:
                q.pop("explanationImage", None)

        # Ch7 Q5: question image only (no matching annotated topology ans)
        if ch == 7:
            for q in doc["questions"]:
                if q["id"] == 5:
                    q.pop("explanationImage", None)

        ch_path.write_text(
            json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(f"updated chapter{ch:02d}.json")

    # Verify all FINAL paths exist
    missing = []
    for meta in FINAL.values():
        p = BASE / meta["file"]
        if not p.exists():
            missing.append(meta["file"])
    if missing:
        raise SystemExit(f"missing files: {missing}")
    print("all figure paths OK", len(FINAL))


if __name__ == "__main__":
    main()
