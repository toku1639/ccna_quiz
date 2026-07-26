# -*- coding: utf-8 -*-
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "data"


def score(exp: str) -> str:
    if not exp or len(exp) < 30:
        return "empty"
    bad = 0
    if "設問の条件に合う選択肢を整理します" in exp:
        bad += 2
    if "設問の条件・用語定義と一致しないため不正解" in exp:
        bad += 2
    # \boute\b avoids false positives on legitimate "route" / "ip route"
    if re.search(r"プリッジ|ハスコスト|日GRP|テフォルト|pr。|\boute\b|炉は", exp):
        bad += 2
    # OCR mojibake markers
    if re.search(r"[ｰ′‥‥]|[ぁ-ん]{0,2}[A-Za-z]{8,}[ぁ-ん]{0,2}", exp) and "Ethernet" not in exp:
        if re.search(r"[ｰ′]", exp):
            bad += 1
    if bad >= 2:
        return "bad"
    if bad == 1:
        return "suspect"
    if len(exp) > 120 and ("です" in exp or "ます" in exp or "ため" in exp):
        return "ok"
    return "thin"


def main() -> None:
    print(f"{'Ch':<4}{'N':>4}{'ok':>5}{'thin':>6}{'sus':>5}{'bad':>5}{'empty':>7}{'img':>5}{'ok%':>6}")
    totals = {k: 0 for k in ("N", "ok", "thin", "suspect", "bad", "empty", "img")}
    for n in range(1, 17):
        data = json.loads((root / f"chapter{n:02d}.json").read_text(encoding="utf-8"))
        qs = data["questions"]
        counts = {"ok": 0, "thin": 0, "suspect": 0, "bad": 0, "empty": 0}
        img = 0
        for q in qs:
            counts[score(q.get("explanation", ""))] += 1
            if q.get("explanationImage"):
                img += 1
        total = len(qs)
        okp = 100 * counts["ok"] / total if total else 0
        print(
            f"{n:<4}{total:>4}{counts['ok']:>5}{counts['thin']:>6}"
            f"{counts['suspect']:>5}{counts['bad']:>5}{counts['empty']:>7}{img:>5}{okp:>5.0f}%"
        )
        totals["N"] += total
        for k in counts:
            totals[k] += counts[k]
        totals["img"] += img
    okp = 100 * totals["ok"] / totals["N"]
    print("-" * 48)
    print(
        f"{'ALL':<4}{totals['N']:>4}{totals['ok']:>5}{totals['thin']:>6}"
        f"{totals['suspect']:>5}{totals['bad']:>5}{totals['empty']:>7}{totals['img']:>5}{okp:>5.0f}%"
    )


if __name__ == "__main__":
    main()
