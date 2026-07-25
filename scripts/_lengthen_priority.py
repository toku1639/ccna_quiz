# -*- coding: utf-8 -*-
"""Lengthen short ch12/ch15 overrides and fix a few ans crops."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

ROOT = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz")
OV = ROOT / "data" / "explanation_overrides.json"
SRC = Path(r"C:\Users\yh200\Downloads\ccna\ccna\ccna_images")
OUT = ROOT / "images" / "figures"

LONGER_12 = {
    "3": (
        "Cisco IOSをDHCPサーバとして使う場合、アドレスプール内でクライアントへ渡すデフォルトゲートウェイは "
        "(dhcp-config)# default-router <ip> で指定します。"
        "dns-server や domain-name、lease、ネットワーク／マスクは別コマンドで設定し、"
        "除外アドレスは特権／グローバルの ip dhcp excluded-address で指定します。"
    ),
    "5": (
        "ルータ自身がISPなど上位からDHCPクライアントとしてアドレスを得るには、"
        "対象インターフェイスで (config-if)# ip address dhcp を設定します。"
        "これによりリンクアップ後にDISCOVER等を送り、動的にIPを取得します。"
    ),
    "9": (
        "RFC1918で定義されるプライベートIPv4アドレス範囲は次のとおりです。"
        "10.0.0.0/8（10.0.0.0〜10.255.255.255）、"
        "172.16.0.0/12（172.16.0.0〜172.31.255.255）、"
        "192.168.0.0/16（192.168.0.0〜192.168.255.255）。"
        "これらはインターネット上で一意にルーティングされない前提のアドレスです。"
    ),
    "18": (
        "多数の内部ローカルアドレスを、ルータの1つの外部インターフェイスアドレスへ対応付けるには "
        "ip nat inside source に overload を付けてPATを有効にします。"
        "ポート番号も変換することで、同一グローバルIPを複数ホストで同時利用できます。"
    ),
    "21": (
        "NATの動作確認では、変換エントリ一覧に show ip nat translations、"
        "ヒット数やプール使用状況などの統計に show ip nat statistics を使います。"
        "クリアは clear ip nat translation などで行います。"
    ),
    "22": (
        "WANは通信事業者が提供する広域ネットワークサービスを利用し、"
        "地理的に離れたLAN同士をルータ等の専用機器で接続するネットワークです。"
        "LANより遅延や帯域の制約が大きく、データリンク技術もPPPやHDLCなどが用いられます。"
    ),
    "23": (
        "WANのデータリンク層で使われる代表技術には、HDLC、PPP、フレームリレー、ATMなどがあります。"
        "シリアル回線ではカプセル化の選択が相互接続性に影響します。"
    ),
    "25": (
        "シリアル接続で対向が非シスコ機器の場合、シスコ独自拡張を含むHDLCではなく "
        "encapsulation ppp を設定するのが一般的です。PPPはマルチベンダ接続に適します。"
    ),
    "26": (
        "PPPの認証方式として代表的なのが PAP と CHAP です。"
        "PAPはパスワードを送り、CHAPはチャレンジ／レスポンスでより安全に認証します。"
    ),
    "27": (
        "CHAP設定では username に「相手ルータのホスト名」と共有パスワードを指定します。"
        "自ホスト名を指定してしまうと認証に失敗するため不正です。"
    ),
    "34": (
        "IPsecはネットワーク層（IP）で動作するセキュリティフレームワークです。"
        "上位アプリに透過的に、認証ヘッダ（AH）や暗号ペイロード（ESP）などで保護を提供します。"
    ),
    "37": (
        "ポイントツーポイントGREでは、トンネルインターフェイスを作成し、"
        "その上でtunnel source／destination とトンネルIPを設定して仮想のポイントツーポイント接続を作ります。"
    ),
}

LONGER_15 = {
    "4": (
        "SaaS（Software as a Service）は、提供者側の環境で動作するアプリケーション機能を"
        "インターネット経由で利用するクラウドサービスモデルです。"
        "利用者はソフトを開発・購入・自前運用するのではなく、利用量に応じてサービスとして受け取ります。"
    ),
    "5": (
        "PaaS（Platform as a Service）は、アプリの開発・実行に必要なハードウェアとOSなどの基盤を提供します。"
        "利用者は必要な実行環境やDBなどを選び、オンプレミス基盤の調達・保守コストを抑えつつ開発できます。"
    ),
    "14": (
        "エッジデバイスはデータプレーン側で実トラフィックを転送する機器です。"
        "オーバーレイネットワークは論理的な仮想ネットワーク（VPNが典型例）、"
        "アンダーレイはその土台となる物理／基盤ネットワークを指します。"
    ),
    "23": (
        "CatalystスイッチのQoSデフォルト動作では、すべてのポートがuntrust（信頼しない）状態です。"
        "受信フレーム／パケットの既存マーキングを信頼せずデフォルト値0で上書きするため、"
        "VoIPトラフィックも含め分類・優先制御は行われません。"
    ),
    "29": (
        "JSONの文法（データを{ }で囲む、\"key\": value、カンマ区切り、配列は[ ]など）に従った記述が正解です。"
        "必要な箇所のカンマ欠落や、キーと値の間のコロン欠落がある選択肢は不正解になります。"
    ),
}


def recrop(page, box, name, upscale=2):
    im = Image.open(SRC / f"{page:03d}.png").crop(tuple(box))
    im = im.resize((im.width * upscale, im.height * upscale), Image.LANCZOS)
    dest = OUT / name
    im.save(dest)
    print("recrop", dest, im.size)


def main():
    data = json.loads(OV.read_text(encoding="utf-8"))
    data.setdefault("12", {}).update(LONGER_12)
    data.setdefault("15", {}).update(LONGER_15)
    OV.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("updated overrides ch12", len(data["12"]), "ch15", len(data["15"]))

    # Better DHCP crop on page 239 right half (avoid sidebar)
    recrop(239, [1450, 280, 2100, 900], "ch12_q02_ans.png")
    # Hypervisor diagram on 299 R
    recrop(299, [1450, 80, 2300, 700], "ch15_q01b_ans.png")


if __name__ == "__main__":
    main()
