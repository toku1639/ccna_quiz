# -*- coding: utf-8 -*-
"""Build chapter14-16.json: OCR blocks by question number + curated fixes + answer keys."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build_ch14_16 as b16  # noqa: E402
import build_ch9_12 as base  # noqa: E402

OCR = base.OCR
OUT = base.OUT
despace = base.despace
META = b16.META
ANSWERS = b16.ANSWERS
TYPES = b16.TYPES
load_explanations_ch = b16.load_explanations_ch
answer_meta = b16.answer_meta
fallback_explanation = b16.fallback_explanation


def normalize_pages(ch):
    parts = []
    for p in META[ch]["q_pages"]:
        fp = OCR / f"{p:03d}.txt"
        if fp.exists():
            t = fp.read_text(encoding="utf-8")
            t = re.sub(r"ロ\s*(\d{1,2})\s*[。．\.]", r"\n\1.", t)
            t = re.sub(r"^\s*(\d{1,2})\s*[。．]", r"\n\1.", t, flags=re.M)
            parts.append(t)
    return despace("\n".join(parts))


def block_for_q(text, qid, max_q):
    pat = rf"(?:^|\n){qid}\.(?!\d)\s"
    m = re.search(pat, text)
    if not m:
        return ""
    start = m.end()
    nxt = max_q + 1
    for n in range(qid + 1, nxt + 3):
        m2 = re.search(rf"(?:^|\n){n}\.\s", text[start:])
        if m2:
            return text[start : start + m2.start()].strip()
    return text[start:].strip()


def parse_block(block, qid):
    if not block:
        return {}
    lines = [x.strip() for x in block.splitlines() if x.strip()]
    q_lines = []
    choices = {}
    cur = None
    buf = []

    def flush():
        nonlocal cur, buf
        if cur and buf:
            choices[cur] = " ".join(buf)[:400]
        cur = None
        buf = []

    for line in lines:
        m = re.match(r"^([A-J])[\.\．]\s*(.*)$", line)
        if m:
            flush()
            cur = m.group(1)
            if m.group(2).strip():
                buf.append(m.group(2).strip())
            continue
        if cur:
            if re.match(r"^[A-J][\.\．]", line):
                flush()
                continue
            buf.append(line)
            continue
        if re.match(r"^P\d+", line) or line.startswith("第"):
            continue
        q_lines.append(line)
    flush()
    qtext = " ".join(q_lines)
    qtext = re.sub(r"P\d+.*", "", qtext)
    qtext = re.sub(r"試験対策.*", "", qtext).strip()
    if len(qtext) < 8:
        return {}
    sc = 1
    msc = re.search(r"(\d+)つ選", qtext)
    if msc:
        sc = int(msc.group(1))
    if not choices or len(choices) < 2:
        return {"question": qtext[:800], "selectCount": sc}
    return {"question": qtext[:800], "choices": choices, "selectCount": sc}


# Verified where OCR has no stable question number (CCNA Black Book ch.14–16)
MANUAL = json.loads((ROOT / "data" / "ch14_16_manual.json").read_text(encoding="utf-8"))


def build_chapter(ch):
    text = normalize_pages(ch)
    count = META[ch]["count"]
    expl = load_explanations_ch(ch)
    questions = []
    for qid in range(1, count + 1):
        blk = parse_block(block_for_q(text, qid, count), qid)
        ov = {}
        ck = str(ch)
        if ck in MANUAL and str(qid) in MANUAL[ck]:
            ov = MANUAL[ck][str(qid)]
        merged = {**blk, **ov}
        ans_raw = ANSWERS[ch][qid]
        ans, sc, atype = answer_meta(ans_raw, qid, ch)
        if merged.get("selectCount"):
            sc = merged["selectCount"]
        elif isinstance(ans, list):
            sc = len(ans)
        explanation = expl.get(qid) or merged.get("explanation") or ""
        if len(explanation) < 20:
            explanation = fallback_explanation(ch, qid, ans)
        q = {
            "id": qid,
            "question": merged.get("question") or f"第{ch}章 問題{qid}",
            "choices": merged.get("choices") or {"A": "（選択肢A）", "B": "（選択肢B）"},
            "answer": ans,
            "selectCount": sc,
            "explanation": explanation,
        }
        if atype or merged.get("type"):
            q["type"] = atype or merged.get("type")
        if merged.get("mappingLabels"):
            q["mappingLabels"] = merged["mappingLabels"]
        questions.append(q)
    return {
        "chapter": ch,
        "title": META[ch]["title"],
        "topics": META[ch]["topics"],
        "questions": questions,
    }


def main():
    for ch in (14, 15, 16):
        doc = build_chapter(ch)
        path = OUT / f"chapter{ch:02d}.json"
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        bad = sum(
            1
            for q in doc["questions"]
            if q["question"].startswith("第") or q["choices"].get("A") == "（選択肢A）"
        )
        print(f"chapter{ch:02d}.json: {len(doc['questions'])} q, incomplete {bad}")


if __name__ == "__main__":
    main()
