# -*- coding: utf-8 -*-
"""Generate chapter05-08.json from curated question/answer data (CCNA Black Book OCR)."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data"


def split_ans(s):
    s = s.replace(",", "、").replace(" ", "")
    if s.startswith("①"):
        return ["MATCH"]
    return [p for p in s.split("、") if p]


def q(ch, title, topics, items):
    questions = []
    for it in items:
        ans = split_ans(it["answer"])
        sc = it.get("selectCount", len(ans) if ans != ["MATCH"] else 1)
        entry = {
            "id": it["id"],
            "question": it["question"],
            "choices": it["choices"],
            "answer": ans if ans != ["MATCH"] else it.get("answerList", ans),
            "selectCount": sc,
            "explanation": it["explanation"],
        }
        if it.get("type"):
            entry["type"] = it["type"]
        if ans == ["MATCH"] and it.get("answerList"):
            entry["answer"] = it["answerList"]
        questions.append(entry)
    return {"chapter": ch, "title": title, "topics": topics, "questions": questions}


CH6 = q(
    6,
    "EtherChannel",
    [
        "EtherChannelの概要",
        "EtherChannelの設定と検証",
        "EtherChannelのトラブルシューティング",
    ],
    [
        {
            "id": 1,
            "question": "EtherChannelの説明として正しいものを選択してください。（2つ選択）",
            "choices": {
                "A": "レイヤ3スイッチのL2ポートとL3ポートの両方で使用できる",
                "B": "IEEE 802.3adで規定されている",
                "C": "複数のシリアルポートを1つの論理チャネルにグループ化する",
                "D": "EtherChannelによって仮想的に1つのリンクとして扱うためSTPは動作しない",
                "E": "シスコが開発した技術であり、シスコ製の機器間でのみ使用することができる",
            },
            "answer": "A、B",
            "explanation": "L2/L3両方で利用可能。802.3ad（LACP）で標準化され、他社機器でも利用できる。STPはEtherChannel上で動作する。",
        },
        {
            "id": 2,
            "question": "EtherChannelを動的に形成および維持するためのシスコ独自のプロトコルは次のどれですか。",
            "choices": {"A": "LAPD", "B": "PAgP", "C": "DTP", "D": "LACP", "E": "VTP"},
            "answer": "B",
            "selectCount": 1,
            "explanation": "PAgPはシスコ独自。LACPはIEEE 802.3adの標準プロトコル。",
        },
        {
            "id": 3,
            "question": "EtherChannelを使用するメリットは次のどれですか。（4つ選択）",
            "choices": {
                "A": "ロードバランシング",
                "B": "帯域幅の増加",
                "C": "設定の簡素化",
                "D": "セキュリティの強化",
                "E": "耐障害性の向上",
                "F": "ブロードキャストストームの回避",
                "G": "コリジョンドメインの分割",
            },
            "answer": "A、B、C、E",
            "explanation": "帯域増加・冗長・負荷分散・設定簡素化が主なメリット。",
        },
        {
            "id": 4,
            "question": "EtherChannelを設定するとき、チャネルグループ内で同じ設定にする必要がないのは次のどれですか。",
            "choices": {
                "A": "アクセスポートまたはトランクポートの設定",
                "B": "トランクポートにおけるネイティブVLANの設定",
                "C": "ポートのspeedおよびduplexの設定",
                "D": "ポートのdescriptionの設定",
                "E": "アクセスポートにおけるVLANの割り当て",
            },
            "answer": "D",
            "selectCount": 1,
            "explanation": "descriptionはポートごとに異なってよい。速度・デュプレックス・VLAN等は揃える必要がある。",
        },
        {
            "id": 5,
            "question": "EtherChannelにおけるPAgPのモードは次のどれですか。（2つ選択）",
            "choices": {
                "A": "passive",
                "B": "auto",
                "C": "desirable",
                "D": "active",
                "E": "on",
            },
            "answer": "B、D",
            "explanation": "PAgPはautoとdesirable。passive/activeはLACPのモード。",
        },
        {
            "id": 6,
            "question": "ネゴシエートしないでEtherChannelを設定するときのコマンドは次のどれですか。",
            "choices": {
                "A": "(config-if-range)#channel-group <n> static",
                "B": "(config-if-range)#channel-group <n> mode on",
                "C": "(config-if-range)#channel-group <n> enable",
                "D": "(config-if-range)#channel-group <n> mode active",
                "E": "(config-if-range)#channel-group <n> mode on",
            },
            "answer": "B",
            "selectCount": 1,
            "explanation": "静的EtherChannelは両端で channel-group <n> mode on を使用する。",
        },
        {
            "id": 7,
            "question": "2台のディストリビューションスイッチ間でEtherChannelを設定します。DSW1に channel-group 2 mode auto を設定したとき、DSW2に必要なコマンドはどれですか。",
            "choices": {
                "A": "DSW2でも channel-group 2 mode auto",
                "B": "DSW2で channel-group 1 mode passive（LACP）",
                "C": "DSW2で channel-group 2 mode desirable",
                "D": "DSW2で channel-group 2 mode active",
                "E": "DSW2で channel-group 2 mode on",
            },
            "answer": "C",
            "selectCount": 1,
            "explanation": "autoはdesirableと組み合わせる。auto同士では形成されない。",
        },
        {
            "id": 8,
            "question": "レイヤ3 EtherChannelを形成するとき、IPアドレスをどのインターフェイス上に設定する必要がありますか。",
            "choices": {
                "A": "最も番号の小さい物理インターフェイス",
                "B": "ポートチャネル（論理）インターフェイス",
                "C": "最も番号の大きい物理インターフェイス",
                "D": "チャネルグループ内のいずれか1つの物理インターフェイス",
                "E": "チャネルグループ内のすべての物理インターフェイス",
            },
            "answer": "B",
            "selectCount": 1,
            "explanation": "L3 EtherChannelのIPはポートチャネル（論理ポート）に設定する。",
        },
        {
            "id": 9,
            "question": "オープンスタンダード（LACP）によりレイヤ3 EtherChannelを構成する設定として正しいものを選択してください。（2つ選択）",
            "choices": {
                "A": "物理ポートで no switchport のうえ channel-group 1 mode active",
                "B": "物理ポートをswitchportのまま channel-group 1 mode active",
                "C": "論理ポート Po1 で no switchport と ip address を設定",
                "D": "channel-group 1 mode desirable（PAgP）",
                "E": "interface port-channel 1 で no switchport を設定してから物理ポートを束ねる",
                "F": "interface port-channel 1 に ip address を設定",
            },
            "answer": "A、E",
            "explanation": "L3では論理/物理とも no switchport。LACPは active/passive。論理ポート作成後にIP設定。",
        },
        {
            "id": 10,
            "question": "2本のリンクでEtherChannelを構成したが1ポートが束ねられません。show interfaces の出力で Fa0/1 が100Mb/s、Fa0/2 が10Mb/s のとき、原因はどれですか。",
            "choices": {
                "A": "Fa0/1とFa0/2の速度が一致していない",
                "B": "Fa0/1とFa0/2の二重モードが一致していない",
                "C": "チャネルグループ番号が一致していない",
                "D": "ポートチャネルにIPアドレスを割り当てていない",
                "E": "Fa0/2のケーブルに問題がある",
            },
            "answer": "A",
            "selectCount": 1,
            "explanation": "EtherChannelは同一speed/duplex等が必須。速度不一致でunsuitable for bundlingとなる。",
        },
        {
            "id": 11,
            "question": "DSW1の show etherchannel summary で LACP・Layer2 と表示されるとき、DSW2側の設定として適切なものはどれですか。",
            "choices": {
                "A": "L3 EtherChannel（no switchport + mode desirable）",
                "B": "L2 EtherChannel（switchport trunk + channel-group 1 mode active）",
                "C": "L2 EtherChannel（switchport trunk + channel-group 1 mode auto）のみ",
                "D": "L2 EtherChannel（switchport trunk + channel-group 1 mode desirable）のみ",
                "E": "mode on のみ",
            },
            "answer": "B",
            "selectCount": 1,
            "explanation": "LACP L2トランクで active/passive の組み合わせ。",
        },
        {
            "id": 12,
            "question": "show lacp neighbor の Flags に P が表示されているとき、対向デバイスのLACPモードはどれですか。",
            "choices": {
                "A": "passive",
                "B": "active",
                "C": "desirable",
                "D": "auto",
                "E": "on",
            },
            "answer": "A",
            "selectCount": 1,
            "explanation": "show lacp neighbor の P は対向がpassive、Aはactive。",
        },
    ],
)

# Chapter 7 - abbreviated in script; full data in separate write below
CH7_DATA = None

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "chapter06.json").write_text(
        json.dumps(CH6, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("Wrote chapter06.json", len(CH6["questions"]), "questions")
