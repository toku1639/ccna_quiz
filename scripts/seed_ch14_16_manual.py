# -*- coding: utf-8 -*-
"""Extract parseable OCR blocks into ch14_16_manual.json; apply hand fixes."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.fill_ch14_16_from_ocr import (  # noqa: E402
    META,
    block_for_q,
    normalize_pages,
    parse_block,
)

HAND = {
    "14": {
        "1": {
            "question": "CDPの説明として正しいものは次のどれですか。（3つ選択）",
            "choices": {
                "A": "CDPを使用するとケーブリングミスによるトラブルを解決できる",
                "B": "IEEEで規定された標準プロトコルである",
                "C": "ネットワーク層で動作するプロトコルである",
                "D": "ブロードキャストドメイン内にあるシスコデバイスの情報を収集できる",
                "E": "データリンク層で動作するため、ネットワーク層のアドレス情報を収集できない",
                "F": "直接接続されていないシスコデバイスの情報を検出できる",
                "G": "直接接続された隣接するシスコデバイスの情報を収集できる",
                "H": "シスコ独自のプロトコルである",
            },
            "selectCount": 3,
        },
        "2": {
            "question": "CDPの動作の説明として正しいものを選択してください。",
            "choices": {
                "A": "CDPはデフォルトで有効化されている",
                "B": "CDPメッセージはブロードキャストで定期的に送信される",
                "C": "CDPメッセージはイーサネットインターフェイスのみサポートしている",
                "D": "CDPはグローバルで有効化され、特定インターフェイス上でのみ無効化できない",
                "E": "30秒間隔で定期的にCDPメッセージを送信している",
            },
            "selectCount": 1,
        },
        "3": {
            "question": "図を参照し、RT2でCDPを利用して検出できるデバイスを挙げてください。",
            "choices": {
                "SW1": "SW1",
                "SW2": "SW2",
                "RT3": "RT3",
                "HUB1": "HUB1",
                "SW3": "SW3",
            },
            "selectCount": 3,
            "type": "multiselect_text",
        },
        "4": {
            "question": "次の出力を表示するためのコマンドを選択してください。",
            "choices": {
                "A": "show ip route",
                "B": "show mac-address-table",
                "C": "show ip interface",
                "D": "show cdp neighbors",
                "E": "show interfaces",
            },
            "selectCount": 1,
        },
        "5": {
            "question": "次の図と出力を参照し、①～④に当てはまるものを選択してください。",
            "choices": {
                "A": "Cisco 2811",
                "B": "Cisco 1760",
                "C": "Catalyst 2954",
                "D": "Fa0/0",
                "E": "Fa0/12",
                "F": "Router2",
                "G": "S1/1",
            },
            "selectCount": 1,
            "type": "mapping",
            "mappingLabels": ["①プラットフォーム", "②接続ポート", "③実行ルータ", "④接続ポート"],
        },
    },
    "16": {
        "38": {
            "question": "StackWiseの特徴として適切なものはどれですか。（2つ選択）",
            "choices": {
                "A": "スタックされるスイッチはイーサネットケーブルで接続する",
                "B": "スタックケーブルが破損すると、通信を継続することができない",
                "C": "スタックへ追加するスイッチに対して事前の設定は不要である",
                "D": "マスタースイッチとセカンダリマスタースイッチがそれぞれ1つ選定される",
                "E": "スタックされるスイッチはスタックケーブルで接続する",
            },
            "selectCount": 2,
        },
    },
}


def main():
    out = {"14": {}, "15": {}, "16": {}}
    for ch in (14, 15, 16):
        text = normalize_pages(ch)
        count = META[ch]["count"]
        for qid in range(1, count + 1):
            blk = parse_block(block_for_q(text, qid, count), qid)
            if (
                blk.get("question")
                and len(blk.get("question", "")) > 10
                and blk.get("choices")
                and len(blk["choices"]) >= 2
            ):
                out[str(ch)][str(qid)] = blk
        for qid, fix in HAND.get(str(ch), {}).items():
            out[str(ch)][qid] = {**out[str(ch)].get(qid, {}), **fix}
    path = ROOT / "data" / "ch14_16_manual.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    for ch in (14, 15, 16):
        print(ch, len(out[str(ch)]), "entries")


if __name__ == "__main__":
    main()
