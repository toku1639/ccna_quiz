# -*- coding: utf-8 -*-
"""Build complete chapter12.json from manual overrides + answer OCR."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))

from ch12_overrides_data import CH12, CH12_ANSWERS  # noqa: E402
from ch12_explanations import CH12_EXPLANATIONS  # noqa: E402
from build_ch9_12 import answer_meta  # noqa: E402

# Q26/Q27 not in CH12 dict
EXTRA = {
    26: {
        "question": "PPPの認証プロトコルは次のどれですか。（2つ選択）",
        "choices": {
            "A": "SNMP",
            "B": "SLIP",
            "C": "PAP",
            "D": "CHAP",
            "E": "RADIUS",
        },
        "selectCount": 2,
    },
    27: {
        "question": "図のようなネットワークで、R1とR2間の通信ができません。出力を参照し、誤りを指摘してください。",
        "choices": {
            "A": "IPアドレスの設定に問題がある",
            "B": "usernameコマンドの名前が誤りである",
            "C": "usernameコマンドのパスワードが同じになっている",
            "D": "カプセル化タイプの不一致",
        },
        "selectCount": 1,
        "imageNote": "R1/R2: PPP CHAP — usernameは相手のホスト名を指定",
    },
}

META = {
    "chapter": 12,
    "title": "インターネット接続とWAN",
    "topics": ["DHCP", "NAT", "PPP", "VPN", "WAN"],
    "count": 39,
}

Q1_2 = {
    1: {
        "question": "DHCPによって実現できるのは次のどれですか。（2つ選択）",
        "choices": {
            "A": "DHCPサーバからホストへIPアドレスを割り当てる",
            "B": "プールからIPアドレスの割り当てと更新を行う",
            "C": "DHCPサーバを使用してネットワークのパフォーマンスを監視する",
            "D": "レイヤ3デバイスの管理を容易にする",
        },
        "selectCount": 2,
    },
    2: {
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


def build():
    expl = dict(CH12_EXPLANATIONS)
    questions = []
    for qid in range(1, META["count"] + 1):
        base = {}
        if qid in Q1_2:
            base.update(Q1_2[qid])
        if qid in CH12:
            base.update(CH12[qid])
        if qid in EXTRA:
            base.update(EXTRA[qid])

        ans_raw = CH12_ANSWERS[qid]
        ans, sc, atype = answer_meta(ans_raw, qid, 12)
        if base.get("type") in ("mapping", "ordered"):
            sc = len(ans)
        elif base.get("selectCount") is not None:
            sc = base["selectCount"]
        else:
            sc = len(ans) if isinstance(ans, list) else 1

        q = {
            "id": qid,
            "question": base.get("question") or f"問題{qid}",
            "choices": base.get("choices") or {},
            "answer": ans,
            "selectCount": sc,
            "explanation": expl.get(qid, ""),
        }
        t = atype or base.get("type")
        if t:
            q["type"] = t
        if base.get("imageNote"):
            q["imageNote"] = base["imageNote"]
        questions.append(q)

    doc = {
        "chapter": META["chapter"],
        "title": META["title"],
        "topics": META["topics"],
        "questions": questions,
    }
    out = ROOT / "data" / "chapter12.json"
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")

    incomplete = []
    for q in questions:
        issues = []
        if not q.get("question") or q["question"].startswith("問題"):
            issues.append("question")
        if not q.get("choices"):
            issues.append("choices")
        if not q.get("answer"):
            issues.append("answer")
        if not (q.get("explanation") or "").strip():
            issues.append("explanation")
        if issues:
            incomplete.append((q["id"], issues))
    print(f"Wrote {out}")
    print(f"Incomplete: {len(incomplete)}")
    for qid, iss in incomplete:
        print(f"  Q{qid}: {iss}")
    print("\nAnswer keys:")
    for q in questions:
        a = q["answer"]
        if isinstance(a, list):
            print(f"  {q['id']}: {','.join(a)}")
        else:
            print(f"  {q['id']}: {a}")


if __name__ == "__main__":
    build()
