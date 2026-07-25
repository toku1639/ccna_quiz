# -*- coding: utf-8 -*-
"""Generate chapter14-16.json from CCNA Black Book extraction."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data"


def split_ans(s):
    if isinstance(s, list):
        return s
    s = str(s).replace(",", "、").replace(" ", "")
    return [p for p in s.split("、") if p]


def q(ch, title, topics, items):
    questions = []
    for it in items:
        ans = split_ans(it["answer"])
        sc = it.get("selectCount", len(ans))
        entry = {
            "id": it["id"],
            "question": it["question"],
            "choices": it["choices"],
            "answer": ans,
            "selectCount": sc,
            "explanation": it["explanation"],
            "imageNote": it.get("imageNote"),
        }
        if it.get("type"):
            entry["type"] = it["type"]
        if it.get("mappingLabels"):
            entry["mappingLabels"] = it["mappingLabels"]
        questions.append(entry)
    return {"chapter": ch, "title": title, "topics": topics, "questions": questions}


CH14_TOPICS = [
    "CDP/LLDP",
    "Telnet/Syslog/デバッグ",
    "NTP/バックアップ",
    "SNMP/NetFlow/IP SLA",
]

CH15_TOPICS = [
    "サーバ仮想化とクラウド",
    "SDN",
    "DNA CenterとQoS",
    "ネットワーク自動化とREST",
]

CH16_TOPICS = [
    "パスワードとリモートアクセス",
    "SSHとVTY",
    "ポートセキュリティ",
    "AAA/DAI/DHCPスヌーピング",
]

from ch14_items import CH14_ITEMS
from ch15_items import CH15_ITEMS
from ch16_items import CH16_ITEMS

CH14 = q(14, "ネットワークデバイスの管理", CH14_TOPICS, CH14_ITEMS)
CH15 = q(15, "仮想化とインテリジェントネットワーク", CH15_TOPICS, CH15_ITEMS)
CH16 = q(16, "ネットワークデバイスのセキュリティ機能", CH16_TOPICS, CH16_ITEMS)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, data in [
        ("chapter14.json", CH14),
        ("chapter15.json", CH15),
        ("chapter16.json", CH16),
    ]:
        path = OUT / name
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {path.name}: {len(data['questions'])} questions")
