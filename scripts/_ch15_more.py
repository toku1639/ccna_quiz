# -*- coding: utf-8 -*-
"""Append remaining ch15 overrides + extra ans crops."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

ROOT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
SRC = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = ROOT / "images" / "figures"
OV = ROOT / "data" / "explanation_overrides.json"
CROPS = ROOT / "data" / "figure_crops.json"

MORE = {
    "12": (
        "従来は管理者が機器を1台ずつ設定しますが、SDNではコントローラへ設定すれば"
        "サウスバウンドAPI経由で機器へ反映でき、集中管理が可能です（B、D）。"
        "コントロール／データプレーン分離とノースバウンド／サウスバウンドAPIが鍵です。"
    ),
    "13": (
        "コントロール層とインフラ層をつなぐサウスバウンドAPIの代表として "
        "OpenFlow（A）と NETCONF（E）があります。"
        "Thrift、COBOL、CORBAはここでのサウスバウンド標準としては不適切です。"
    ),
    "14": (
        "エッジデバイスはデータプレーン側に位置し、実トラフィックを転送します。"
        "オーバーレイは論理ネットワーク（VPNが典型）、アンダーレイはそれを支える物理／基盤ネットワークです。"
    ),
    "15": (
        "Cisco ACIはデータセンター向けSDNソリューションで、コントローラは Cisco APIC です。"
        "Cisco IWANはWAN向け、OpenDaylightはオープンソースのSDNコントローラです。"
    ),
    "16": (
        "Cisco ACIのスパイン／リーフ構成では、APICがコントローラ、スパインがバックボーン、"
        "リーフがサーバ接続を担います。リーフは全スパインへ接続し、リーフ同士・スパイン同士は通常接続しません。"
        "リーフ間通信は最大2ホップです。ポート増設はリーフ追加、スイッチング容量増はスパイン追加です。"
        "新規リーフは全スパインへ接続する必要があります（D）。"
    ),
    "17": (
        "CEF（Cisco Express Forwarding）はハードウェアベースの高速パケット転送方式で、"
        "プロセス／ファーストスイッチングよりCPU負荷が低いです。"
        "ルーティングテーブルに基づくFIBと、ARPに基づく隣接テーブルを使います（E）。"
        "カットスルーやフラグメントフリーはスイッチのフレーム転送方式です。"
    ),
    "18": (
        "Cisco DNA Centerは企業向けの次世代管理基盤で、SDNコントローラ機能に分析・監視を統合します。"
        "ポリシーに基づく設定運用の自動化、リアルタイムデータによる可視化とAssurance（保証）が特徴です。"
        "運用中デバイスの検出登録やクラスタによる高可用性も可能です。"
    ),
    "19": (
        "DNA CenterはエンタープライズSDNコントローラとして、拠点機器の一括設定や "
        "PnP（Plug and Play）による自動展開を支援し、管理者負荷を下げます（A）。"
        "データプレーンは各機器に分散したままです。"
    ),
    "20": (
        "QoSは特定トラフィックを優先し安定した通信品質を保つ技術群です。"
        "音声は遅延・ジッター・損失に敏感で、一般に遅延150ms以下、ジッター30ms以下、損失1%以下、"
        "帯域30〜128kbps程度が目安です（A、D、F）。UDPでリアルタイム性が求められます。"
    ),
    "21": (
        "QoS適用モデルには IntServ（RSVPでフロー単位に帯域予約）、"
        "DiffServ（マーキングに基づき各機器でクラス別に処理・スケーラブル）、"
        "Best Effort（優先制御なし・到着順）があります。FlowServというモデルは一般的ではありません。"
    ),
    "22": (
        "分類とマーキングでは、分類したパケットに優先度を書き込みます。"
        "レイヤ2ではIEEE 802.1Qタグ内の3ビットPCPにCoS（0〜7）を設定します（B、E）。"
        "レイヤ3ではIPv4のToSを用い、IP Precedence（上位3ビット）やDSCP（上位6ビット）でマーキングします。"
    ),
    "23": (
        "CatalystスイッチのQoSデフォルトは全ポートuntrustです（B）。"
        "受信パケットのマーキングを信頼せずデフォルト0で上書きし、VoIP等の優先制御もしません。"
    ),
    "24": (
        "QoSメカニズムには分類／マーキング、ポリシング／シェーピング、輻輳管理（キューイングとスケジューリング）、"
        "輻輳回避があります。WREDは優先度に応じてキュー満杯前に低優先を落とす輻輳回避です（A、D）。"
        "デフォルトのテールドロップは満杯後に破棄し、TCP再送で混雑が悪化し得ます。"
    ),
    "25": (
        "無線LAN上のVoIPはVoice over WLANと呼ばれ、スムーズな転送にはQoS設定が必要です。"
        "WLCではSSIDごとにQoS（例: Platinum＝voice）を設定できます（A）。"
    ),
    "26": (
        "ネットワーク自動化の利点として、デバイス構成の自動化（ポリシー／テンプレートで設定ミス低減）（C）と、"
        "デバイスOSなどソフトウェア管理の自動化（A）があります。"
        "ハードウェア設置面積や物理故障そのもの、セキュリティ強度そのものを直接変えるものではありません。"
    ),
    "27": (
        "構成管理ツールの例として Ansible（A）、Puppet（B）、Chef などがあります。"
        "AnsibleはPlaybookを用いSSH等で設定を適用します。"
        "SNMPは監視、NETCONFは設定／取得プロトコル、JSONはデータ形式であり構成管理ツールではありません。"
    ),
    "28": (
        "JSONはテキストベースのデータ形式で、XMLやCSVなどと並びます。階層的で比較的読みやすいのが特徴です。"
        "規則として、データを{ }で囲む、\"key\": value 形式、ペアをカンマ区切り、文字列は二重引用符、"
        "数値はそのまま、配列は[ ]で囲みます。"
    ),
    "29": (
        "JSONの文法規則（波括弧、コロン、カンマ、配列の角括弧など）に従った記述が正解です。"
        "カンマ欠落やキーと値の間のコロン欠落がある選択肢は不正です。"
    ),
    "30": (
        "RESTはHTTP/HTTPSのURL経由で機器の設定や情報取得を行う仕組みで、JSONやXMLを扱えます（B、E）。"
        "Catalyst 9000、ASR 1000、DNA Centerなどが対応例です。"
        "SGMLは文書マークアップ、EBCDICは文字コード、YAMLは別のデータ形式です。"
    ),
    "31": (
        "REST APIはHTTPリクエスト／レスポンスで通信し、メソッドでサーバ側処理を指定します。"
        "GETは情報取得（A）、PUTは設定変更／置換（D）、POSTは送信／作成、DELETEは削除です。"
        "CRUD（Create/Read/Update/Delete）に対応付けると POST/GET/PUT/DELETE となります。"
    ),
}


def save_crop(page, box, name, upscale=2):
    im = Image.open(SRC / f"{page:03d}.png").crop(tuple(box))
    im = im.resize((im.width * upscale, im.height * upscale), Image.LANCZOS)
    dest = OUT / name
    im.save(dest)
    print(dest, im.size)
    return dest


def main():
    data = json.loads(OV.read_text(encoding="utf-8"))
    data.setdefault("15", {}).update(MORE)
    OV.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("ch15 overrides", len(data["15"]))

    extra = [
        (303, [450, 200, 1150, 520], "ch15_q12_ans.png"),
        (304, [450, 120, 1150, 520], "ch15_q16_ans.png"),
        (306, [1266 + 400, 200, 1266 + 1150, 700], "ch15_q22_ans.png"),
        (308, [1266 + 400, 40, 1266 + 1150, 420], "ch15_q24_ans.png"),
        (309, [1266 + 400, 200, 1266 + 1150, 620], "ch15_q27_ans.png"),
        (310, [450, 200, 1100, 520], "ch15_q28_ans.png"),
        (310, [1266 + 400, 350, 1266 + 1100, 620], "ch15_q30_ans.png"),
        (311, [450, 700, 1100, 980], "ch15_q31_ans.png"),
    ]
    crops = json.loads(CROPS.read_text(encoding="utf-8"))
    for page, box, name in extra:
        save_crop(page, box, name)
        parts = name.replace(".png", "").split("_")
        ch = int(parts[0][2:])
        q = int(parts[1][1:])
        crops[f"{ch}-{q}-ans"] = {
            "page": f"{page:03d}",
            "box": box,
            "file": f"images/figures/{name}",
            "image": f"images/figures/{name}",
            "note": "answer-page figure",
        }
    CROPS.write_text(json.dumps(crops, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
