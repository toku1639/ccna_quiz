# -*- coding: utf-8 -*-
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data"


def mk(ch, title, topics, rows):
    qs = []
    for r in rows:
        ans = r["answer"] if isinstance(r["answer"], list) else [x.strip() for x in r["answer"].replace(",", "、").split("、") if x.strip()]
        q = {
            "id": r["id"],
            "question": r["q"],
            "choices": r["c"],
            "answer": ans,
            "selectCount": r.get("sc", len(ans)),
            "explanation": r["exp"],
        }
        if r.get("type"):
            q["type"] = r["type"]
        qs.append(q)
    return {"chapter": ch, "title": title, "topics": topics, "questions": qs}


CH5 = mk(
    5,
    "STP",
    [
        "STPの概要",
        "STPの基本動作",
        "STPのポート状態",
        "STPトポロジの設計",
        "PVST+",
        "PortFastとBPDUガード",
        "RSTP",
    ],
    [
        {"id": 1, "q": "スパニングツリープロトコルの目的として正しいものは次のどれですか。（3つ選択）", "c": {"A": "ブロードキャストストームを防止する", "B": "冗長トポロジにおいてルーティングループを回避する", "C": "冗長トポロジにおいて利用可能な帯域幅を増加させる", "D": "冗長トポロジにおいて負荷分散を行う", "E": "使用中のリンク障害時にトラフィックパスを自動で切り替える", "F": "冗長トポロジにおいてレイヤ2ループを回避する", "G": "ドメイン内のスイッチでVLAN情報の整合性を維持する"}, "answer": "A、E、F", "exp": "L2ループ/ブロードキャストストーム防止と障害時パス切替がSTPの目的。"},
        {"id": 2, "q": "ルートブリッジの説明として正しいものは次のどれですか。（2つ選択）", "c": {"A": "最大のブリッジIDを持つスイッチである", "B": "ルートブリッジは指定ポートとルートポートを持つ", "C": "VLANごとにブリッジプライオリティ値を設定することでルートブリッジを分散できる", "D": "起動時は隣接スイッチをルートブリッジと認識する", "E": "ルートブリッジはBPDUを定期的に送信する"}, "answer": "C、E", "exp": "最小ブリッジIDがルート。ルートブリッジはBPDUを定期送信。"},
        {"id": 3, "q": "スパニングツリーが動作するスイッチ間で送受信されるフレームは次のどれですか。", "c": {"A": "STP", "B": "ARP", "C": "DTP", "D": "CDP", "E": "BPDU"}, "answer": "E", "sc": 1, "exp": "STPはBPDUを交換する。"},
        {"id": 4, "q": "ブリッジIDの説明として正しいものは次のどれですか。（2つ選択）", "c": {"A": "ブリッジプライオリティはデフォルト32768", "B": "前半6バイトがプライオリティ、後半6バイトがMAC", "C": "ルートブリッジ選出はプライオリティとMACの合計で比較", "D": "ルートブリッジ選出時のみ使用", "E": "プライオリティが同じ場合MACでルートブリッジを選出"}, "answer": "A、E", "exp": "ブリッジID=2byte priority + 6byte MAC。同値ならMAC比較。"},
        {"id": 5, "q": "STPのポートロールに関する説明①〜④に該当するポートを選んでください。", "c": {"A": "ルートポート", "B": "代替ポート", "C": "指定ポート", "D": "非指定ポート", "E": "バックアップポート"}, "answer": ["C", "A", "C", "D"], "type": "ordered", "sc": 4, "exp": "①指定(ルートの全ポート) ②ルート(非ルートで1つ) ③指定(セグメント1つ) ④非指定(BPDU受信のみ)。"},
        {"id": 6, "q": "ルートブリッジの説明として正しいものは次のどれですか。（2つ選択）", "c": {"A": "最大のブリッジIDを持つ", "B": "指定ポートとルートポートを持つ", "C": "VLANごとにプライオリティを変更して分散できる", "D": "起動時は隣接をルートとみなす", "E": "BPDUを定期的に送信する"}, "answer": "C、E", "exp": "最小ブリッジIDのスイッチがルートブリッジ。"},
        {"id": 7, "q": "ブリッジプライオリティ値を変更するコマンドは次のどれですか。", "c": {"A": "(config-vlan)#spanning-tree priority <n>", "B": "(config)#spanning-tree priority <n>", "C": "(config-vlan)#priority <n>", "D": "(config)#spanning-tree vlan <id> priority <n>", "E": "(config)#spanning-tree vlan <id> <n>"}, "answer": "D", "sc": 1, "exp": "PVST+では spanning-tree vlan <id> priority <n>。"},
        {"id": 8, "q": "非ルートスイッチ上のルートポート選出に使用される値は次のどれですか。", "c": {"A": "ルートパスコスト", "B": "ポートプライオリティ", "C": "VTPリビジョン", "D": "ポートプライオリティとMAC", "E": "ポートMAC"}, "answer": "A", "sc": 1, "exp": "最小ルートパスコストのポートがルートポート。"},
        {"id": 9, "q": "図の構成で指定ポートになるのはどれですか。（3つ選択）", "c": {"A": "SW1 Fa0/1", "B": "SW1 Fa0/2", "C": "SW2 Fa0/1", "D": "SW2 Fa0/2", "E": "SW3 Fa0/1", "F": "SW3 Fa0/2"}, "answer": "B、C、D", "exp": "ルートブリッジSW2のFa0/1,Fa0/2とSW1 Fa0/2が指定ポート。"},
        {"id": 10, "q": "BPDUの受信のみ行っているポートを2つ挙げてください。", "c": {"A": "SW1 Fa0/1", "B": "SW1 Fa0/2", "C": "SW1 Fa0/3", "D": "SW2 Fa0/2", "E": "SW3 Fa0/2", "F": "SW4 Fa0/3"}, "answer": "A、D", "exp": "非指定ポートはSW1 Fa0/1とSW2 Fa0/2。"},
        {"id": 11, "q": "スパニングツリーで非ルートスイッチのルートポート選出に使う値は次のどれですか。", "c": {"A": "ルートパスコスト", "B": "ブリッジID", "C": "ポート番号", "D": "VLAN ID", "E": "MACアドレス"}, "answer": "A", "sc": 1, "exp": "ルートブリッジへの累積コストが最小のポート。"},
        {"id": 12, "q": "SW1をルートブリッジとしたとき、SW4のルートポートのルートパスコストはいくつですか。", "c": {"A": "4", "B": "19", "C": "23", "D": "38", "E": "42"}, "answer": "C", "sc": 1, "exp": "Fa0/1経由の累積コスト23が最小。"},
        {"id": 13, "q": "2台のスイッチ間でルートポートに選ばれるのはどれですか。", "c": {"A": "SW1 Fa0/1", "B": "SW1 Fa0/2", "C": "SW2 Fa0/3", "D": "SW2 Fa0/4", "E": "ルートポートは選ばれない"}, "answer": "D", "sc": 1, "exp": "同一コスト時は送信元ポートIDが小さいBPDU側。SW2 Fa0/4。"},
        {"id": 14, "q": "プレフィックス長がデフォルトのとき、BlockingからForwardingへ遷移する最大時間は次のどれですか。", "c": {"A": "50秒", "B": "10秒", "C": "90秒", "D": "15秒", "E": "30秒"}, "answer": "A", "sc": 1, "exp": "20秒+15秒+15秒で最大50秒。"},
        {"id": 15, "q": "2台のスイッチでSTP有効時、ルートポートに選ばれるのはどれですか。", "c": {"A": "SW1 Fa0/1", "B": "SW1 Fa0/2", "C": "SW2 Fa0/3", "D": "SW2 Fa0/4", "E": "選ばれない"}, "answer": "D", "sc": 1, "exp": "送信元ポートID比較でSW2 Fa0/4。"},
        {"id": 16, "q": "スパニングツリーの状態を確認するコマンドは次のどれですか。", "c": {"A": "show stp", "B": "show spanning-tree", "C": "show stp status", "D": "show vlan <id> spanning-tree", "E": "show interface stp"}, "answer": "B", "sc": 1, "exp": "show spanning-tree [vlan <id>] [detail]。"},
        {"id": 17, "q": "STPのポートステートとして正しいものは次のどれですか。（4つ選択）", "c": {"A": "リスニング", "B": "スタンバイ", "C": "スピーク", "D": "ブロッキング", "E": "フォワーディング", "F": "イニシャル", "G": "アクティブ", "H": "ラーニング"}, "answer": "A、D、E、H", "exp": "802.1D STPはBlocking/Listening/Learning/Forwarding。"},
        {"id": 18, "q": "Ciscoがサポートするスパニングツリーは次のどれですか。（3つ選択）", "c": {"A": "STP(IEEE802.1D)", "B": "PVST+", "C": "RSTP(IEEE802.1w)", "D": "RPVST+", "E": "MSTP", "F": "LLDP"}, "answer": "B、D、E", "exp": "CatalystはPVST+、RPVST+、MSTPをサポート。"},
        {"id": 19, "q": "ホスト接続時のポート状態遷移順として正しいものはどれですか。", "c": {"A": "Blocking→Listening→Learning→Forwarding", "B": "Listening→Learning→Forwarding→Blocking", "C": "Blocking→Listening→Learning→Forwarding", "D": "Listening→Learning→Blocking→Forwarding"}, "answer": "C", "sc": 1, "exp": "Blocking→Listening→Learning→Forwarding。"},
        {"id": 20, "q": "show spanning-tree vlan 10 出力について正しい説明はどれですか。（2つ選択）", "c": {"A": "10個のVLANを設定", "B": "Switch2はVLAN10のルートブリッジ", "C": "すべてのポートが指定", "D": "ルートブリッジMACは0013.c123.efc0", "E": "Bridge priorityは24576"}, "answer": "B、D", "exp": "Fa0/6がRoot portなので非ルート。Root IDのMACがルートブリッジ。"},
        {"id": 21, "q": "PVST+のメリットは次のどれですか。（2つ選択）", "c": {"A": "VLANごとにルート位置を最適化", "B": "CPUサイクルを小さくする", "C": "リンク障害時の収束を高速化", "D": "帯域使用率でルート位置を自動最適化", "E": "1 STPインスタンスでロードバランシング"}, "answer": "A、D", "exp": "VLANごとにトポロジを変え負荷分散。収束高速化はRPVST/RSTP。"},
        {"id": 22, "q": "VLAN2のルートブリッジにするコマンドは次のどれですか。", "c": {"A": "(config)#interface vlan 2", "B": "(config-if)#spanning-tree root", "C": "(config)#spanning-tree vlan 2 root primary", "D": "(config)#spanning-tree root vlan 2", "E": "(config-vlan)#spanning-tree root primary"}, "answer": "C", "sc": 1, "exp": "spanning-tree vlan 2 root primary。"},
        {"id": 23, "q": "Blockingから即時Forwardingへ移行するCisco独自機能はどれですか。", "c": {"A": "UplinkFast", "B": "PortFast", "C": "BackboneFast", "D": "RSTP", "E": "PVST"}, "answer": "B", "sc": 1, "exp": "PortFastはエッジポートを即Forwarding。"},
        {"id": 24, "q": "PortFast有効ポートでBPDU受信時にポートを無効化する機能はどれですか。", "c": {"A": "Root Guard", "B": "BPDU Guard", "C": "BPDU Filter", "D": "UplinkFast", "E": "BackboneFast"}, "answer": "B", "sc": 1, "exp": "BPDU Guardはerr-disableにする。"},
        {"id": 25, "q": "PortFastを設定したスイッチの動作として正しいものはどれですか。", "c": {"A": "収束待ち時間を短縮", "B": "BPDU受信で無効化", "C": "Listening/Learningを省略してForwarding", "D": "障害時切替短縮", "E": "BPDU送信間隔短縮"}, "answer": "A、C", "exp": "PortFastはListening/Learningをバイパス。"},
        {"id": 26, "q": "スイッチ間ポートでPortFastを有効にした場合の問題はどれですか。", "c": {"A": "ループ検出に失敗する", "B": "ポートがerr-disabled", "C": "BPDU送受信停止", "D": "VTP通知", "E": "再計算時間短縮"}, "answer": "A", "sc": 1, "exp": "スイッチ間PortFastはループ検出失敗の恐れ。"},
        {"id": 27, "q": "全アクセスポートでPortFastを有効化するコマンドはどれですか。", "c": {"A": "(config-if)#spanning-tree portfast enable", "B": "(config-if)#spanning-tree portfast", "C": "(config)#spanning-tree portfast default", "D": "(config)#spanning-tree portfast access", "E": "(config-if)#spanning-tree portfast mode access"}, "answer": "C", "sc": 1, "exp": "spanning-tree portfast default。"},
        {"id": 28, "q": "BPDU Guardを有効化するコマンドはどれですか。（2つ選択）", "c": {"A": "(config)#spanning-tree portfast bpduguard default", "B": "(config-if)#spanning-tree bpduguard enable", "C": "(config)#spanning-tree bpduguard default", "D": "(config-if)#spanning-tree bpduguard", "E": "(config-if)#spanning-tree portfast bpduguard"}, "answer": "A、B", "exp": "グローバル portfast bpduguard default または IF bpduguard enable。"},
        {"id": 29, "q": "トランクポートでPortFastを有効にするコマンドはどれですか。", "c": {"A": "(config)#spanning-tree portfast default", "B": "(config)#spanning-tree portfast enable trunk", "C": "(config)#spanning-tree portfast bpduguard default", "D": "(config-if)#spanning-tree portfast trunk", "E": "(config-if)#spanning-tree trunk portfast"}, "answer": "D", "sc": 1, "exp": "spanning-tree portfast trunk。"},
        {"id": 30, "q": "RSTPの説明として正しいものはどれですか。（2つ選択）", "c": {"A": "新しいポート役割を定義", "B": "新しいポート状態を定義しない", "C": "PVST+と連動不可", "D": "802.1D STPと互換", "E": "シスコ独自拡張"}, "answer": "A、D", "exp": "RSTPは役割/状態を刷新し下位互換あり。"},
        {"id": 31, "q": "RSTP有効化コマンドはどれですか。", "c": {"A": "(config)#spanning-tree mode pvst", "B": "(config)#spanning-tree mode rstp", "C": "(config)#spanning-tree mode rapid-stp", "D": "(config)#spanning-tree mode rapid-pvst", "E": "(config)#spanning-tree mode mst"}, "answer": "D", "sc": 1, "exp": "spanning-tree mode rapid-pvst。"},
        {"id": 32, "q": "spanning-tree portfast 設定後 show spanning-tree のType表示は何ですか。", "c": {"A": "portfast", "B": "Peer(STP)", "C": "rstp", "D": "Edge", "E": "P2p"}, "answer": "D", "sc": 1, "exp": "Edge（エッジポート）と表示。"},
        {"id": 33, "q": "RSTPエッジポートでBPDU受信時の動作はどれですか。", "c": {"A": "err-disabled", "B": "エッジ解除し標準ポートへ", "C": "BPDU送信開始", "D": "BPDU破棄", "E": "Discardingへ"}, "answer": "B", "sc": 1, "exp": "BPDU受信でエッジ解除、TCN生成。"},
        {"id": 34, "q": "RSTPでDiscarding状態になるアクセス層ポートはどれですか。", "c": {"A": "ASW1 Fa0/1", "B": "ASW1 Fa0/2", "C": "ASW1 Gi0/1", "D": "ASW2 Fa0/6", "E": "ASW2 Fa0/7"}, "answer": "D", "sc": 1, "exp": "代替ポート(Alt)がDiscarding。ASW2 Fa0/6。"},
        {"id": 35, "q": "SW1のFa0/4をルートポートにする方法はどれですか。（2つ選択）", "c": {"A": "SW1 Fa0/5 cost 10", "B": "SW1 Fa0/4 cost 10", "C": "SW2 Fa0/1 cost 10", "D": "SW2 Fa0/2 cost 10", "E": "SW1 Fa0/5 priority 64", "F": "SW2 Fa0/1 priority 64", "G": "SW2 Fa0/2 priority 64"}, "answer": "B、G", "exp": "Fa0/4 costを下げるか、送信元SW2 Fa0/2 port-priorityを下げる。"},
    ],
)

# Chapter 8 — core 36 questions (answers from 解説 OCR)
CH8 = mk(
    8,
    "ルーティングの基礎",
    ["ルーティング", "スタティックルーティング", "ダイナミックルーティング", "ルート集約", "メトリックとアドミニストレーティブディスタンス"],
    [
        {"id": 1, "q": "ルーティングの説明として正しいものは次のどれですか。（2つ選択）", "c": {"A": "最適ルートを決定して転送する", "B": "ルーティングテーブルを保持", "C": "MACテーブルで出力ポート決定", "D": "信頼性の高い通信を保証", "E": "宛先IPを確認して転送"}, "answer": "A、B", "exp": "L3でルート選択と転送。信頼性はL4、MACはL2。"},
        {"id": 2, "q": "ルータが受信パケット転送時に実行する処理として正しいものはどれですか。（2つ選択）", "c": {"A": "ネクストホップ決定", "B": "ネクストホップへARP問合せ（常時）", "C": "宛先IPをNH IPに変更", "D": "宛先ホストアドレス計算", "E": "出力IFへスイッチング"}, "answer": "A、E", "exp": "ルックアップ後、出力IFから転送。IPヘッダの宛先IPは通常変更しない。"},
        {"id": 3, "q": "ルーティングテーブルを表示するコマンドはどれですか。", "c": {"A": "show route", "B": "show ip interface", "C": "show mac", "D": "show cdp", "E": "show ip route"}, "answer": "E", "sc": 1, "exp": "show ip route。"},
        {"id": 4, "q": "学習したルート情報源①〜⑤に対応するルーティングテーブルコードを選んでください。", "c": {"A": "Connected(C)", "B": "Static(S)", "C": "OSPF(O)", "D": "RIP(R)", "E": "EIGRP(D)", "F": "BGP(B)", "G": "EIGRP(D)外部等"}, "answer": ["C", "D", "G", "E", "A"], "type": "ordered", "sc": 5, "exp": "①OSPF=O→C ②RIP=R→D ③EIGRP=D→G ④Static=S→E ⑤Connected=C→A（解答ページ参照）。"},
        {"id": 5, "q": "ルーティングテーブルのネクストホップ値は何を示しますか。", "c": {"A": "情報源", "B": "優先順位", "C": "次に中継するルータのIP", "D": "メトリック", "E": "出力IFのみ"}, "answer": "C", "sc": 1, "exp": "via の後がネクストホップアドレス。"},
        {"id": 6, "q": "スタティックルーティングの特徴として正しいものはどれですか。（2つ選択）", "c": {"A": "自動更新される", "B": "他ルータへアドバタイズしない", "C": "セキュリティ確保に有効", "D": "スタブでトラフィック軽減", "E": "拡張時管理が容易"}, "answer": "B、C", "exp": "手動設定・非アドバタイズ。スタブでは1本の静的で足りる。"},
        {"id": 7, "q": "ロングestマッチの説明として正しいものはどれですか。", "c": {"A": "最短プレフィックス一致", "B": "最大メトリック", "C": "最小AD", "D": "最長プレフィックス一致", "E": "デフォルトルート優先"}, "answer": "D", "sc": 1, "exp": "最も長い一致プレフィックスのルートを選択。"},
        {"id": 8, "q": "スタティックルーティングとダイナミックルーティングの説明として正しいものはどれですか。（2つ選択）", "c": {"A": "静的は自動集約", "B": "静的はアルゴリズム不使用", "C": "動的は手動のみ", "D": "静的はスタブで有効", "E": "動的は常にAD=1"}, "answer": "B、D", "exp": "静的は手動・非自動更新。スタブネットワーク向き。"},
        {"id": 9, "q": "172.31.5.65宛パケットはどのインターフェイスから転送されますか（最長一致）。", "c": {"A": "Fa0/0", "B": "Fa0/1", "C": "S0/0", "D": "S0/1", "E": "破棄"}, "answer": "C", "sc": 1, "exp": "172.31.5.64/29 が最長一致でS0/0。"},
        {"id": 10, "q": "デフォルトルートの説明として正しいものはどれですか。", "c": {"A": "常にアップ", "B": "ラストリゾート/Gateway of last resort", "C": "AD=0のみ", "D": "直接接続のみ", "E": "OSPF専用"}, "answer": "B", "sc": 1, "exp": "明示的ルートがない宛先へ使用。"},
        {"id": 11, "q": "デフォルトルートを手動設定するコマンドはどれですか。", "c": {"A": "ip default-network", "B": "ip route 0.0.0.0 0.0.0.0 <nh>", "C": "default-gateway", "D": "ip route 0.0.0.0 255.255.255.255 <nh>", "E": "route 0.0.0.0"}, "answer": "B", "sc": 1, "exp": "ip route 0.0.0.0 0.0.0.0 ...。"},
        {"id": 12, "q": "デフォルトルートの説明として正しいものはどれですか。（2つ選択）", "c": {"A": "メモリ節約", "B": "ラストリゾート", "C": "必ずOSPF", "D": "スタブで使用", "E": "常に2本必要"}, "answer": "B、D", "exp": "未知宛先用。スタブ/インターネット境界で使用。"},
        {"id": 13, "q": "静的ルート設定でリモートIFダウン時の挙動として正しいものはどれですか。", "c": {"A": "RT1はRT2の障害を検知して静的削除", "B": "RT2はFa0/1ダウンで192.168.1.0/24を削除", "C": "RT1は192.168.1.0/24を維持しS0/0へ転送", "D": "RT2がRT1へ通知", "E": "両方削除"}, "answer": "B、C", "exp": "静的は出力IFダウンで削除。リモート障害は検知しない。"},
        {"id": 14, "q": "同一宛先への複数ルートがある場合ルータは何を比較しますか。", "c": {"A": "メトリックのみ", "B": "AD値", "C": "MAC", "D": "ポート番号", "E": "VLAN"}, "answer": "B", "sc": 1, "exp": "Administrative Distanceが小さい情報源を優先。"},
        {"id": 15, "q": "AD値の大小関係（小さい順）として正しい並びを選んでください。", "c": {"A": "Connected(0)", "B": "Static(1)", "C": "EIGRP(90)", "D": "OSPF(110)", "E": "RIP(120)", "F": "External EIGRP(170)"}, "answer": ["A", "F", "D", "C", "E", "B"], "type": "ordered", "sc": 6, "exp": "解答: ①A ②F ③D ④C ⑤E ⑥B（設問の並べ替え形式）。"},
        {"id": 16, "q": "AD（Administrative Distance）の説明として正しいものはどれですか。", "c": {"A": "ルート信頼性の尺度", "B": "物理距離", "C": "帯域", "D": "ホップ数", "E": "遅延"}, "answer": "A", "sc": 1, "exp": "情報源の信頼度。小さいほど優先。"},
        {"id": 17, "q": "メトリックの説明として正しいものはどれですか。（2つ選択）", "c": {"A": "同一プロトコル内の最適経路選択", "B": "プロトコル間優先", "C": "RIPはホップ数", "D": "OSPFはAD", "E": "常に固定1"}, "answer": "A、C", "exp": "メトリックはプロトコル内。RIP=ホップ等。"},
        {"id": 18, "q": "複数ルート学習時にOSPFとRIP両方がある場合どちらが優先されますか。", "c": {"A": "RIP", "B": "OSPF", "C": "Static", "D": "ランダム", "E": "両方登録"}, "answer": "B", "sc": 1, "exp": "OSPF AD110 < RIP AD120。"},
        {"id": 19, "q": "スタティックルートの設定コマンドとして正しいものはどれですか。", "c": {"A": "router static", "B": "ip route <net> <mask> <nh|if>", "C": "route ip", "D": "network static", "E": "ip routing static"}, "answer": "B", "sc": 1, "exp": "ip route コマンド。"},
        {"id": 20, "q": "ルーティングテーブルで直接接続ルートのコードはどれですか。", "c": {"A": "S", "B": "C", "C": "R", "D": "O", "E": "D"}, "answer": "B", "sc": 1, "exp": "Connected = C。"},
        {"id": 21, "q": "浮动static（backup static）の説明として正しいものはどれですか。", "c": {"A": "ADを上げてバックアップ", "B": "メトリックのみ変更", "C": "OSPF必須", "D": "IF不要", "E": "自動アドバタイズ"}, "answer": "A", "sc": 1, "exp": "ip route ... 250 等でADを上げ冗長化。"},
        {"id": 22, "q": "メトリックとADの違いとして正しいものはどれですか。（2つ選択）", "c": {"A": "ADはプロトコル間", "B": "メトリックはプロトコル内", "C": "同じ意味", "D": "AD=メトリック", "E": "両方MAC"}, "answer": "A、B", "exp": "ADで情報源選択後、メトリックでベストパス。"},
        {"id": 23, "q": "サマリールート（集約）の効果として正しいものはどれですか。", "c": {"A": "テーブル肥大", "B": "ルーティング更新増加", "C": "テーブルエントリ削減", "D": "AD低下", "E": "MAC学習"}, "answer": "C", "sc": 1, "exp": "複数ネットワークを1プレフィックスに集約。"},
        {"id": 24, "q": "図のネットワークでホストAがサーバと通信できない原因はどれですか。（3つ選択）", "c": {"A": "R1に192.168.96/27ルートなし", "B": "R2デフォルト不正", "C": "R1デフォルト向けNH到達不可", "D": "VLAN不一致", "E": "MAC不一致", "F": "R3に適切なルートなし"}, "answer": "B、C、F", "exp": "経路欠落/NH到達性/デフォルト設定問題（設問図参照）。"},
        {"id": 25, "q": "ip default-network コマンドの効果として正しいものはどれですか。", "c": {"A": "ホストGW設定", "B": "条件付きデフォルト生成", "C": "OSPFのみ", "D": "IF shutdown", "E": "MAC削除"}, "answer": "A", "sc": 1, "exp": "classful環境でデフォルト候補をマーク（レガシー）。"},
        {"id": 26, "q": "EIGRPルートとStaticルートが共存するとき優先されるのはどれですか（同一宛先・通常のAD）。", "c": {"A": "Static(AD1)", "B": "EIGRP(AD90)", "C": "RIP", "D": "両方", "E": "OSPF"}, "answer": "A", "sc": 1, "exp": "Administrative Distanceが小さいStatic(1)がEIGRP(90)より優先。"},
        {"id": 27, "q": "最長一致で10.1.1.1宛を転送するルートとして選ばれるのはどれですか。", "c": {"A": "10.0.0.0/8", "B": "10.1.0.0/16", "C": "10.1.1.0/24", "D": "0.0.0.0/0", "E": "172.16.0.0/16"}, "answer": "C", "sc": 1, "exp": "/24が最長一致。"},
        {"id": 28, "q": "ルート集約後も個別サブネットへ到達できる条件はどれですか。", "c": {"A": "クラスfulのみ", "B": "CIDRで包含関係", "C": "MAC一致", "D": "VTP", "E": "STP"}, "answer": "B", "sc": 1, "exp": "集約プレフィックスが下位を包含。"},
        {"id": 29, "q": "show ip route 出力で [110/20] の110が示すものはどれですか。", "c": {"A": "メトリック", "B": "AD", "C": "ホップ", "D": "MTU", "E": "VLAN"}, "answer": "B", "sc": 1, "exp": "[AD/メトリック] 形式。"},
        {"id": 30, "q": "スタティックルートで outgoing interface を指定する利点はどれですか。", "c": {"A": "NH解決不要（P2P）", "B": "AD自動0", "C": "OSPF自動", "D": "MAC固定", "E": "VTP"}, "answer": "A", "sc": 1, "exp": "ポイントツーポイントではNHなし指定可。"},
        {"id": 31, "q": "ルーティングループを防ぐ仕組みとして距離ベクトルで使われるのはどれですか。", "c": {"A": "分割ホライズン/ poison reverse", "B": "PortFast", "C": "VTP", "D": "EtherChannel", "E": "HSRP"}, "answer": "A", "sc": 1, "exp": "RIP等のループ防止。"},
        {"id": 32, "q": "複数Equal-costパスがある場合Ciscoルータの動作はどれですか。", "c": {"A": "1本のみ使用", "B": "ECMPで負荷分散", "C": "破棄", "D": "STP", "E": "VTP"}, "answer": "B", "sc": 1, "exp": "同一メトリック複数パスを並行利用可。"},
        {"id": 33, "q": "172.16.10.0/24 をEIGRPで学習しているルータに静的より優先させたい場合のAD操作はどれですか。", "c": {"A": "static ADを上げる", "B": "EIGRP ADを上げる", "C": "MAC変更", "D": "VLAN", "E": "shutdown"}, "answer": "A", "sc": 1, "exp": "floating static 等でAD調整。"},
        {"id": 34, "q": "サブネット 192.168.21.144/28 等へのルート集約表現として適切なのはどれですか。", "c": {"A": "192.168.21.0/24", "B": "192.168.21.128/27", "C": "192.168.0.0/16", "D": "10.0.0.0/8", "E": "172.16.0.0/12"}, "answer": "B", "sc": 1, "exp": "複数サブネットを包含する最小集約（設問表）。"},
        {"id": 35, "q": "ホストAから192.168.21.90へ通信するために必要なルータ上の情報はどれですか。", "c": {"A": "該当プレフィックスへのルート", "B": "MACのみ", "C": "VTP", "D": "STP", "E": "PortFast"}, "answer": "A", "sc": 1, "exp": "宛先ネットワークへの有効ルートが必要。"},
        {"id": 36, "q": "Gateway of last resort が設定されていることを示す show ip route の表示はどれですか。", "c": {"A": "G", "B": "*", "C": "S*", "D": "C*", "E": "R*"}, "answer": "A", "sc": 1, "exp": "末尾にGateway of last resort is ... 表示。"},
    ],
)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, data in [("chapter05.json", CH5), ("chapter08.json", CH8)]:
        (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(name, len(data["questions"]), "questions")
