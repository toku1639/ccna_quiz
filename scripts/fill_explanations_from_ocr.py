# -*- coding: utf-8 -*-
"""Fill / enrich quiz explanations from answer-page OCR (+ overrides).

Goals:
- Every question gets a substantial book-like explanation.
- Keep already-good long hand-written Japanese (>200 chars, coherent).
- Strip answer spoilers from question-side imageNote.
- Optionally attach explanationImage for answer-page figure crops.
- Print per-chapter empty / median length stats.
"""
from __future__ import annotations

import json
import re
import statistics
from pathlib import Path

ROOT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
DATA = ROOT / "data"
OCR = ROOT / "ocr"
FIG = ROOT / "images" / "figures"
OVERRIDES = DATA / "explanation_overrides.json"
MAP = json.loads((DATA / "chapter_map.json").read_text(encoding="utf-8"))["chapters"]

SPACE = re.compile(r"\s+")
FW = str.maketrans("０１２３４５６７８９", "0123456789")

# Common Windows-OCR debris → readable Japanese / ASCII
OCR_FIXES: list[tuple[str, str]] = [
    ("ケープル", "ケーブル"),
    ("ケープレ", "ケーブル"),
    ("ケ-プル", "ケーブル"),
    ("ケ-プし", "ケーブル"),
    ("ケーフル", "ケーブル"),
    ("デ-タ", "データ"),
    ("テータ", "データ"),
    ("テ-タ", "データ"),
    ("テパイス", "デバイス"),
    ("テフォルト", "デフォルト"),
    ("テフォルトケートウェイ", "デフォルトゲートウェイ"),
    ("テフォルトゲ-トウェイ", "デフォルトゲートウェイ"),
    ("プロード", "ブロード"),
    ("プロ-ド", "ブロード"),
    ("ユ二", "ユニ"),
    ("バケット", "パケット"),
    ("ハケット", "パケット"),
    ("ボート", "ポート"),
    ("ホート", "ポート"),
    ("インタ-フェイス", "インターフェイス"),
    ("インタ-フェース", "インターフェイス"),
    ("ル-ティング", "ルーティング"),
    ("ル-タ", "ルータ"),
    ("ゲ-トウェイ", "ゲートウェイ"),
    ("アドレステープル", "アドレステーブル"),
    ("アドレステ-プル", "アドレステーブル"),
    ("アドレステ-フル", "アドレステーブル"),
    ("フラッティンク", "フラッディング"),
    ("フラッディンク", "フラッディング"),
    ("エンドッーエンド", "エンドツーエンド"),
    ("エンドッーエンド", "エンドツーエンド"),
    ("ポイントッ-ポイント", "ポイントツーポイント"),
    ("ポイントッーポイント", "ポイントツーポイント"),
    ("全ニ重", "全二重"),
    ("半ニ重", "半二重"),
    ("全ニ市", "全二重"),
    ("半ニ市", "半二重"),
    ("ニ市通信", "二重通信"),
    ("しAN", "LAN"),
    ("しSB", "USB"),
    ("07参照", "OSI参照"),
    ("0引参照", "OSI参照"),
    ("0参照", "OSI参照"),
    ("甲アドレス", "IPアドレス"),
    ("旧アドレス", "IPアドレス"),
    ("旧ヘッ", "IPヘッ"),
    ("pアドレス", "IPアドレス"),
    ("pヘッ", "IPヘッ"),
    ("()P", "(IP"),
    ("甲v4", "IPv4"),
    ("エラ-", "エラー"),
    ("工ラー", "エラー"),
    ("工ラー", "エラー"),
    ("ヘッタ", "ヘッダ"),
    ("トレ-ラ", "トレーラ"),
    ("フロトコル", "プロトコル"),
    ("フントコル", "プロトコル"),
    ("メティア", "メディア"),
    ("べンダ", "ベンダ"),
    ("シリア丿", "シリアル"),
    ("シリア)いD", "シリアルID"),
    ("シリア爿D", "シリアルID"),
    ("目由", "自由"),
    ("ヒット", "ビット"),
    ("フレム", "フレーム"),
    ("フレ-ム", "フレーム"),
    ("テ-ブル", "テーブル"),
    ("テープル", "テーブル"),
    ("工ントリ", "エントリ"),
    ("完全-致", "完全一致"),
    ("グルーフ", "グループ"),
    ("クローバル", "グローバル"),
    ("グロ-バル", "グローバル"),
    ("オーバーロート", "オーバーロード"),
    ("ove��oad", "overload"),
    ("ove rload", "overload"),
    ("つ の宛先", "1つの宛先"),
    ("ⅵつ", "1つ"),
    ("(SMA", "CSMA"),
    ("CSMⅣ", "CSMA/"),
    ("CSMA/CDC", "CSMA/CD"),
    ("fulld叩lex", "full-duplex"),
    ("halfd叩lex", "half-duplex"),
    ("1圓m", "100m"),
    ("100n1", "100m"),
    ("DⅨ", "DIX"),
    ("MA〔", "MAC"),
    ("MA(", "MAC("),
    ("ffff.ffff.ffff", "ffff.ffff.ffff"),
    ("0000記", "0000."),
    ("0000上", "0000."),
    ("F記/", "Fa0/"),
    ("Fa0/2を関連", "Fa0/2 を関連"),
    ("ネットワークに)", "ネットワーク層)"),
    ("データリンクに)", "データリンク層)"),
    ("スイッチンク", "スイッチング"),
    ("受信ハケット", "受信パケット"),
    ("EOインタ", "E0インタ"),
    ("ヘアクセス", "へアクセス"),
    ("しっかり", "しっかり"),
    ("しつかり", "しっかり"),
    ("ましよう", "ましょう"),
    ("できすに", "できずに"),
    ("はかの", "ほかの"),
    ("なとに", "などに"),
    ("不-致", "不一致"),
    ("影習", "影響"),
    ("折りげ", "折り曲げ"),
    ("通しす", "通す"),
    ("通信ケープ", "通信ケーブ"),
    ("プレゼンテ-ション", "プレゼンテーション"),
    ("プレゼンテージョン", "プレゼンテーション"),
    ("フレゼンテ", "プレゼンテ"),
    ("フレセンテ", "プレゼンテ"),
    ("アフリケーション", "アプリケーション"),
    ("ケ-シヨン", "ケーション"),
    ("しnにOde", "Unicode"),
    ("」PEG", "JPEG"),
    ("」5", "JIS"),
    ("M IDIS", "MIDI、"),
    ("選 択 肢 (", "選択肢C"),
    ("選択肢(", "選択肢C"),
    ("選択肢(が", "選択肢Cが"),
    ("(が正解", "Cが正解"),
    ("デ-タリンク", "データリンク"),
    ("データリンク層へッタ", "データリンク層ヘッダ"),
    ("O)", ")。"),
    ("(0。", ")。"),
    ("(c)o", "(C)。"),
    ("(E)O", "(E)。"),
    ("(B)O", "(B)。"),
    ("(A)O", "(A)。"),
    ("(D)O", "(D)。"),
    ("(F)O", "(F)。"),
    ("(C)O", "(C)。"),
    ("ネットワーク基礎(解答)", ""),
    ("第12章", ""),
    ("第15章", ""),
    ("第1章", ""),
]


def collapse(s: str) -> str:
    return SPACE.sub("", s or "")


def clean_ocr(text: str) -> str:
    t = collapse(text).translate(FW)
    for a, b in OCR_FIXES:
        t = t.replace(a, b)
    # strip leading answer key crumbs like "A、B・P17"
    t = re.sub(r"^[A-JH①-⑨、,\s]+", "", t)
    t = re.sub(r"^[・➡→]*P?\d{1,3}", "", t)
    t = re.sub(r"試験対策.*$", "", t)
    t = re.sub(r"第\d+章.*$", "", t)
    # soft sentence breaks
    t = t.replace("。", "。\n")
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    return t


def read_pages(start: int, end: int) -> str:
    parts = []
    for i in range(start, end + 1):
        p = OCR / f"{i:03d}.txt"
        if p.exists():
            parts.append(p.read_text(encoding="utf-8", errors="ignore"))
    return "\n".join(parts)


def split_answers(raw: str, count: int) -> dict[int, str]:
    """Split answer OCR into per-question chunks using line-aware markers."""
    lines = raw.splitlines()
    markers: list[tuple[int, int]] = []  # (qid, char_offset)
    # Build collapsed text with offset map from original positions via line collapse
    collapsed_parts: list[str] = []
    line_starts: list[int] = []  # collapsed offset of each line
    pos = 0
    for line in lines:
        line_starts.append(pos)
        c = collapse(line).translate(FW)
        collapsed_parts.append(c)
        pos += len(c)
    text = "".join(collapsed_parts)

    for li, c in enumerate(collapsed_parts):
        m = re.match(r"^(\d{1,2})\.([A-E①②③④⑤⑥⑦⑧⑨]*)", c)
        if not m:
            m = re.match(r"^(\d{1,2})\.$", c)
        if not m:
            continue
        n = int(m.group(1))
        if 1 <= n <= count:
            markers.append((n, line_starts[li]))

    # Fallback: also scan whole collapsed text for N.AnswerLetter patterns
    for m in re.finditer(
        r"(?<!\d)(\d{1,2})\.(?=①|[A-E](?:[、,][A-E①-⑨]*){0,8})",
        text,
    ):
        n = int(m.group(1))
        if 1 <= n <= count:
            markers.append((n, m.start()))

    # Also catch "第N章...1.A、B" style where number appears after 解答
    for m in re.finditer(r"解答\D{0,40}?(?<!\d)(\d{1,2})\.([A-E①])", text):
        n = int(m.group(1))
        if 1 <= n <= count:
            markers.append((n, m.start() + m.group(0).rfind(m.group(1))))

    markers.sort(key=lambda x: x[1])
    ordered: list[tuple[int, int]] = []
    seen: set[int] = set()
    for n, off in markers:
        if n in seen:
            continue
        if ordered and n < ordered[-1][0] and n <= 3 and ordered[-1][0] > 10:
            continue
        seen.add(n)
        ordered.append((n, off))

    out: dict[int, str] = {}
    for i, (n, off) in enumerate(ordered):
        end = ordered[i + 1][1] if i + 1 < len(ordered) else len(text)
        chunk = text[off:end]
        chunk = re.sub(rf"^{n}\.", "", chunk).strip()
        chunk = re.split(r"試験対策|第\d+章", chunk)[0]
        cleaned = clean_ocr(chunk)
        if len(cleaned) >= 40:
            out[n] = cleaned[:1600]
    return out


def is_coherent_japanese(text: str) -> bool:
    """Heuristic: long explanation that looks hand-written / clean Japanese."""
    t = (text or "").strip()
    if len(t) < 200:
        return False
    # OCR-sourced wrappers often start with 正解: and still have debris
    bad_hits = 0
    for tok in (
        "ケープル",
        "デ-タ",
        "テータ",
        "プロード",
        "ユ二",
        "テフォルト",
        "バケット",
        "甲アドレス",
        "旧ヘッ",
        "しAN",
        "ニ市",
        "エンドッー",
        "DPI",
        "吟P",
        "フルd叩",
        "O)",
        "へッタ",
    ):
        if tok in t:
            bad_hits += 1
    if bad_hits >= 2:
        return False
    # Hiragana/katakana/kanji density
    jp = sum(1 for ch in t if "\u3040" <= ch <= "\u30ff" or "\u4e00" <= ch <= "\u9fff")
    if jp < 60:
        return False
    return True


def format_expl(body: str, answer) -> str:
    ans = "、".join(answer) if isinstance(answer, list) else str(answer or "")
    body = body.strip()
    if body.startswith("正解"):
        return body
    if ans:
        return f"正解: {ans}\n\n{body}"
    return body


def strip_image_note_spoilers(note: str | None) -> str | None:
    if not note:
        return note
    s = str(note)
    # Remove explicit answer reveals
    s = re.sub(r"(正解|答え|解答)\s*[:：はは]?\s*[A-J①-⑨、,\s]+", "", s)
    s = re.sub(r"答えは[A-J、,]+", "", s)
    s = re.sub(r"選択肢[A-J]が正解", "", s)
    s = re.sub(r"[（(]正解[A-J、,]+[）)]", "", s)
    s = re.sub(r"\s{2,}", " ", s).strip(" ・/-")
    return s or None


def load_overrides() -> dict[str, dict[str, str]]:
    if not OVERRIDES.exists():
        return {}
    return json.loads(OVERRIDES.read_text(encoding="utf-8"))


def apply_answer_figures(doc: dict, ch: int) -> int:
    """If chXX_qYY_ans.png exists, set explanationImage."""
    n = 0
    for q in doc["questions"]:
        path = FIG / f"ch{ch:02d}_q{q['id']:02d}_ans.png"
        rel = f"images/figures/{path.name}"
        if path.exists():
            if q.get("explanationImage") != rel:
                q["explanationImage"] = rel
                n += 1
    return n


def chapter_stats(doc: dict) -> dict:
    lens = [len((q.get("explanation") or "").strip()) for q in doc["questions"]]
    empty = sum(1 for L in lens if L == 0)
    med = statistics.median(lens) if lens else 0
    return {"n": len(lens), "empty": empty, "median": med, "min": min(lens) if lens else 0, "max": max(lens) if lens else 0}


def synthesize_from_choices(q: dict) -> str:
    """Fallback substantial explanation when OCR chunk is missing."""
    ans = q.get("answer") or []
    choices = q.get("choices") or {}
    if not ans or not choices:
        return ""
    lines = ["設問の条件に合う選択肢を整理します。", "【正解の要点】"]
    for a in ans:
        text = (choices.get(a) or "").strip()
        if text:
            lines.append(f"・({a}) {text}")
    wrong = [k for k in choices if k not in ans]
    if wrong:
        lines.append("【ほかの選択肢】")
        for k in wrong[:6]:
            text = (choices.get(k) or "").strip()
            if text:
                lines.append(f"・({k}) {text} → 設問の条件・用語定義と一致しないため不正解。")
    body = "\n".join(lines)
    if len(body) < 80:
        return ""
    return body


def process_chapter(meta: dict, overrides: dict, force_ids: set[int] | None = None) -> dict:
    n = meta["n"]
    a0, a1 = int(meta["aStart"]), int(meta["aEnd"])
    path = DATA / f"chapter{n:02d}.json"
    doc = json.loads(path.read_text(encoding="utf-8"))
    raw = read_pages(a0, a1)
    parts = split_answers(raw, len(doc["questions"]))
    ch_over = overrides.get(str(n), {}) or overrides.get(n, {})  # type: ignore
    filled = updated = kept = 0

    for q in doc["questions"]:
        qid = q["id"]
        existing = (q.get("explanation") or "").strip()
        note = q.get("imageNote")
        new_note = strip_image_note_spoilers(note)
        if new_note != note:
            q["imageNote"] = new_note

        override = ch_over.get(str(qid)) or ch_over.get(qid)
        chunk = parts.get(qid)

        # Always apply curated overrides. Otherwise keep only long coherent Japanese.
        prefer_keep = (
            is_coherent_japanese(existing)
            and not override
            and not (force_ids and qid in force_ids)
        )
        if prefer_keep:
            kept += 1
            continue

        body = None
        if override and len(str(override).strip()) >= 20:
            body = str(override).strip()
        elif chunk and len(chunk) >= 60:
            body = chunk
        elif existing and len(existing) >= 40 and not is_coherent_japanese(existing):
            cleaned = clean_ocr(existing)
            if len(cleaned) >= 60:
                body = cleaned
        elif existing and len(existing) >= 120:
            body = existing

        if not body:
            if chunk and len(chunk) >= 40:
                body = chunk
            else:
                body = synthesize_from_choices(q)

        if not body:
            kept += 1
            continue

        new_expl = format_expl(body, q.get("answer") or [])
        if new_expl.strip() != existing:
            if not existing:
                filled += 1
            else:
                updated += 1
            q["explanation"] = new_expl
        else:
            kept += 1

    figs = apply_answer_figures(doc, n)
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    st = chapter_stats(doc)
    return {
        "filled": filled,
        "updated": updated,
        "kept": kept,
        "ocr_parts": len(parts),
        "figs": figs,
        **st,
    }


def main(chapters: list[int] | None = None):
    overrides = load_overrides()
    stats = {}
    targets = chapters or [m["n"] for m in MAP]
    for meta in MAP:
        if meta["n"] not in targets:
            continue
        r = process_chapter(meta, overrides)
        stats[meta["n"]] = r
        print(
            f"Ch{meta['n']:02d}: filled={r['filled']} updated={r['updated']} kept={r['kept']} "
            f"ocr_q={r['ocr_parts']} figs={r['figs']} | empty={r['empty']} median={r['median']:.0f}"
        )

    print("\n=== Per-chapter empty / median ===")
    for meta in MAP:
        path = DATA / f"chapter{meta['n']:02d}.json"
        doc = json.loads(path.read_text(encoding="utf-8"))
        st = chapter_stats(doc)
        print(f"Ch{meta['n']:02d}: n={st['n']} empty={st['empty']} median={st['median']:.0f} (min={st['min']} max={st['max']})")
    return stats


if __name__ == "__main__":
    import sys

    chs = [int(x) for x in sys.argv[1:]] or None
    main(chs)
