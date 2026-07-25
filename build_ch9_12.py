# -*- coding: utf-8 -*-
"""Parse spaced OCR into question objects; merge with answer keys."""
import json
import re
from pathlib import Path

OCR = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\ocr")
OUT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data")
OVR_FILE = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\question_overrides.json")

# Verified from ccna_images + 解答 OCR
META = {
    9: {
        "title": "OSPF",
        "topics": ["OSPFの概要", "OSPFの設定と検証"],
        "q_pages": range(170, 181),
        "a_pages": range(181, 198),
        "count": 44,
        "answers": {
            1: ["A", "B", "C"],
            2: ["A", "F", "G", "I"],
            3: ["C", "D", "E"],
            4: ["0", "A,B,F,G,H,I", "A,B,C,D,E", "C,D,E", "J"],
            5: ["C", "E"],
            6: ["B", "C", "D"],
            7: ["A", "B", "E", "F", "G"],
            8: ["C"],
            9: ["B", "D", "F"],
            10: ["C"],
            11: ["B"],
            12: ["E"],
            13: ["A", "B"],
            14: ["A", "F"],
            15: ["E"],
            16: ["D", "F"],
            17: ["B"],
            18: ["C", "E", "F"],
            19: ["F", "D", "B", "A", "E", "G", "C"],
            20: ["E"],
            21: ["E"],
            22: ["B", "C"],
            23: ["A", "D"],
            24: ["D"],
            25: ["E"],
            26: ["A"],
            27: ["A"],
            28: ["E"],
            29: ["A", "B"],
            30: ["A", "B"],
            31: ["B"],
            32: ["C", "E"],
            33: ["D", "E"],
            34: ["C"],
            35: ["C"],
            36: ["B", "C"],
            37: ["A", "C", "F", "G"],
            38: ["C", "F"],
            39: ["E"],
            40: ["C"],
            41: ["D", "E"],
            42: ["A"],
            43: ["A", "C", "G"],
            44: ["C", "D", "F"],
        },
    },
    10: {
        "title": "IPv4アクセスリスト",
        "topics": [
            "IPv4アクセスリストの概要",
            "番号付き標準ACL",
            "番号付き拡張ACL",
            "名前付きACL",
            "ACLの検証",
        ],
        "q_pages": range(199, 205),
        "a_pages": range(205, 214),
        "count": 22,
        "answers": {
            1: ["A", "B"],
            2: ["D"],
            3: ["C", "E"],
            4: ["D"],
            5: ["C"],
            6: ["A"],
            7: ["B", "E"],
            8: ["E", "C", "B"],
            9: ["B"],
            10: ["D"],
            11: ["A"],
            12: ["A"],
            13: ["C"],
            14: ["B", "F"],
            15: ["B", "E"],
            16: ["A"],
            17: ["B", "C"],
            18: ["A"],
            19: ["B", "D"],
            20: ["A"],
            21: ["E", "F"],
            22: ["A"],
        },
    },
    11: {
        "title": "IPv6の実装",
        "topics": [
            "IPv6の概要",
            "IPv6アドレス",
            "IPv6の主要プロトコル",
            "IPv6アドレスの設定と検証",
            "IPv6ルーティング",
        ],
        "q_pages": range(215, 220),
        "a_pages": range(220, 230),
        "count": 29,
        "answers": {
            1: ["A", "B", "D", "G"],
            2: ["C"],
            3: ["D"],
            4: ["C"],
            5: ["A", "B", "E"],
            6: ["C"],
            7: ["C", "D", "E"],
            8: ["B", "D"],
            9: ["B", "E"],
            10: ["A", "D"],
            11: ["E"],
            12: ["D"],
            13: ["D"],
            14: ["E", "A", "C", "F", "D", "B"],
            15: ["C"],
            16: ["B"],
            17: ["A"],
            18: ["A", "E"],
            19: ["A", "C"],
            20: ["D"],
            21: ["C"],
            22: ["B", "E"],
            23: ["A"],
            24: ["C"],
            25: ["E"],
            26: ["A", "D"],
            27: ["A", "E"],
            28: ["C", "D"],
            29: ["A", "D", "E"],
        },
    },
    12: {
        "title": "インターネット接続とWAN",
        "topics": ["DHCP", "NAT", "PPP", "VPN", "WAN"],
        "q_pages": range(231, 239),
        "a_pages": range(239, 254),
        "count": 39,
        "answers": {
            1: ["A", "B"],
            2: ["C", "A", "B", "D"],
            3: ["A"],
            4: ["C"],
            5: ["A"],
            6: ["B", "E"],
            7: ["A", "B"],
            8: ["B"],
            9: ["D"],
            10: ["A", "B"],
            11: ["A", "B", "C"],
            12: ["B"],
            13: ["A"],
            14: ["C"],
            15: ["B"],
            16: ["C", "E", "F", "H", "I"],
            17: ["E"],
            18: ["E"],
            19: ["A"],
            20: ["A"],
            21: ["A"],
            22: ["A", "B", "C"],
            23: ["B", "C", "F", "G"],
            24: ["B", "C", "E", "A", "F", "D"],
            25: ["C"],
            26: ["C", "D"],
            27: ["B"],
            28: ["B", "D", "E"],
            29: ["E"],
            30: ["A", "D"],
            31: ["D"],
            32: ["B", "E", "G"],
            33: ["A", "C"],
            34: ["C"],
            35: ["A", "B", "C", "E"],
            36: ["A", "B", "E", "F"],
            37: ["A"],
            38: ["E"],
            39: ["B", "E", "F"],
        },
    },
}

# Image-verified question blocks (override OCR)
_OV_PATH = Path(__file__).resolve().parent / "data" / "ch9_12_overrides.json"
if _OV_PATH.exists():
    _loaded = json.loads(_OV_PATH.read_text(encoding="utf-8"))
    _FILE_OVERRIDES = {}
    for key, val in _loaded.items():
        ch_s, q_s = key.split("-", 1)
        _FILE_OVERRIDES[(int(ch_s), int(q_s))] = val
else:
    _FILE_OVERRIDES = {}

OVERRIDES = {
    (9, 1): {
        "question": "ディスタンスベクター型のルーティングプロトコルは次のどれですか。（3つ選択）",
        "choices": {
            "A": "RIPv1",
            "B": "RIPv2",
            "C": "IGRP",
            "D": "OSPF",
            "E": "IS-IS",
        },
        "selectCount": 3,
    },
    (9, 2): {
        "question": "OSPFの特徴として正しいものを選択してください。（4つ選択）",
        "choices": {
            "A": "コンバージェンスが高速である",
            "B": "クラスフルルーティングプロトコルである",
            "C": "最適ルートを決定するためにDUALアルゴリズムを使用している",
            "D": "自動ルート集約と手動ルート集約が可能である",
            "E": "隣接ルータにルーティングテーブルのルート情報を送信する",
            "F": "最適ルートを決定するためにコストを使用している",
            "G": "ルート情報を交換するよりも前にネイバーを検出する",
            "H": "RIPv2よりも設定が簡単である",
            "I": "階層型ルーティングを行う",
        },
        "selectCount": 4,
    },
    (9, 3): {
        "question": "大規模なOSPFネットワークにおいて階層型構造を使用するメリットを選択してください。（3つ選択）",
        "choices": {
            "A": "ルーティングループを回避することができる",
            "B": "ルータの設定の複雑さを低減することができる",
            "C": "コンバージェンス（収束）が速くなる",
            "D": "ルーティングのオーバーヘッドを削減することができる",
            "E": "不安定なネットワークによる影響を単一のエリア内に閉じ込めることができる",
        },
        "selectCount": 3,
    },
    (9, 4): {
        "question": "図のように階層化されたOSPFネットワークがあります。次の①～⑤の設問に答えてください。",
        "choices": {
            "A": "ルータA",
            "B": "ルータB",
            "C": "ルータC",
            "D": "ルータD",
            "E": "ルータE",
            "F": "ルータF",
            "G": "ルータG",
            "H": "ルータH",
            "I": "ルータI",
            "J": "ルータJ",
            "K": "ルータK",
            "0": "エリア0",
        },
        "type": "mapping",
        "selectCount": 5,
        "imageNote": "Area0: A,B,C,D,E / Area1: F,G / Area2: H,I / Area3: J / 外部AS: K",
    },
    (9, 5): {
        "question": "ABRが生成し、OSPFドメイン全体にフラッディングされるLSAは次のどれですか。（2つ選択）",
        "choices": {
            "A": "タイプ2: ネットワークLSA",
            "B": "タイプ5: AS外部LSA",
            "C": "タイプ4: ASBR集約LSA",
            "D": "タイプ1: ルータLSA",
            "E": "タイプ3: ネットワーク集約LSA",
        },
        "selectCount": 2,
    },
    (9, 6): {
        "question": "OSPFルータが持つテーブルを選択してください。（3つ選択）",
        "choices": {
            "A": "LSAテーブル",
            "B": "ネイバーテーブル",
            "C": "ルーティングテーブル",
            "D": "トポロジテーブル",
            "E": "リンクステートテーブル",
        },
        "selectCount": 3,
    },
    (10, 1): {
        "question": "アクセスリストの説明として正しいものを選択してください。（2つ選択）",
        "choices": {
            "A": "アクセスリストはトラフィックを条件によって分類することができる",
            "B": "特定のパケットフローを識別し制御することができる条件リストである",
            "C": "ネットワークの利用者が自由に作成することができる条件リストである",
            "D": "ルータへのウイルス侵入を防止するための条件リストである",
            "E": "ルータが発信するパケットをフィルタリングし、許可されたパケットのみ送信できる",
        },
        "selectCount": 2,
    },
    (10, 2): {
        "question": "標準アクセスリストが条件として設定できるのは次のどれですか。",
        "choices": {
            "A": "宛先アドレスとワイルドカードマスク",
            "B": "宛先アドレスとサブネットマスク",
            "C": "宛先アドレスとプロトコル",
            "D": "送信元アドレスとワイルドカードマスク",
            "E": "送信元アドレスとサブネットマスク",
        },
        "selectCount": 1,
    },
    (10, 3): {
        "question": "標準アクセスリストの説明として正しいものは次のどれですか。（2つ選択）",
        "choices": {
            "A": "パケットがどこへ送信されるかを条件に指定することができる",
            "B": "パケットの送信元にできるだけ近い場所に置く必要がある",
            "C": "パケットの送信元IPアドレスのみチェックすることができる",
            "D": "アクセスリストは番号によってのみ識別される",
            "E": "ワイルドカードマスクを省略することができる",
        },
        "selectCount": 2,
    },
    (10, 4): {
        "question": "拡張アクセスリストの説明として正しいものは次のどれですか。",
        "choices": {
            "A": "送信元アドレスと宛先アドレスを条件に指定できるが、プロトコルは指定できない",
            "B": "拡張アクセスリストは、パケットフィルタリングのためだけに使用される",
            "C": "拡張アクセスリストは、ワイルドカードマスクを省略することができる",
            "D": "拡張アクセスリストは、プロトコル固有のパケットをフィルタリングするために使用される",
            "E": "拡張アクセスリストは発信インターフェイスにのみ適用が可能である",
        },
        "selectCount": 1,
    },
    (10, 5): {
        "question": "拡張ACLとして有効な識別番号は次のどれですか。",
        "choices": {"A": "69", "B": "99", "C": "100", "D": "299", "E": "1099"},
        "selectCount": 1,
    },
    (10, 6): {
        "question": "アクセスリストの説明として正しいものは次のどれですか。",
        "choices": {
            "A": "ルータを通過するパケットをフィルタリング対象とする",
            "B": "アクセスリストを作成するときの番号は自由に決めることができる",
            "C": "標準ACLと拡張ACLを、1つのインターフェイスの同じ方向に適用することができる",
            "D": "アクセスリストの末尾にdenyステートメントを作成し、不要なトラフィックをフィルタリングする必要がある",
            "E": "既存のアクセスリストにステートメントを追加すると、先頭に挿入される",
        },
        "selectCount": 1,
    },
    (11, 1): {
        "question": "IPv6の特徴に該当するものを選択してください。（4つ選択）",
        "choices": {
            "A": "アドレス空間の拡張",
            "B": "ブロードキャストの廃止",
            "C": "DHCPが必須",
            "D": "自動設定",
            "E": "オプションとしてIPsecが使用可能",
            "F": "プラグアンドプレイの廃止",
            "G": "ヘッダの簡素化",
            "H": "階層構造の廃止",
        },
        "selectCount": 4,
    },
    (11, 2): {
        "question": "エンドユーザへIPv6アドレスを割り当てるエンティティは次のどれですか。",
        "choices": {
            "A": "RIR",
            "B": "IANA",
            "C": "ISP",
            "D": "IETF",
            "E": "IEEE",
        },
        "selectCount": 1,
    },
    (12, 1): {
        "question": "DHCPによって実現できるのは次のどれですか。（2つ選択）",
        "choices": {
            "A": "DHCPサーバからホストへIPアドレスを割り当てる",
            "B": "プールからIPアドレスの割り当てと更新を行う",
            "C": "DHCPサーバを使用してネットワークのパフォーマンスを監視する",
            "D": "レイヤ3デバイスの管理を容易にする",
        },
        "selectCount": 2,
    },
    (12, 2): {
        "question": "図を参照し、①～④に該当するDHCPメッセージを選択してください。",
        "choices": {
            "A": "DHCP OFFER",
            "B": "DHCP REQUEST",
            "C": "DHCP DISCOVER",
            "D": "DHCP ACK",
        },
        "type": "mapping",
        "selectCount": 4,
        "imageNote": "①DISCOVER ②OFFER ③REQUEST ④ACK",
    },
}


def despace(s):
    s = re.sub(
        r"(?<=[\u3040-\u9fff\u30a0-\u30ffA-Za-z0-9])\s+(?=[\u3040-\u9fff\u30a0-\u30ffA-Za-z0-9])",
        "",
        s,
    )
    return re.sub(r"\s+", " ", s).strip()


def load_q_text(ch):
    parts = []
    for p in META[ch]["q_pages"]:
        fp = OCR / f"{p:03d}.txt"
        if fp.exists():
            t = fp.read_text(encoding="utf-8")
            # Normalize OCR question markers
            t = re.sub(r"ロ\s*(\d{1,2})\s*[。．]", r"\n\1.", t)
            t = re.sub(r"^\s*(\d{1,2})\s*[。．]", r"\n\1.", t, flags=re.M)
            parts.append(t)
    return "\n".join(parts)


def parse_ocr_questions(text, count):
    """Line-based OCR question parse (handles 'A.' on its own line)."""
    lines = [despace(x.strip()) for x in text.splitlines()]
    parsed = {}
    qn = None
    q_lines = []
    cur_key = None
    cur_choice = []

    def flush_choice():
        nonlocal cur_key, cur_choice
        if qn and cur_key and cur_choice:
            parsed.setdefault(qn, {"question": "", "choices": {}, "selectCount": 1})
            parsed[qn]["choices"][cur_key] = " ".join(cur_choice)[:400]
        cur_key = None
        cur_choice = []

    def flush_question():
        nonlocal qn, q_lines
        if qn and qn <= count:
            parsed.setdefault(qn, {"question": "", "choices": {}, "selectCount": 1})
            qtext = " ".join(q_lines)
            qtext = re.sub(r"P\d+.*", "", qtext)
            qtext = re.sub(r"第\d+章.*", "", qtext)
            qtext = re.sub(r"(問題|解答).*", "", qtext)
            parsed[qn]["question"] = qtext.strip(" ロ・")[:800]
            msc = re.search(r"(\d+)つ選", qtext)
            if msc:
                parsed[qn]["selectCount"] = int(msc.group(1))
        q_lines = []

    for line in lines:
        if not line or re.match(r"^\d{3}$", line):
            continue
        m_num = re.match(r"^(\d{1,2})[\.\．]\s*(.*)$", line)
        if m_num and int(m_num.group(1)) <= count:
            flush_choice()
            flush_question()
            qn = int(m_num.group(1))
            rest = m_num.group(2).strip()
            if rest and not re.match(r"^[A-J][\.\．]?$", rest):
                q_lines.append(rest)
            continue
        m_ch = re.match(r"^([A-J])[\.\．]\s*(.*)$", line)
        if m_ch:
            flush_choice()
            cur_key = m_ch.group(1)
            if m_ch.group(2).strip():
                cur_choice.append(m_ch.group(2).strip())
            continue
        if cur_key:
            if re.match(r"^[A-J][\.\．]", line) or re.match(r"^\d{1,2}[\.\．]", line):
                flush_choice()
            else:
                cur_choice.append(line)
                continue
        if qn:
            if line.startswith("P") and line[1:4].isdigit():
                continue
            q_lines.append(line)
    flush_choice()
    flush_question()
    return parsed


def load_explanations(ch):
    lines = []
    for p in META[ch]["a_pages"]:
        fp = OCR / f"{p:03d}.txt"
        if fp.exists():
            lines.extend(fp.read_text(encoding="utf-8").splitlines())
    expl = {}
    qn = None
    buf = []
    for raw in lines:
        line = despace(raw.strip())
        m = re.match(r"^(\d{1,2})[\.\．]\s*$", line)
        if m:
            if qn and buf:
                body = " ".join(buf)
                body = re.sub(r"P\d+.*", "", body)
                body = re.sub(r"試験対策.*", "", body)
                if len(body) > 40:
                    expl[qn] = body[:600]
            qn = int(m.group(1))
            buf = []
            continue
        m2 = re.match(r"^(\d{1,2})[\.\．]\s*([A-J0-9、,\s①②③④⑤⑥⑦]+)\s*$", line)
        if m2:
            if qn and buf:
                body = " ".join(buf)
                if len(body) > 40:
                    expl[qn] = body[:600]
            qn = int(m2.group(1))
            buf = []
            continue
        if qn and line and not line.startswith("第") and "解答" not in line[:6]:
            if not re.match(r"^\d{3}$", line):
                buf.append(line)
    if qn and buf:
        body = " ".join(buf)
        if len(body) > 40:
            expl[qn] = body[:600]
    return expl


def answer_meta(raw, qid, ch):
    if qid == 4 and ch == 9:
        return ["0", "A,B,F,G,H,I", "A,B,C,D,E", "C,D,E", "J"], 5, "mapping"
    if qid == 19 and ch == 9:
        return raw, 7, "ordered"
    if qid == 8 and ch == 10:
        return raw, 3, "mapping"
    if qid == 2 and ch == 12:
        return raw, 4, "mapping"
    if qid == 14 and ch == 11:
        return raw, 6, "ordered"
    if qid == 24 and ch == 12:
        return raw, 6, "ordered"
    if isinstance(raw, list) and len(raw) == 1 and len(raw[0]) > 1 and "," in raw[0]:
        return raw[0].split(","), len(raw[0].split(",")), None
    if isinstance(raw, list) and any("," in str(x) for x in raw):
        flat = []
        for x in raw:
            flat.extend(str(x).split(","))
        return flat, len(flat), None
    sc = len(raw) if isinstance(raw, list) else 1
    return raw, sc, None


def build():
    file_ovr = {}
    if OVR_FILE.exists():
        raw = json.loads(OVR_FILE.read_text(encoding="utf-8"))
        for ck, qs in raw.items():
            file_ovr[int(ck)] = {int(qid): v for qid, v in qs.items()}

    for ch, meta in META.items():
        ocr_q = parse_ocr_questions(load_q_text(ch), meta["count"])
        expl = load_explanations(ch)
        questions = []
        for qid in range(1, meta["count"] + 1):
            base = dict(ocr_q.get(qid, {}))
            if (ch, qid) in OVERRIDES:
                base.update(OVERRIDES[(ch, qid)])
            if ch in file_ovr and qid in file_ovr[ch]:
                base.update(file_ovr[ch][qid])
            if (ch, qid) in _FILE_OVERRIDES:
                base.update(_FILE_OVERRIDES[(ch, qid)])
            ans_raw = meta["answers"].get(qid, [])
            ans, sc, atype = answer_meta(ans_raw, qid, ch)
            qtype = atype or base.get("type")
            if qtype in ("mapping", "ordered"):
                sc = len(ans) if isinstance(ans, list) else sc
            elif base.get("selectCount") is not None:
                sc = base["selectCount"]
            else:
                sc = len(ans) if isinstance(ans, list) else 1
            if qtype not in ("mapping", "ordered") and isinstance(ans, list) and sc != len(ans):
                sc = len(ans)
            q = {
                "id": qid,
                "question": base.get("question") or f"問題{qid}",
                "choices": base.get("choices") or {},
                "answer": ans,
                "selectCount": sc,
                "explanation": expl.get(qid, ""),
            }
            if atype or base.get("type"):
                q["type"] = qtype
            if base.get("imageNote"):
                q["imageNote"] = base["imageNote"]
            questions.append(q)
        doc = {
            "chapter": ch,
            "title": meta["title"],
            "topics": meta["topics"],
            "questions": questions,
        }
        path = OUT / f"chapter{ch:02d}.json"
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        filled = sum(1 for q in questions if q["choices"])
        print(f"chapter{ch:02d}.json: {len(questions)} q, {filled} with choices")


if __name__ == "__main__":
    build()
