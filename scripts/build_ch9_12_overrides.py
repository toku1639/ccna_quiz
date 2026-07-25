# -*- coding: utf-8 -*-
"""Build data/ch9_12_overrides.json from verified ccna_images (ch9-12)."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "ch9_12_overrides.json"


def ent(ch, qid, question, choices, select_count=None, qtype=None, image_note=None):
    o = {"question": question, "choices": choices}
    if select_count is not None:
        o["selectCount"] = select_count
    if qtype:
        o["type"] = qtype
    if image_note:
        o["imageNote"] = image_note
    return f"{ch}-{qid}", o


rows = []

# --- Chapter 9 OSPF (Q7-44); Q1-6 in build_ch9_12 OVERRIDES ---
rows += [
    ent(9, 7, "OSPFで使用されるパケットを選択してください。（5つ選択）", {
        "A": "Hello", "B": "LSAck", "C": "Query", "D": "Update", "E": "DBD", "F": "LSR", "G": "LSU", "H": "Reply",
    }, 5),
    ent(9, 8, "OSPF Helloパケットがネットワーク上に送信されるときの宛先IPアドレスは次のどれですか。", {
        "A": "254.0.0.5", "B": "223.0.0.6", "C": "224.0.0.5", "D": "192.168.0.6", "E": "254.0.0.6",
    }, 1),
    ent(9, 9, "OSPFのルータIDの説明として正しいものを選択してください。（3つ選択）", {
        "A": "同じルーティングポリシーを持つルータのグループIDである",
        "B": "管理者が任意に設定することも、インターフェイスのアドレスを使って動的に割り当てることもできる",
        "C": "ルータIDはOSPFネイバーと一致する必要がある",
        "D": "エリアが異なる場合でも重複しないように割り当てる必要がある",
        "E": "Helloパケットを交換してネイバー関係を確立する際に決定する",
        "F": "タイプ1のルータLSAで使用される",
        "G": "ルータIDは16ビット値である",
    }, 3),
    ent(9, 10, "OSPFのルータIDを決定するときの優先順位として正しいものは次のどれですか。", {
        "A": "アクティブな物理インターフェイスの最大IPアドレス → router-idコマンド → 論理インターフェイスの最大IPアドレス",
        "B": "router-idコマンド → アクティブな物理インターフェイスの最小IPアドレス → 論理インターフェイスの最小IPアドレス",
        "C": "router-idコマンド → 論理インターフェイスの最大IPアドレス → アクティブな物理インターフェイスの最大IPアドレス",
        "D": "論理インターフェイスの最小IPアドレス → アクティブな物理インターフェイスの最小IPアドレス → router-idコマンド",
        "E": "アクティブな物理インターフェイスの最大IPアドレス → 論理インターフェイスの最大IPアドレス → router-idコマンド",
    }, 1),
    ent(9, 11, "RT1はOSPFプロセスでrouter-idコマンドを設定していません。次の出力を参照し、RT1のルータIDを選択してください。", {
        "A": "10.15.15.1", "B": "172.16.10.1", "C": "192.168.1.1", "D": "192.168.2.1", "E": "192.168.3.1",
    }, 1),
    ent(9, 12, "図のようなマルチアクセスネットワークでOSPFを構成しています。RT1がインターフェイスからLSAを送信するときの宛先アドレスは次のどれですか。", {
        "A": "224.0.0.1", "B": "224.0.0.2", "C": "255.255.255.255", "D": "224.0.0.5", "E": "224.0.0.6",
    }, 1),
    ent(9, 13, "OSPFでDRおよびBDRが選出されるネットワークタイプは次のどれですか。（2つ選択）", {
        "A": "ブロードキャスト", "B": "NBMA", "C": "ポイントツーポイント", "D": "ポイントツーマルチポイント",
        "E": "ポイントツーマルチポイントノンブロードキャスト",
    }, 2),
    ent(9, 14, "図のようなネットワークで6台のルータをOSPFのエリア0で構成しています。各インターフェイスのOSPFプライオリティ値はデフォルトのままで、図中のアドレスはルータIDを示しています。このとき、DRに選出される可能性が高いのはどのルータですか。（2つ選択）", {
        "A": "RT1", "B": "RT2", "C": "RT3", "D": "RT4", "E": "RT5", "F": "RT6",
    }, 2),
    ent(9, 15, "図のようなネットワークでOSPFを設定しています。RouterAがダウンした場合、次に選ばれるDRとBDRの組み合わせとして正しいものは次のどれですか。", {
        "A": "DR：RouterB、BDR：RouterE",
        "B": "DR：RouterB、BDR：RouterC",
        "C": "DR：RouterE、BDR：RouterB",
        "D": "DR：RouterB、BDR：RouterCとRouterDとRouterE",
        "E": "DR：RouterB、BDR：なし",
    }, 1),
    ent(9, 16, "図を参照し、RT1とRT3間でOSPFのネイバー関係が確立できない原因と考えられるものを選択してください。（2つ選択）", {
        "A": "RT1とRT2をDRとBDRに選出しているため、RT3とはネイバー関係を確立していない",
        "B": "シングルエリアOSPFであるため、エリア0（バックボーンエリア）以外のエリアIDに設定する必要がある",
        "C": "OSPFのプロセスIDが同じ値に設定されていない",
        "D": "HelloおよびDeadタイマーが同じ値に設定されていない",
        "E": "アドミニストレーティブディスタンスが同じ値に設定されていない",
        "F": "RT1とRT3は異なるエリアに設定されている",
    }, 2),
    ent(9, 17, "OSPF Helloパケットに含まれない情報は次のどれですか。", {
        "A": "ルータID", "B": "プロセスID", "C": "サブネットマスク", "D": "エリアID",
        "E": "DRとBDRのIPアドレス", "F": "Hello/Deadインターバル",
    }, 1),
    ent(9, 18, "OSPFネイバーを確立するためにネイバーと一致させる必要がある値は次のどれですか。（3つ選択）", {
        "A": "K値", "B": "プロセスID", "C": "Hello/Deadインターバル", "D": "OSPFプライオリティ",
        "E": "認証パスワード", "F": "エリアID", "G": "ルータID",
    }, 3),
    ent(9, 19, "①～⑦の説明に該当するOSPFの状態を、次の選択肢から選択してください。", {
        "A": "EXSTART状態", "B": "2WAY状態", "C": "FULL状態", "D": "INIT状態",
        "E": "EXCHANGE状態", "F": "DOWN状態", "G": "LOADING状態",
    }, 7, "ordered", "①F ②D ③B ④A ⑤E ⑥G ⑦C"),
    ent(9, 20, "あるルータにOSPFの設定をしています。このルータはDRとして動作させる予定です。show ip ospf neighborコマンドを実行した際に、ネイバーとの間でどのような状態になっていれば、DRとして動作していると判断できますか。", {
        "A": "2WAY", "B": "EXSTART", "C": "EXCHANGE", "D": "LOADING", "E": "FULL",
    }, 1),
    ent(9, 21, "CiscoルータでOSPFルーティングプロトコルを使用するとき、OSPFコストを求めるために使用するパラメータは次のどれですか。", {
        "A": "帯域幅と遅延", "B": "インターフェイスの信頼性と遅延", "C": "インターフェイスの信頼性",
        "D": "帯域幅とMTU", "E": "帯域幅",
    }, 1),
    ent(9, 22, "OSPFのメトリックの説明として正しいものを選択してください。", {
        "A": "帯域幅、遅延の積に256を掛けた値を使用する",
        "B": "デフォルトでは、100Mbpsのインターフェイスのメトリックは1である",
        "C": "デフォルトでは、100Mbpsのインターフェイスのメトリックは10である",
        "D": "ローカルルータから宛先ネットワークの間の最小帯域幅を使用する",
        "E": "ローカルルータから宛先ネットワークまでに経由するルータの数を使用する",
    }, 1),
    ent(9, 23, "次の出力を参照し、説明が正しいものを選択してください。（2つ選択）", {
        "A": "172.16.1.0の「1564」はOSPFコストを示している",
        "B": "172.16.1.0の「110」はOSPFプライオリティを示している",
        "C": "show ip route ospfコマンドの出力である",
        "D": "ルータIDは手動設定していない場合3.3.3.3になる",
        "E": "Serial0/0インターフェイスのIPアドレスは172.16.3.1である",
        "F": "OSPFネイバーのルータIDは172.16.3.1である",
    }, 2),
    ent(9, 24, "図のネットワークにおいて、R1とR2ではOSPFが動作しています。このとき、R1で受信した10.10.100.64/26宛のパケットは、どのように処理されますか。R1のルーティングテーブルの出力を参照し、正しいものを選択してください。", {
        "A": "インターフェイスGi1/2からのみ送信する",
        "B": "インターフェイスGi1/0からのみ送信する",
        "C": "インターフェイスGi1/1からのみ送信する",
        "D": "インターフェイスGi1/1とGi1/0で負荷分散して送信する",
        "E": "スタティックルートを使用して送信する",
    }, 1),
    ent(9, 25, "次の出力はR1のルーティングテーブルを表示しています。R1が10.10.100.200宛のパケットを受信した場合、使用するルートのメトリックは次のどれですか。", {
        "A": "1", "B": "90", "C": "110", "D": "3104439", "E": "1563",
    }, 1),
    ent(9, 26, "OSPFネットワークタイプを確認することができるコマンドは次のどれですか。", {
        "A": "show ip ospf interface", "B": "show ospf network", "C": "show ip ospf interface type",
        "D": "show ip ospf neighbor", "E": "show ip ospf",
    }, 1),
    ent(9, 27, "PPPが設定されたシリアルインターフェイスでOSPFを有効にしました。このOSPFのネットワークタイプは次のどれですか。", {
        "A": "ポイントツーポイント", "B": "ブロードキャスト", "C": "NBMA",
        "D": "ポイントツーマルチポイント", "E": "ポイントツーマルチポイントノンブロードキャスト",
    }, 1),
    ent(9, 28, "あるルータでOSPFを次のように設定しました。このOSPFのネットワークタイプは次のどれですか。", {
        "A": "ポイントツーポイント", "B": "NBMA", "C": "ポイントツーマルチポイント",
        "D": "ポイントツーマルチポイントノンブロードキャスト", "E": "ブロードキャスト",
    }, 1),
    ent(9, 29, "次の出力を参照して、説明が正しいものを選択してください。", {
        "A": "OSPFのネットワークタイプはポイントツーポイントである",
        "B": "Helloインターバルは10秒、Deadインターバルは40秒である",
        "C": "ネイバー関係のルータは5つである",
        "D": "このインターフェイスのアドレスは10.10.100.1である",
        "E": "BDRのルータIDは10.10.1.2である",
    }, 1),
    ent(9, 30, "RT2に設定したループバックインターフェイスの説明として適切なものを選択してください。（2つ選択）", {
        "A": "RT2のOSPFルーティングプロセスが安定する",
        "B": "RT2のルータIDが10.0.0.2になる",
        "C": "RT2はDRに選出される",
        "D": "RT2は実際にLo0インターフェイスからデータを転送する",
        "E": "RT2からアドバタイズするルートのメトリックを減らすことができる",
    }, 2),
    ent(9, 31, "あるルータでOSPFが動作しています。ルータIDを変更する必要があるため、router-idコマンドを実行しましたが、ルータIDは物理インターフェイスのアドレスのままでした。ルータIDを変更する方法として適切なものは次のどれですか。ただし、ルータが提供している他のサービスへの影響を最小限にする必要があります。", {
        "A": "ルータを再起動する", "B": "OSPFを再起動する",
        "C": "OSPFが動作しているインターフェイスをいったんshutdownし、その後no shutdownを実行する",
        "D": "ループバックインターフェイスを新規に作成し、IPアドレスを割り当てる",
        "E": "ルータIDは一度決定すると変更できない",
    }, 1),
    ent(9, 32, "図の構成でOSPFを設定する必要があります。このとき、R2の設定として正しいものを選択してください。（2つ選択）", {
        "A": "router ospf 1\n network 172.16.2.32 0.0.0.31 area 0\n network 172.16.2.160 0.0.0.3 area 0\n network 2.2.2.2 0.0.0.0 area 0",
        "B": "router ospf 1\n network 172.16.0.0 255.255.0.0 area 0\n network 2.2.2.2 255.0.0.0 area 0",
        "C": "router ospf 1\n network 172.16.0.0 0.0.255.255 area 0\n network 2.2.2.2 0.0.0.0 area 0",
        "D": "router ospf 1\n network 172.16.2.32 255.255.255.224 area 0\n network 172.16.2.34 255.255.255.224 area 0\n network 172.16.2.160 255.255.255.224 area 0\n network 2.2.2.2 255.255.255.255 area 0",
        "E": "router ospf 1\n network 172.16.2.32 0.0.0.31 area 0\n network 172.16.2.64 0.0.0.31 area 0\n network 172.16.2.160 0.0.0.3 area 0\n network 2.2.2.2 0.0.0.0 area 0",
    }, 2),
    ent(9, 33, "ルータのインターフェイスに直接OSPFを設定しようとしています。このとき必要なパラメータは次のどれですか。（2つ選択）", {
        "A": "ワイルドカードマスク", "B": "ルータID", "C": "プライオリティ", "D": "エリアID", "E": "プロセスID",
    }, 2),
    ent(9, 34, "図を参照し、RT1がOSPFでデフォルトルートをアドバタイズするためのコマンドを選択してください。", {
        "A": "RT1(config)#router ospf 1\nRT1(config-router)#network 100.0.0.0 0.0.0.3 area 10\nRT1(config-router)#default-network 100.0.0.0",
        "B": "RT1(config)#router ospf 1\nRT1(config-router)#default-information originate",
        "C": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#router ospf 1\nRT1(config-router)#default-information originate",
        "D": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#interface serial 0/0/0\nRT1(config-if)#default-information originate",
        "E": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#interface serial 0/0/0\nRT1(config-if)#ip ospf 1 area 10",
    }, 1),
    ent(9, 35, "図のようなネットワークがあります。クライアントがインターネットにアクセスできるように、R1でデフォルトルートをOSPFルートとして通知するよう設定しました。しかし、サイトAのクライアントはインターネットにアクセスできません。出力を参照し、問題の解決方法として正しいものを選択してください。", {
        "A": "R1のGi1/0インターフェイスでip summary-addressコマンドを実行する",
        "B": "R1でip route 0.0.0.0 0.0.0.0 10.10.1.2コマンドを実行する",
        "C": "R1でip route 0.0.0.0 0.0.0.0 10.0.0.1コマンドを実行する",
        "D": "R2でdefault-information originateコマンドを実行する",
        "E": "R2でip route 0.0.0.0 0.0.0.0 10.10.1.1コマンドを実行する",
    }, 1),
    ent(9, 36, "OSPFルーティングプロトコルで、宛先ネットワークに対するロードバランシングを制御することができるコマンドは次のどれですか。（2つ選択）", {
        "A": "(config-if)#clock rate", "B": "(config-if)#bandwidth", "C": "(config-if)#ip ospf cost",
        "D": "(config-if)#ip ospf priority", "E": "(config-router)#distance ospf",
    }, 2),
    ent(9, 37, "ルータ自身のOSPFルータIDを確認することができるコマンドは次のどれですか。（4つ選択）", {
        "A": "show ip protocols", "B": "show ip ospf neighbor", "C": "show ip ospf interface",
        "D": "show ip route ospf", "E": "show ip ospf router-id", "F": "show ip ospf database", "G": "show ip ospf",
    }, 4),
    ent(9, 38, "次の出力を参照し、説明が正しいものを選択してください。（2つ選択）", {
        "A": "2つのEthernetインターフェイスではDR選出が行われている最中である",
        "B": "ネイバー192.168.1.2はDROTHERである",
        "C": "Core-Roは複数のマルチアクセスネットワークに接続している",
        "D": "Core-RoはDRに選出されている",
        "E": "ネイバー2.2.2.2がダウンした場合、Core-RoがDRになる",
        "F": "ネイバー2.2.2.2にip ospf priorityコマンドが設定され、DRに選出されている",
        "G": "ネイバー3.3.3.3のEthernet0/1インターフェイスにはIPアドレス172.16.1.34が割り当てられている",
    }, 2),
    ent(9, 39, "OSPFルータのインターフェイスからHelloメッセージが送信されるのを防ぐことができる機能は次のどれですか。", {
        "A": "仮想リンク", "B": "ネイバー指定", "C": "OSPFエリア", "D": "OSPFプライオリティ", "E": "パッシブインターフェイス",
    }, 1),
    ent(9, 40, "OSPFでサポートしている認証タイプとして適切な選択肢は次のどれですか。", {
        "A": "プレーンテキスト認証", "B": "MD5認証", "C": "プレーンテキスト認証とMD5認証",
        "D": "Null認証", "E": "認証はサポートしていない",
    }, 1),
    ent(9, 41, "図のようなネットワークにおいて、RT1とRT2間で適切なネイバー関係を形成できません。この問題を解決するための方法として正しいものは次のどれですか。（2つ選択）", {
        "A": "RT1のOSPFコストを1522に設定する", "B": "OSPFエリアを0に変更する",
        "C": "サブネットマスクを255.255.255.252に変更する", "D": "RT1のMTUサイズを1500に設定する",
        "E": "RT1でip ospf mtu-ignoreコマンドを設定する",
    }, 2),
    ent(9, 42, "IPv6ネットワークで使用されるリンクステートルーティングプロトコルは次のどれですか。", {
        "A": "OSPFv3", "B": "OSPF for IPv6", "C": "RIPng", "D": "OSPFv2", "E": "OSPFv6",
    }, 1),
    ent(9, 43, "OSPFv3の特徴として正しいものを選択してください。（3つ選択）", {
        "A": "OSPFパケットの認証にはIPsecを使用する",
        "B": "OSPFv3パケットの宛先IPアドレスには、リンクローカルアドレスを使用する",
        "C": "IPv6ヘッダのネクストヘッダには89を使用する",
        "D": "マルチアクセスネットワークでDR/BDRの選出を必要としない",
        "E": "大規模ネットワークにおいてもエリアによる階層型ネットワークを必要としない",
        "F": "OSPFv3のルータIDは、IPv6リンクローカルアドレスを使用する",
        "G": "新しく2つのLSAを定義している",
    }, 3),
    ent(9, 44, "OSPFv3の基本設定で使用されるコマンドは次のどれですか。（3つ選択）", {
        "A": "(config)#router ipv6 ospf <process-id>\n(config-router)#network <address> <wildcard> area <area-id>",
        "B": "(config-if)#ipv6 ospf <process-id> area <area-id>",
        "C": "(config-router)#router-id <router-id>",
        "D": "(config-router)#ipv6 ospf interface <interface> area <area-id>",
        "E": "(config)#ipv6 router ospf <process-id>",
        "F": "(config-if)#ipv6 address ...",
    }, 3),
]

# Chapter 10 ACL Q7-22 (+ Q1-6 in base OVERRIDES)
rows += [
    ent(10, 6, "アクセスリストの説明として正しいものは次のどれですか。", {
        "A": "ルータを通過するパケットをフィルタリング対象とする",
        "B": "アクセスリストを作成するときの番号は自由に決めることができる",
        "C": "標準ACLと拡張ACLを、1つのインターフェイスの同じ方向に適用することができる",
        "D": "アクセスリストの末尾にdenyステートメントを作成し、不要なトラフィックをフィルタリングする必要がある",
        "E": "既存のアクセスリストにステートメントを追加すると、先頭に挿入される",
    }, 1),
    ent(10, 7, "アクセスリストの条件として使用されるワイルドカードマスクの説明として正しいものは次のどれですか。（2つ選択）", {
        "A": "1を指定するとIPアドレスの対応するビットの値をチェックする",
        "B": "アドレスのどの部分を読み取るかを指定するための情報である",
        "C": "48ビットのビット列を10進数で表記する",
        "D": "特定のホストを指定する場合、ワイルドカードマスクはすべて1を設定する",
        "E": "ワイルドカードマスクを使用すると複数のステートメントを1つに集約することができる",
    }, 2),
    ent(10, 8, "次の①～③の条件に該当するIPアドレスとワイルドカードマスク、またはキーワードを選択してください。", {
        "A": "deny", "B": "any", "C": "172.16.1.0 0.0.0.255", "D": "172.16.1.0 255.255.255.0",
        "E": "host 192.168.1.100", "F": "0.0.0.0 0.0.0.0", "G": "192.168.1.100 host",
    }, 3, "mapping", "①E ②C ③B"),
    ent(10, 9, "172.16.2.0/24のサブネットからのパケットを許可するアクセスリストのステートメントを選択してください。", {
        "A": "access-list 1 permit 172.16.2.0 255.255.255.0",
        "B": "access-list 10 permit 172.16.2.0 0.0.0.255",
        "C": "access-list 99 deny 172.16.2.0 0.0.0.255",
        "D": "access-list 100 permit 172.16.2.0 0.0.0.255",
        "E": "access-list 1 deny 172.16.2.0 0.0.0.255",
    }, 1),
    ent(10, 10, "アクセスリストをインターフェイスに適用するためのコマンドは次のどれですか。", {
        "A": "(config-if)#ip access-group <acl-number> { in | out }",
        "B": "(config-if)#access-list ip <acl-number> { in | out }",
        "C": "(config-if)#ip access-list <acl-number> { in | out }",
        "D": "(config)#ip access-group <acl-number> { in | out }",
        "E": "(config)#access-list <acl-number> interface <interface> { in | out }",
    }, 1),
    ent(10, 11, "図のようなネットワークにおいて、サブネット172.16.30.0/24上のホストからのパケットのみS0/0インターフェイスから転送できないようにするための設定を選択してください。", {
        "A": "R1(config)#access-list 99 deny 172.16.30.0 0.0.0.255\nR1(config)#access-list 99 permit 0.0.0.0 255.255.255.255\nR1(config)#interface serial0/0\nR1(config-if)#ip access-group 99 in",
        "B": "R1(config)#access-list 1 permit 172.16.30.0 0.0.0.255\nR1(config)#access-list 1 deny any\nR1(config)#interface serial0/0\nR1(config-if)#ip access-group 1 out",
        "C": "R1(config)#access-list 10 deny 172.16.30.0 0.0.255.255\nR1(config)#access-list 10 permit 0.0.0.0 255.255.255.255\nR1(config)#interface fastethernet0/0\nR1(config-if)#ip access-group 10 in",
        "D": "R1(config)#access-list 99 deny 172.16.30.0 0.0.0.255\nR1(config)#access-list 99 permit any\nR1(config)#interface serial0/0\nR1(config-if)#ip access-group 99 out",
        "E": "R1(config)#access-list 1 deny 172.16.30.0 0.0.0.255\nR1(config)#access-list 1 permit 172.16.20.0 0.0.0.255\nR1(config)#interface fastethernet0/0\nR1(config-if)#ip access-group 1 in",
    }, 1),
    ent(10, 12, "サブネット172.16.11.96/27上の、最初と最後のアドレスを除くホストからのパケットを拒否するための標準アクセスリスト10を設定しましたが、要件を満たしません。アクセスリストのステートメントをどのような順番に並び替える必要がありますか。", {
        "A": "③ → ④ → ② → ①", "B": "④ → ① → ② → ③", "C": "① → ③ → ④ → ②", "D": "② → ① → ④ → ③",
    }, 1),
    ent(10, 13, "番号付き拡張IPアクセスリストのステートメントを作成するとき、指定する条件の順番が正しいものを選択してください。", {
        "A": "送信元IPアドレス → 宛先IPアドレス → プロトコル → 送信元ポート → 宛先ポート",
        "B": "送信元IPアドレス → 送信元ポート → 宛先IPアドレス → 宛先ポート → プロトコル",
        "C": "プロトコル → 送信元IPアドレス → 送信元ポート → 宛先IPアドレス → 宛先ポート",
        "D": "宛先IPアドレス → 宛先ポート → 送信元IPアドレス → 送信元ポート → プロトコル",
        "E": "プロトコル → 宛先IPアドレス → 送信元IPアドレス → 宛先ポート → 送信元ポート",
    }, 1),
    ent(10, 14, "図のようなネットワークにおいて、内部ネットワークからインターネットへの通信はWebブラウザを使用したWebアクセスのみ許可し、それ以外のすべてのパケットをフィルタリングしたい。要件を満たすアクセスリストの設定を選択してください。（2つ選択）", {
        "A": "access-list 100 permit tcp 192.168.100.64 0.0.0.15 any eq 80",
        "B": "access-list 100 permit tcp 192.168.100.64 0.0.0.31 0.0.0.0 255.255.255.255 eq 80",
        "C": "interface serial0/0\naccess-group 100 in",
        "D": "access-list 100 permit udp 192.168.100.64 0.0.0.31 any eq 80",
        "E": "access-list 100 permit tcp 192.168.100.64 0.0.0.31 any eq 80",
        "F": "interface serial0/0\nip access-group 100 out",
    }, 2),
    ent(10, 15, "172.16.0.0/24と172.16.1.0/24のサブネットからサーバ172.16.24.100へのTelnet接続のみを拒否するためにアクセスリストを作成しました。追加すべきステートメントは次のどれですか。", {
        "A": "access-list 100 permit tcp any any",
        "B": "access-list 100 deny tcp 172.16.1.0 0.0.0.255 host 172.16.24.100 eq 23",
        "C": "access-list 101 permit ip any any",
        "D": "access-list 100 deny tcp 172.16.1.0 0.0.0.255 host 172.16.24.100 eq 20",
        "E": "access-list 100 permit ip any any",
    }, 1),
    ent(10, 16, "図のようなネットワークにおいて、サーバ172.31.5.5/27へのpingを拒否し、それ以外のアクセスを許可するためのアクセスリストを選択してください。", {
        "A": "access-list 100 deny icmp any host 172.31.5.5\naccess-list 100 permit ip any any\ninterface fastethernet 1\nip access-group 100 in",
        "B": "access-list 100 deny icmp any host 172.31.5.5\naccess-list 100 permit ip any any\ninterface fastethernet 1\nip access-group 100 out",
        "C": "access-list 100 deny tcp any host 172.31.5.5\naccess-list 100 permit ip any any\ninterface fastethernet 1\nip access-group 100 in",
        "D": "access-list 100 deny icmp host 172.31.5.5 any\naccess-list 100 permit ip any any\ninterface fastethernet 1\nip access-group 100 in",
        "E": "access-list 100 deny icmp host 172.31.5.5 any\naccess-list 100 permit ip any any\ninterface fastethernet 0\nip access-group 100 out",
    }, 1),
    ent(10, 17, "図のようなネットワークにおいて、192.168.20.0/26と192.168.10.0/26間の通信でTCPポート25と80のトラフィックを拒否し、その他を送信したいが要件どおりに動作しません。解決方法として適切なものを選択してください。（2つ選択）", {
        "A": "ACL100の最初に「permit ip any any」の条件を追加する",
        "B": "ACL100の最後に「permit ip any any」の条件を追加する",
        "C": "ACL100の送信元と宛先のアドレスの値を入れ替える",
        "D": "ACL100をR2のGi1/0のアウトバウンドに割り当てる",
        "E": "ACL100をR1のGi1/0のインバウンドに割り当てる",
    }, 2),
    ent(10, 18, "図のようなネットワークにおいて、PC1からR1への任意のインターフェイスへのSSHアクセスを拒否し、それ以外のアクセスは許可したい。要件を満たすアクセスリストを選択してください。", {
        "A": "access-list 100 deny tcp host 172.16.1.100 host 172.16.1.1 eq 22\naccess-list 100 permit ip any any\ninterface GigabitEthernet1/0\nip access-group 100 in",
        "B": "access-list 100 deny tcp host 172.16.1.100 host 172.16.1.1 eq 22\naccess-list 100 permit ip any any\ninterface GigabitEthernet1/0\nip access-group 100 out",
        "C": "access-list 100 deny tcp host 172.16.1.100 host 172.16.1.1 eq 23\naccess-list 100 permit ip any any\ninterface GigabitEthernet1/0\nip access-group 100 in",
        "D": "access-list 100 deny tcp host 172.16.1.100 any eq 22\naccess-list 100 permit ip any any\ninterface GigabitEthernet1/0\nip access-group 100 out",
        "E": "access-list 100 deny tcp host 172.16.1.100 any eq 22\naccess-list 100 permit ip any any\nline vty 0 4\naccess-class 100 in",
        "F": "access-list 100 deny tcp host 172.16.1.100 any eq 23\naccess-list 100 permit ip any any\nline vty 0 4\naccess-class 100 in",
    }, 1),
    ent(10, 19, "あるルータにアクセスリストを割り当てましたが、受信したすべてのトラフィックの転送が許可されてしまいます。原因として最も考えられることは次のどれですか。（2つ選択）", {
        "A": "該当するpermit文の定義範囲が狭すぎる",
        "B": "該当するpermit文の定義範囲が広すぎる",
        "C": "該当するdeny文の定義範囲が広すぎる",
        "D": "該当するpermit文がアクセスリストの最初に記述されている",
        "E": "該当するdeny文がアクセスリストの最初に記述されている",
    }, 2),
    ent(10, 20, "192.168.1.1/24ホストからWebサーバ172.16.1.1へのWeb通信を許可するアクセスリストを、Webサーバ接続用インターフェイスのインバウンドに割り当てたい。要件を満たすステートメントは次のどれですか。", {
        "A": "access-list 100 permit tcp host 192.168.1.1 host 172.16.1.1 eq 80",
        "B": "access-list 100 permit tcp host 172.16.1.1 eq 80 host 192.168.1.1",
        "C": "access-list 100 permit tcp host 192.168.1.1 eq 80 host 172.16.1.1",
        "D": "access-list 100 permit tcp host 172.16.1.1 host 192.168.1.1 eq 80",
    }, 1),
    ent(10, 21, "次の出力を参照し、1行目に172.16.1.1からサーバ（192.168.1.100）へのトラフィックを許可するステートメントを追加するために必要なコマンドを選択してください。（2つ選択）", {
        "A": "Router(config)#access-list extended TEST",
        "B": "Router(config-ext-nacl)#permit ip host 172.16.1.1 host 192.168.1.100",
        "C": "Router(config-ext-nacl)#permit 5 ip host 172.16.1.1 host 192.168.1.100",
        "D": "Router(config)#ip access-list TEST",
        "E": "Router(config)#ip access-list extended TEST",
        "F": "Router(config-ext-nacl)#5 permit ip host 172.16.1.1 host 192.168.1.100",
    }, 2),
    ent(10, 22, "作成したすべてのアクセスリストの内容を確認するためのコマンドは次のどれですか。", {
        "A": "show access-lists", "B": "show access-lists all", "C": "show access-lists 1",
        "D": "show ip access-lists all", "E": "show access-lists detail",
    }, 1),
]

# Chapter 11 IPv6 Q3-29 (Q1-2 in base)
rows += [
    ent(11, 3, "IPv6ヘッダに新しく追加されたフィールドは次のどれですか。", {
        "A": "ネクストヘッダ", "B": "チェックサム", "C": "トラフィッククラス", "D": "フローラベル", "E": "フロー制御",
    }, 1),
    ent(11, 4, "IPv4のTTLフィールドに相当するIPv6のフィールドは次のどれですか。", {
        "A": "フローラベル", "B": "トラフィッククラス", "C": "ホップリミット", "D": "パケットカウント", "E": "タイプ",
    }, 1),
    ent(11, 5, "IPv6で用いられるアドレスタイプは次のどれですか。（3つ選択）", {
        "A": "ユニキャスト", "B": "エニーキャスト", "C": "ローカルキャスト", "D": "ブロードキャスト", "E": "マルチキャスト",
    }, 3),
    ent(11, 6, "IPv6アドレスの各フィールドは何ビットで区切られますか。", {
        "A": "4", "B": "8", "C": "16", "D": "24", "E": "32",
    }, 1),
    ent(11, 7, "IPv6アドレスの説明として正しいものは次のどれですか。（3つ選択）", {
        "A": "先頭から64ビットは動的に作成されたインターフェイスIDである",
        "B": "ユニキャストアドレスはサブネットワークとインターフェイスIDで構成される",
        "C": "1つのインターフェイスに複数種類のIPv6アドレスを割り当てることができる",
        "D": "IPv6アドレスは128ビット長で16進数表記である",
        "E": "IPv6インターフェイスはリンクローカルアドレスを持つ",
        "F": "クラスAのIPv6アドレスの先頭は必ず0から始まる",
    }, 3),
    ent(11, 8, "IPv6アドレスの表記方法として正しいものを選択してください。（2つ選択）", {
        "A": "16進数のアルファベットA～Fは大文字で表記しなければならない",
        "B": "128ビットすべて0のアドレスは「::」と省略することができる",
        "C": "0が連続する複数のフィールドは、何回でも「::」で省略することができる",
        "D": "各フィールドの先頭にある0は省略可能である",
        "E": "アドレスは8つの16ビットグループに分割され、それぞれを「:」で区切り16進数で表記する",
    }, 2),
    ent(11, 9, "IPv6ユニキャストアドレスの説明として正しいものを選択してください。（2つ選択）", {
        "A": "リンクローカルアドレスはFE00::/10で始まる",
        "B": "グローバルアドレスは2000::/3で始まる",
        "C": "エニーキャストアドレスはリンクローカルアドレスの範囲を使って割り当てられる",
        "D": "インターフェイスに1つのグローバルアドレスのみ割り当てが許可される",
        "E": "グローバルユニキャストアドレスはインターネット上で使用できる",
    }, 2),
    ent(11, 10, "ユニークローカルアドレスの説明として正しいものは次のどれですか。（2つ選択）", {
        "A": "IPv4プライベートアドレスに相当する",
        "B": "RFC1884で定義されている",
        "C": "アドレスブロックFE80::/10を使用する",
        "D": "アドレスブロックFC00::/7を使用する",
        "E": "IPv6インターネット上でルーティングすることができる",
    }, 2),
    ent(11, 11, "組織内ネットワークではルーティングが可能で、インターネットでの通信はできないアドレスは次のどれですか。", {
        "A": "グローバルユニキャストアドレス", "B": "リンクローカルアドレス", "C": "マルチキャストアドレス",
        "D": "ブロードキャストアドレス", "E": "ユニークローカルアドレス",
    }, 1),
    ent(11, 12, "インターフェイスIDを自動生成する方式は次のどれですか。", {
        "A": "オートインターフェイスID", "B": "ダイナミックインターフェイスID", "C": "DHCP",
        "D": "EUI-64", "E": "ステートレス自動設定",
    }, 1),
    ent(11, 13, "EUI-64フォーマットのインターフェイスIDは、どのようにして生成されますか。", {
        "A": "MACアドレスの上位3バイトと下位3バイトの間に0xFFFFを挿入する",
        "B": "MACアドレスの先頭に0xFFFFを付加する",
        "C": "MACアドレスの後ろに0xFEFEを付加する",
        "D": "MACアドレスの上位3バイトと下位3バイトの間に0xFFFEを挿入する",
        "E": "MACアドレスの先頭に0xFFを、後ろに0xFEを付加する",
    }, 1),
    ent(11, 14, "IPv6マルチキャストアドレス①～⑥に該当するものを選択してください。", {
        "A": "同一リンク上のOSPFルータ", "B": "同一リンク上のOSPF指定ルータ", "C": "同一リンク上のEIGRPルータ",
        "D": "同一リンク上のRIPngルータ", "E": "同一リンク上の全ノード", "F": "同一リンク上の全ルータ",
    }, 6, "ordered", "①E ②A ③C ④F ⑤D ⑥B"),
    ent(11, 15, "IPv6パケットの送信先アドレスとしてグループアドレスを指定したい場合、グループアドレスのブロックは次のどれですか。", {
        "A": "2000::/3", "B": "FE80::/10", "C": "FF00::/8", "D": "FC00::/7", "E": "2002::/16",
    }, 1),
    ent(11, 16, "DHCPサーバを用意しなくても、IPv6ホストが自動的にグローバルユニキャストアドレスを生成する機能は次のどれですか。", {
        "A": "DHCPv6", "B": "ステートレスアドレス自動設定", "C": "ステートフルアドレス自動設定", "D": "ステートフルアドレスオートIP",
    }, 1),
    ent(11, 17, "IPv4ネットワークで使用するARPと同じ役割を果たすのは次のどれですか。", {
        "A": "近隣探索", "B": "ICMP", "C": "重複アドレス検出", "D": "DHCPv6", "E": "ISATAP",
    }, 1),
    ent(11, 18, "ルータのインターフェイスにIPv6アドレスを割り当てた場合、ルータは自動的にどのマルチキャストグループに参加しますか。（2つ選択）", {
        "A": "FF02::1", "B": "FF02::5", "C": "FF02::6", "D": "FF02::9", "E": "FF02::2",
    }, 2),
    ent(11, 19, "IPv6のRA（Router Advertisement）メッセージの説明として正しいものは次のどれですか。（2つ選択）", {
        "A": "ICMPv6パケットタイプ134で規定している",
        "B": "RAメッセージの宛先は全ノードのリンクローカルアドレスである",
        "C": "アドバタイズするプレフィックス長は64ビットである",
        "D": "アドバタイズするプレフィックス長は48ビットである",
        "E": "ルータのインターフェイス上に設定されたIPv6アドレスが通知される",
    }, 2),
    ent(11, 20, "IPv6ネットワークで使用するディスタンスベクタールーティングプロトコルは次のどれですか。", {
        "A": "OSPFv3", "B": "RIPv2", "C": "EIGRP for IPv6", "D": "RIPng", "E": "RIPv3",
    }, 1),
    ent(11, 21, "IPv6パケットのルーティングを有効にするためのコマンドは次のどれですか。", {
        "A": "(config)#ipv6 enable", "B": "(config-routing)#ipv6 enable", "C": "(config)#ipv6 unicast-routing",
        "D": "(config)#ip routing", "E": "(config)#ip version 6",
    }, 1),
    ent(11, 22, "ルータのインターフェイスにIPv6グローバルユニキャストアドレスを設定するためのコマンドは次のどれですか。（2つ選択）", {
        "A": "(config-if)#ip v6 address 2001:db8:410:1::100/64",
        "B": "(config-if)#ipv6 address 2001:db8:1230:1::/64 eui-64",
        "C": "(config-if)#ip v6 address 2001:db8:1230:1::eui-64 /64",
        "D": "(config-if)#ipv6 address 2001:db8:1230:1::100/64",
        "E": "(config-if)#ipv6 address 2001:db8:410:1::100/64",
    }, 2),
    ent(11, 23, "ipv6 address autoconfigコマンドの説明として正しいものは次のどれですか。", {
        "A": "通知されたプレフィックスと自動生成したインターフェイスIDを使用してIPアドレスを割り当てる",
        "B": "DHCPサーバからIPアドレスを自動取得する",
        "C": "リンクローカルアドレスのみを自動生成する",
        "D": "手動でIPアドレスを割り当てる",
    }, 1),
    ent(11, 24, "IPv6インターフェイスの状態を確認するためのコマンドは次のどれですか。", {
        "A": "show interfaces", "B": "show ip interface", "C": "show ipv6 interface",
        "D": "show ip v6 interface", "E": "show v6 interface",
    }, 1),
    ent(11, 25, "IPv6のルーティングテーブルを表示するためのコマンドは次のどれですか。", {
        "A": "show ip route", "B": "show ipv6 routing", "C": "show ip v6 route",
        "D": "show ipv6 unicast-route", "E": "show ipv6 route",
    }, 1),
    ent(11, 26, "2000::1/128（R1のループバック）へのスタティックルートをR3に設定し、リンク障害時はR2経由のバックアップルートも設定する。要件を満たす設定を選択してください。（2つ選択）", {
        "A": "ipv6 route 2000::1/128 2013::1/126",
        "B": "ipv6 route 2000::1/128 2023::2/126",
        "C": "ipv6 route 2000::1/128 2023::1/126",
        "D": "ipv6 route 2000::1/128 2023::2/126 10",
        "E": "ipv6 route 2000::1/128 2013::1/126 10",
        "F": "ipv6 route 2000::1/128 2023::1/126 10",
    }, 2),
    ent(11, 27, "BR1のS0/0/0とBR2のS0/0/0が相互に通信できるようスタティックルートを設定する。適切な設定は次のどれですか。（2つ選択）", {
        "A": "BR1ルータでipv6 route 2023::/126 2013::2/126コマンドを実行する",
        "B": "BR1ルータでipv6 route 2023::/126 2023::1/126コマンドを実行する",
        "C": "BR1ルータでipv6 route 2023::/126 2023::2/126コマンドを実行する",
        "D": "BR2ルータでipv6 route 2013::/126 2013::1/126コマンドを実行する",
        "E": "BR2ルータでipv6 route 2013::/126 2023::1/126コマンドを実行する",
        "F": "BR2ルータでipv6 route 2013::/126 2003::1/126コマンドを実行する",
    }, 2),
    ent(11, 28, "IPv4からIPv6へ移行する理由に該当するのは次のどれですか。（2つ選択）", {
        "A": "Telnetアクセスする際のパスワードを必要としない",
        "B": "IPv6ヘッダの宛先アドレスの変更",
        "C": "ブロードキャストの廃止",
        "D": "自動設定",
        "E": "NAT",
    }, 2),
    ent(11, 29, "IPv4からIPv6への移行方法として一般的に使用されるのは次のどれですか。（3つ選択）", {
        "A": "デュアルスタックルーティングを行う",
        "B": "IPv4からIPv6へのスタティックなアドレスマッピングを設定する",
        "C": "DHCPv6を使用してIPv4アドレスとIPv6アドレスをマッピングする",
        "D": "IPv4パケットとIPv6パケットを変換するNAT-PTを使用する",
        "E": "IPv6ネットワーク間にIPv4トンネルを設定する",
    }, 3),
]

# Chapter 12 Q3-39 (Q1-2 in base)
rows += [
    ent(12, 3, "Ciscoルータのインターネット接続用インターフェイスに対して、IPアドレスをDHCPによって動的に割り当てるためのコマンドは次のどれですか。", {
        "A": "(config-if)#ip address dhcp", "B": "(config-if)#ip dhcp address", "C": "(config-if)#ip address dynamic",
        "D": "(config-if)#ip dhcp address enable", "E": "(config-if)#ip dhcp",
    }, 1),
    ent(12, 4, "CiscoルータにDHCPサーバの設定をする際、ルータをデフォルトゲートウェイとして指定し、DHCPクライアントにアドバタイズするためのコマンドは次のどれですか。", {
        "A": "(config-if)#default-gateway <ip-address>", "B": "(config)#default-router <ip-address>",
        "C": "(dhcp-config)#default-router <ip-address>", "D": "(config-dhcp)#default-gateway <ip-address>",
        "E": "(config)#ip default-gateway <ip-address>",
    }, 1),
    ent(12, 5, "ip helper-addressコマンドの説明として正しいものは次のどれですか。", {
        "A": "DHCPメッセージをDHCPサーバへ中継する",
        "B": "IPアドレスの競合を検出する",
        "C": "名前解決を行うためのDNSサーバを設定する",
        "D": "DHCPサーバが検出できないとき、指定したアドレスへヘルパーメッセージを送信する",
    }, 1),
    ent(12, 6, "NATの説明として正しいものを選択してください。（2つ選択）", {
        "A": "内部ユーザがインターネットにアクセスするために複数のグローバルアドレスを1つのプライベートアドレスに変換する",
        "B": "IPアドレスを節約することができる",
        "C": "IPアドレスの変換方法はダイナミックNATと呼ばれる方法のみである",
        "D": "ブロードキャストドメインを分割することができる",
        "E": "内部ネットワークのIPアドレスを隠蔽することができる",
    }, 2),
    ent(12, 7, "NATを使用する利点として正しいものを選択してください。（2つ選択）", {
        "A": "重複ネットワークにおいて、外部アクセスを必要とするすべてのホストのIPアドレスを設定し直す必要がない",
        "B": "プライベートネットワークのアドレスをアドバタイズしないため、ネットワークのセキュリティを保護する",
        "C": "パケットを変更する必要がないため、ルーティングプロセスを高速に処理できる",
        "D": "内部ローカルアドレスとプライベートアドレスを変換することができる",
        "E": "内部ネットワークと外部ネットワークを分けることで企業ネットワークを安全にインターネットに接続することができる",
    }, 2),
    ent(12, 8, "IPv4アドレスの枯渇問題を軽減するために作成されたRFCは次のどれですか。", {
        "A": "RFC1878", "B": "RFC1918", "C": "RFC1774", "D": "RFC1930", "E": "RFC1035",
    }, 1),
    ent(12, 9, "内部グローバルアドレスの説明として正しいものは次のどれですか。", {
        "A": "外部ネットワーク上のホストに割り当てられているIPアドレス",
        "B": "内部ネットワーク上のホストのローカルIPアドレス",
        "C": "内部ネットワーク上のホストから見た、外部のIPアドレス",
        "D": "外部ネットワーク上のホストから見た、内部のIPアドレス",
    }, 1),
    ent(12, 10, "スタティックNATの説明として正しいものを選択してください。（2つ選択）", {
        "A": "変換エントリは常にNATテーブルに存在している",
        "B": "外部ネットワークから接続を開始することを可能にする",
        "C": "外部ネットワークから2つ以上の接続を開始するために、アクセスリストを使用して構成することができる",
        "D": "アドレスを静的に定義しているため、インターフェイスにinsideとoutsideの設定を必要としない",
    }, 2),
    ent(12, 11, "Webサーバ（内部10.1.1.1、外部2.2.2.2）を公開するために必要な設定は次のどれですか。（3つ選択）", {
        "A": "(config-if)#ip nat outside", "B": "(config-if)#ip nat inside",
        "C": "(config)#ip nat inside source static 10.1.1.1 2.2.2.2",
        "D": "(config)#ip nat outside static 10.1.1.1 2.2.2.2",
        "E": "(config-if)#ip nat static 10.1.1.1 2.2.2.2",
        "F": "(config-if)#ip nat translation",
        "G": "(config)#ip nat inside source static 2.2.2.2 10.1.1.1",
        "H": "(config)#ip routing",
    }, 3),
    ent(12, 12, "プロバイダから割り当てられたアドレス範囲をアドレスプールに登録し、未使用アドレスで変換する方式は次のどれですか。", {
        "A": "スタティックNAT", "B": "ダイナミックNAT", "C": "オーバーローディング", "D": "NATプール", "E": "ステートフルNAT",
    }, 1),
    ent(12, 13, "NATとNAPTの違いについての説明として正しいものを選択してください。", {
        "A": "NATは1ホストに1グローバルアドレスが必要だが、NAPTは複数ホストが1グローバルアドレスで同時アクセスできる",
        "B": "NAPTはシスコ独自の呼び方であり、NATと同じ技術である",
        "C": "NATはポート番号で複数ホストが1アドレスを共有可能だがNAPTにはその機能がない",
        "D": "NATはIPアドレス変換、NAPTは複数ルーテッドプロトコルをサポート",
        "E": "NAPTはMACアドレスで複数ホストが1アドレスを共有可能だがNATにはその機能がない",
    }, 1),
    ent(12, 14, "NATの設定において、overloadキーワードは何を意味しますか。", {
        "A": "帯域幅不足時、一部のホストはアドレス変換が停止されアクセスできない",
        "B": "NATプールのIPアドレスがすべて使用されている",
        "C": "複数の内部ホストが外部ネットワークのリソースにアクセスするために、同じIPアドレスを使用する",
        "D": "利用可能なIPアドレスの数を超えた場合、超過トラフィックはほかのアドレスプールを使用する",
    }, 1),
    ent(12, 15, "次の出力を参照し、スタティックNATを定義したときのコマンドを選択してください。", {
        "A": "(config)#ip nat inside source static 198.18.167.110 192.168.79.129",
        "B": "(config)#ip nat inside source static 192.168.79.129 198.18.167.110",
        "C": "(config)#ip nat source static 198.18.167.110 192.168.79.129",
        "D": "(config)#ip nat source static 192.168.79.129 198.18.167.110",
        "E": "(config)#ip nat static inside 198.18.167.110 192.168.79.129",
    }, 1),
    ent(12, 16, "ダイナミックNATを設定するために必要なコマンドは次のどれですか。（5つ選択）", {
        "A": "ip nat inside source list <acl> pool <pool-name> overload",
        "B": "ip nat routing",
        "C": "access-list <acl> permit <source>",
        "D": "ip nat translations",
        "E": "ip nat outside",
        "F": "ip nat inside source list <acl> pool <pool-name>",
        "G": "ip nat inside source dynamic <start-ip> <end-ip>",
        "H": "ip nat pool <pool-name> <start-ip> <end-ip> netmask <mask>",
        "I": "ip nat inside",
    }, 5),
    ent(12, 17, "172.16.2.0/24上のすべてのホストが、ルータのSerial0インターフェイスのIPアドレスを使用して同時にインターネットへアクセスできるようにする設定は次のどれですか。", {
        "A": "(config)#access-list 1 permit 172.16.2.0 0.0.0.255\n(config)#ip nat inside source list 1 interface serial 0\n(config-if)#ip nat inside\n(config-if)#ip nat outside",
        "B": "(config)#access-list 1 deny 172.16.2.0 0.0.0.255\n(config)#ip nat inside source list 1 interface serial 0 overload",
        "C": "(config)#access-list 1 permit 172.16.2.0 0.0.0.255\n(config)#ip nat inside source list 1 interface serial 0 overload\n(config-if)#ip nat inside\n(config-if)#ip nat outside",
        "D": "(config)#access-list 1 permit 172.16.2.0 0.0.0.255\n(config)#ip nat inside source list 1 interface serial 0 overload\n(config-if)#ip nat outside",
        "E": "(config)#access-list 1 permit 172.16.2.0 0.0.0.255\n(config)#ip nat inside source list 1 interface serial 0 overload\n(config-if)#ip nat inside\n(config-if)#ip nat outside",
    }, 1),
    ent(12, 18, "複数の内部ローカルアドレスを、外部ネットワークに接続するインターフェイスの1つのアドレスに対応させるには、NATの設定にどのオプションを追加しますか。", {
        "A": "static", "B": "list", "C": "pool", "D": "inside", "E": "overload",
    }, 1),
    ent(12, 19, "PAT設定後のNATテーブル出力を参照し、外部ネットワークへ送信するパケットの送信元IPアドレスを選択してください。", {
        "A": "172.18.100.1", "B": "10.4.4.4", "C": "10.4.4.5", "D": "172.18.110.1", "E": "165.18.115.1",
    }, 1),
    ent(12, 20, "PAT設定後のNATテーブル出力を参照し、外部から内部宛パケットの宛先IPアドレスを選択してください。", {
        "A": "192.18.111.1", "B": "10.1.1.10", "C": "10.1.1.11", "D": "200.18.110.1", "E": "211.10.200.1",
    }, 1),
    ent(12, 21, "アドレス変換の統計情報を確認することができるコマンドは次のどれですか。", {
        "A": "show ip nat statistics", "B": "show ip nat translations", "C": "show nat traffic",
        "D": "show nat status", "E": "show ip nat total translations",
    }, 1),
    ent(12, 22, "WANの特徴として正しいものを選択してください。（3つ選択）", {
        "A": "WANサービスを受けるために専用の通信機器が必要である",
        "B": "地理的に離れた拠点のLANを相互接続するネットワークである",
        "C": "WANサービスを受けるために通信事業者のサービスを利用する必要がある",
        "D": "一般的にLANよりも通信速度が高速である",
        "E": "LANと同様に月額の費用負担が必要である",
    }, 3),
    ent(12, 23, "WANで使用されるデータリンク層カプセル化プロトコルは次のどれですか。（4つ選択）", {
        "A": "PAP", "B": "HDLC", "C": "フレームリレー", "D": "ISD", "E": "T1", "F": "PPP", "G": "ATM", "H": "IPsec",
    }, 4),
    ent(12, 24, "WANで使用されるデバイスの説明①～③に当てはまるものをすべて選択してください。", {
        "A": "DTE", "B": "DCE", "C": "モデム", "D": "ローカルループ", "E": "CSU/DSU", "F": "ルータ",
    }, 6, "ordered", "①B/E ②A/F ③D"),
    ent(12, 25, "本社ルータのシリアルインターフェイス設定として正しいものを選択してください。（非CiscoルータとPPP接続）", {
        "A": "(config-if)#ip address 172.16.1.1 255.255.255.252\n(config-if)#no shutdown",
        "B": "(config-if)#ip address 172.16.1.1 255.255.255.252\n(config-if)#encapsulation ietf\n(config-if)#no shutdown",
        "C": "(config-if)#ip address 172.16.1.1 255.255.255.252\n(config-if)#encapsulation ppp\n(config-if)#no shutdown",
        "D": "(config-if)#ip address 172.16.1.1 255.255.255.252\n(config-if)#encapsulation frame-relay\n(config-if)#authentication chap\n(config-if)#no shutdown",
    }, 1),
    ent(12, 26, "PPPの認証プロトコルは次のどれですか。（2つ選択）", {
        "A": "SNMP", "B": "SLIP", "C": "PAP", "D": "CHAP", "E": "RADIUS",
    }, 2),
    ent(12, 27, "図のようなネットワークでR1とR2間の通信ができません。出力を参照し、誤りを指摘してください。", {
        "A": "IPアドレスの設定に問題がある",
        "B": "usernameコマンドの名前が誤りである",
        "C": "usernameコマンドのパスワードが同じになっている",
        "D": "カプセル化タイプの不一致",
    }, 1),
    ent(12, 28, "VPNの利点は次のどれですか。（3つ選択）", {
        "A": "可用性", "B": "セキュリティ", "C": "冗長性", "D": "コスト", "E": "スケーラビリティ",
    }, 3),
    ent(12, 29, "エンドツーエンドで安全な通信を提供するためにVPNで一般的に使用されるオープン規格のフレームワークは次のどれですか。", {
        "A": "PPTP", "B": "GRE", "C": "L2TP", "D": "PPPoE", "E": "IPsec",
    }, 1),
    ent(12, 30, "サイト間VPNの説明として正しいものは次のどれですか。（2つ選択）", {
        "A": "組織が設置したVPNゲートウェイ間をIPsecでトンネル接続する",
        "B": "利用者が利用したいときにだけ組織のネットワークと接続することができる",
        "C": "一般的にクライアントPCにはVPN Clientソフトウェアをインストールする",
        "D": "インターネットVPNを使用して離れた拠点間を相互接続する",
        "E": "サイト間VPNを構成するにはセキュリティアプライアンスが必要であり、ルータをVPNゲートウェイとして使用することはできない",
    }, 2),
    ent(12, 31, "サイト間VPNで安全にユーザデータを転送するために使われるプロトコルは次のどれですか。", {
        "A": "MD5", "B": "802.1X", "C": "PPPoE", "D": "IPsec", "E": "PKI",
    }, 1),
    ent(12, 32, "DMVPNの説明として正しいものはどれですか。（3つ選択）", {
        "A": "トポロジのタイプはフルメッシュである",
        "B": "シスコ独自のソリューションであり、マルチベンダで使用できない",
        "C": "スポークルータの負荷を軽減することができる",
        "D": "GREによってトンネルの宛先アドレスを解決する",
        "E": "トポロジのタイプはハブ＆スポークである",
        "F": "NHRPによってトンネルの送信元アドレスを解決する",
        "G": "トンネルモードをmGREに設定する必要がある",
    }, 3),
    ent(12, 33, "MPLSについて説明が正しいものは次のどれですか。（2つ選択）", {
        "A": "IPパケットの高速転送を目的に開発された",
        "B": "MPLSタグを付加することでIPパケットを識別する",
        "C": "MPLSはIP-VPNで利用される",
        "D": "顧客にMPLSバックボーンへの接続を提供するルータをCEルータという",
        "E": "レイヤ2フレームをMPLSヘッダでカプセル化して高速転送を行う",
    }, 2),
    ent(12, 34, "IPsecが動作するOSI参照モデルのレイヤは次のどれですか。", {
        "A": "トランスポート層", "B": "セッション層", "C": "ネットワーク層", "D": "データリンク層", "E": "アプリケーション層",
    }, 1),
    ent(12, 35, "IPsecで提供されるセキュリティ機能を選択してください。（4つ選択）", {
        "A": "リプレイ攻撃防止", "B": "データ機密性", "C": "データ整合性", "D": "デジタル証明書の発行",
        "E": "送信元認証", "F": "ポートセキュリティ",
    }, 4),
    ent(12, 36, "GREの説明として正しいものを選択してください。（4つ選択）", {
        "A": "GREには暗号化機能がない",
        "B": "データの機密性が必要な場合はGRE over IPsecを使用する",
        "C": "GREはインターネットを経由してIPパケットを転送するためのプロトコルである",
        "D": "GREの設定には、仮想インターフェイスであるループバックインターフェイスが必要である",
        "E": "GREによってトンネル上でのルーティングプロトコルの使用が可能になる",
        "F": "シスコが開発したプロトコルである",
    }, 4),
    ent(12, 37, "2拠点のVPNゲートウェイ間にGREトンネルを設定する際、GREトンネルの設定で必要なインターフェイスは次のどれですか。", {
        "A": "トンネルインターフェイス", "B": "SVIインターフェイス", "C": "ループバックインターフェイス",
        "D": "ポイントツーポイントサブインターフェイス", "E": "GREインターフェイス",
    }, 1),
    ent(12, 38, "図のネットワークでGREトンネルを構成します。RT2のトンネルインターフェイスの設定として正しいものを選択してください。", {
        "A": "(config)#interface tunnel 0\n(config-if)#ip address 172.16.0.2 255.255.255.0\n(config-if)#tunnel source 172.16.0.2\n(config-if)#tunnel destination 172.16.0.1\n(config-if)#tunnel mode gre",
        "B": "(config)#interface tunnel 0\n(config-if)#ip address 172.16.0.2 255.255.255.0\n(config-if)#tunnel source 1.1.1.1\n(config-if)#tunnel destination 2.2.2.2",
        "C": "(config)#interface tunnel 0\n(config-if)#ip address 172.16.0.2 255.255.255.0\n(config-if)#tunnel source 2.2.2.2\n(config-if)#tunnel destination 1.1.1.1\n(config-if)#tunnel mode gre multipoint",
        "D": "(config)#interface tunnel 0\n(config-if)#ip address 172.16.0.2 255.255.255.0\n(config-if)#tunnel source Fa0/1\n(config-if)#tunnel destination 172.16.0.1\n(config-if)#tunnel mode gre ip",
        "E": "(config)#interface tunnel 0\n(config-if)#ip address 172.16.0.2 255.255.255.0\n(config-if)#tunnel source 2.2.2.2\n(config-if)#tunnel destination 1.1.1.1",
    }, 1),
    ent(12, 39, "GREトンネルインターフェイスの状態がup/downとなる理由として考えられるのは次のどれですか。（3つ選択）", {
        "A": "ISPがブロックしている",
        "B": "トンネルインターフェイスで指定したインターフェイスがダウンしている",
        "C": "ACLによって出力トラフィックをブロックしている",
        "D": "トンネルインターフェイスのIPアドレスが間違っている",
        "E": "トンネルの宛先IPアドレスへのルートがトンネルを経由している",
        "F": "トンネルの宛先IPアドレスへのルートがルーティングテーブルに存在しない",
    }, 3),
]

data = {k: v for k, v in rows}
OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {len(data)} overrides to {OUT}")
