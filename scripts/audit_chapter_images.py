"""Audit which chapter questions need figure images."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]


def main() -> None:
    for n in range(2, 17):
        p = BASE / "data" / f"chapter{n:02d}.json"
        if not p.exists():
            print(f"ch{n}: MISSING")
            continue
        ch = json.loads(p.read_text(encoding="utf-8"))
        rows = []
        for q in ch["questions"]:
            qtext = q.get("question") or ""
            img = q.get("image")
            eimg = q.get("explanationImage")
            if img or eimg or ("図" in qtext):
                rows.append(
                    (
                        q["id"],
                        img or "-",
                        eimg or "-",
                        "図" in qtext,
                        qtext.replace("\n", " ")[:50],
                    )
                )
        print(f"=== ch{n} ({len(rows)} candidates / {len(ch['questions'])} q) ===")
        for qid, img, eimg, has_zu, text in rows:
            print(f"  Q{qid:02d} image={img}")
            print(f"       expl={eimg}")
            print(f"       has図={has_zu} | {text}")


if __name__ == "__main__":
    main()
