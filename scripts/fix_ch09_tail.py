import json
from pathlib import Path

path = Path(r"C:\Users\yh200\Downloads\ccna\ccna_quiz\data\chapter09.json")
data = json.loads(path.read_text(encoding="utf-8"))
by_id = {q["id"]: q for q in data["questions"]}

updates = {
    30: {
        "question": "RT2に設定したループバックインターフェイスの説明として適切なものを選択してください。(2つ選択)\n\n【構成】OSPF Area0、RT1〜RT4。各ルータにLo0として10.0.0.x/32。RT2はFa0/0=192.168.1.2、Fa0/1=192.168.1.4、Lo0=10.0.0.2/32。",
        "choices": {
            "A": "RT2のOSPFルーティングプロセスが安定する",
            "B": "RT2のルータIDが10.0.0.2になる",
            "C": "RT2はDRに選出される",
            "D": "RT2は実際にLo0インターフェイスからデータを転送する",
            "E": "RT2からアドバタイズするルートのメトリックを減らすことができる",
        },
        "answer": ["A", "B"],
        "selectCount": 2,
        "explanation": "ループバックは常時アップのためルータIDが安定し、プロセスも安定する。明示的ルータIDがなければ最高のループバックIPがルータIDになる。",
    },
    31: {
        "question": "あるルータでOSPFが動作しています。ルータIDを変更する必要があるため、次のコマンドを実行しましたが、ルータIDは物理インターフェイスのアドレスのままでした。ルータIDを変更する方法として適切なものは次のどれですか。ただし、ルータが提供している他のサービスへの影響を最小限にする必要があります。\n\nRouter(config)#router ospf 1\nRouter(config-router)#router-id 1.1.1.1",
        "choices": {
            "A": "ルータを再起動する",
            "B": "OSPFを再起動する",
            "C": "OSPFが動作しているインターフェイスをいったんshutdownし、その後no shutdownを実行する",
            "D": "ループバックインターフェイスを新規に作成し、IPアドレスを割り当てる",
            "E": "ルータIDは一度決定すると変更できない",
        },
        "answer": ["B"],
        "selectCount": 1,
        "explanation": "router-id変更後は clear ip ospf process などでOSPFプロセスを再起動すると反映される。装置全体の再起動より影響が小さい。",
    },
    32: {
        "question": "図の構成でOSPFを設定する必要があります。このとき、R2の設定として正しいものを選択してください。(2つ選択)\n\nR2: Lo0=2.2.2.2/32、S0/0=172.16.2.162/30、Fa0/0=172.16.2.33/27、Fa0/1=172.16.2.65/27（Area 0）",
        "choices": {
            "A": "router ospf 1\nnetwork 172.16.2.32 0.0.0.31 area 0\nnetwork 172.16.2.160 0.0.0.3 area 0\nnetwork 2.2.2.2 0.0.0.0 area 0",
            "B": "router ospf 1\nnetwork 172.16.0.0 255.255.0.0 area 0\nnetwork 2.2.2.2 255.0.0.0 area 0",
            "C": "router ospf 1\nnetwork 172.16.0.0 0.0.255.255 area 0\nnetwork 2.2.2.2 0.0.0.0 area 0",
            "D": "router ospf 1\nnetwork 172.16.2.32 255.255.255.224 area 0\nnetwork 172.16.2.34 255.255.255.224 area 0\nnetwork 172.16.2.160 255.255.255.224 area 0\nnetwork 2.2.2.2 255.255.255.255 area 0",
            "E": "router ospf 1\nnetwork 172.16.2.32 0.0.0.31 area 0\nnetwork 172.16.2.64 0.0.0.31 area 0\nnetwork 172.16.2.160 0.0.0.3 area 0\nnetwork 2.2.2.2 0.0.0.0 area 0",
        },
        "answer": ["C", "E"],
        "selectCount": 2,
        "explanation": "ワイルドカードマスクを使い、R2の接続ネットワークを正しく指定する。Eは各サブネットを個別指定、Cは172.16.0.0/16相当でまとめて指定。B/Dはマスクの書き方が誤り、AはFa0/1側(172.16.2.64/27)が欠けている。",
    },
    33: {
        "question": "ルータのインターフェイスに直接OSPFを設定しようとしています。このとき必要なパラメータは次のどれですか。(2つ選択)",
        "choices": {
            "A": "ワイルドカードマスク",
            "B": "ルータID",
            "C": "プライオリティ",
            "D": "エリアID",
            "E": "プロセスID",
        },
        "answer": ["D", "E"],
        "selectCount": 2,
        "explanation": "インターフェイスへのOSPF直接設定（ip ospf <process-id> area <area-id>）ではプロセスIDとエリアIDが必要。",
    },
    34: {
        "question": "図を参照し、RT1がOSPFでデフォルトルートをアドバタイズするためのコマンドを選択してください。\n\n【構成】ISP(100.0.0.2/30)—S0/0/0—RT1(.1)—Fa0/0—172.16.12.0/24—RT2(.2)—172.16.2.0/24（OSPF Area 10）\nRT1に router ospf 1 / network 172.16.12.0 0.0.0.255 area 10 のみ設定済み。",
        "choices": {
            "A": "RT1(config)#router ospf 1\nRT1(config-router)#network 100.0.0.0 0.0.0.3 area 10\nRT1(config-router)#default-network 100.0.0.0",
            "B": "RT1(config)#router ospf 1\nRT1(config-router)#default-information originate",
            "C": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#router ospf 1\nRT1(config-router)#default-information originate",
            "D": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#interface serial 0/0/0\nRT1(config-if)#default-information originate",
            "E": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#interface serial 0/0/0\nRT1(config-if)#ip ospf 1 area 10",
        },
        "answer": ["C"],
        "selectCount": 1,
        "explanation": "default-information originate はルーティングテーブルにデフォルトルートがあるときに通知する。静的デフォルトルートを設定したうえで originate する。",
    },
    35: {
        "question": "図のようなネットワークがあります。クライアントがインターネットにアクセスできるように、R1でデフォルトルートをOSPFルートとして通知するよう設定しました。しかし、サイトAのクライアントはインターネットにアクセスできません。出力を参照し、問題の解決方法として正しいものを選択してください。\n\nR1の show ip route では Gateway of last resort is not set。default-information originate は設定済みだが静的デフォルトルートがない。",
        "choices": {
            "A": "R1のGi1/0インターフェースでip summary-addressコマンドを実行する",
            "B": "R1でip route 0.0.0.0 0.0.0.0 10.10.1.2コマンドを実行する",
            "C": "R1でip route 0.0.0.0 0.0.0.0 10.0.0.1コマンドを実行する",
            "D": "R2でdefault-information originateコマンドを実行する",
            "E": "R2でip route 0.0.0.0 0.0.0.0 10.10.1.1コマンドを実行する",
        },
        "answer": ["C"],
        "selectCount": 1,
        "explanation": "R1にゲートウェイ・オブ・ラストリゾートがないため、ISP向け（10.0.0.1）の静的デフォルトルートが必要。これがあると default-information originate が機能する。",
    },
    36: {
        "question": "OSPFルーティングプロトコルで、宛先ネットワークに対するロードバランシングを制御することができるコマンドは次のどれですか。(2つ選択)",
        "choices": {
            "A": "(config-if)#clock rate",
            "B": "(config-if)#bandwidth",
            "C": "(config-if)#ip ospf cost",
            "D": "(config-if)#ip ospf priority",
            "E": "(config-router)#distance ospf",
        },
        "answer": ["B", "C"],
        "selectCount": 2,
        "explanation": "OSPFのコストは bandwidth または ip ospf cost で変えられ、等コスト経路のロードバランシング可否に影響する。",
    },
    37: {
        "question": "ルータ自身のOSPFルータIDを確認することができるコマンドは次のどれですか。（4つ選択）",
        "choices": {
            "A": "show ip protocols",
            "B": "show ip ospf neighbor",
            "C": "show ip ospf interface",
            "D": "show ip route ospf",
            "E": "show ip ospf router-id",
            "F": "show ip ospf database",
            "G": "show ip ospf",
        },
        "answer": ["A", "C", "F", "G"],
        "selectCount": 4,
        "explanation": "自身のルータIDは show ip protocols / show ip ospf interface / show ip ospf database / show ip ospf などで確認できる。",
    },
    38: {
        "question": "次の出力を参照し、説明が正しいものを選択してください。（2つ選択）\n\nCore-Ro#show ip ospf neighbor\nNeighbor ID    Pri State      Dead Time  Address        Interface\n192.168.1.2     1 FULL/ -     00:00:38   192.168.1.2    Serial0/0\n4.4.4.4         1 FULL/BDR    00:00:38   172.16.1.17    Ethernet0/0\n2.2.2.2         5 FULL/DR     00:00:30   172.16.1.18    Ethernet0/0\n3.3.3.3         1 FULL/DR     00:00:35   172.16.1.34    Ethernet0/1",
        "choices": {
            "A": "2つのEthernetインターフェイスではDR選出が行われている最中である",
            "B": "ネイバー192.168.1.2はDROTHERである",
            "C": "Core-Roは複数のマルチアクセスネットワークに接続している",
            "D": "Core-RoはDRに選出されている",
            "E": "ネイバー2.2.2.2がダウンした場合、Core-RoがDRになる",
            "F": "ネイバー2.2.2.2にip ospf priorityコマンドが設定され、DRに選出されている",
            "G": "ネイバー3.3.3.3のEthernet0/1インターフェイスにはIPアドレス172.16.1.34が割り当てられている",
        },
        "answer": ["C", "F"],
        "selectCount": 2,
        "explanation": "Ethernet0/0とEthernet0/1でDR/BDR状態があるため複数のマルチアクセスに接続。Pri=5の2.2.2.2はプライオリティ設定によりDR。シリアルのFULL/-はポイントツーポイント。Address列はネイバーのIP。",
    },
    39: {
        "question": "OSPFルータのインターフェイスからHelloメッセージが送信されるのを防ぐことができる機能は次のどれですか。",
        "choices": {
            "A": "仮想リンク",
            "B": "ネイバー指定",
            "C": "OSPFエリア",
            "D": "OSPFプライオリティ",
            "E": "パッシブインターフェイス",
        },
        "answer": ["E"],
        "selectCount": 1,
        "explanation": "パッシブインターフェイスを設定すると、そのインターフェイスからHelloは送信されない。",
    },
    40: {
        "question": "OSPFでサポートしている認証タイプとして適切な選択肢は次のどれですか。",
        "choices": {
            "A": "プレーンテキスト認証",
            "B": "MD5認証",
            "C": "プレーンテキスト認証とMD5認証",
            "D": "Null認証",
            "E": "認証はサポートしていない",
        },
        "answer": ["C"],
        "selectCount": 1,
        "explanation": "OSPFはプレーンテキスト認証とMD5認証をサポートする。",
    },
    41: {
        "question": "図のようなネットワークにおいて、RT1とRT2間で適切なネイバー関係を形成できません。この問題を解決するための方法として正しいものは次のどれですか。（2つ選択）\n\n【構成】OSPFエリア1、セグメント10.0.0.0/31\nRT1: .254 / Cost1500 / MTU1522\nRT2: .255 / Cost1522 / MTU1500",
        "choices": {
            "A": "RT1のOSPFコストを1522に設定する",
            "B": "OSPFエリアを0に変更する",
            "C": "サブネットマスクを255.255.255.252に変更する",
            "D": "RT1のMTUサイズを1500に設定する",
            "E": "RT1でip ospf mtu-ignoreコマンドを設定する",
        },
        "answer": ["D", "E"],
        "selectCount": 2,
        "explanation": "MTU不一致はネイバー形成を妨げる。MTUを揃えるか ip ospf mtu-ignore で回避する。コスト不一致やエリア1はネイバー形成の必須条件ではない。",
    },
    42: {
        "question": "IPv6ネットワークで使用されるリンクステートルーティングプロトコルは次のどれですか。",
        "choices": {
            "A": "OSPFv3",
            "B": "OSPF for IPv6",
            "C": "RIPng",
            "D": "OSPFv2",
            "E": "OSPFv6",
        },
        "answer": ["A"],
        "selectCount": 1,
        "explanation": "IPv6向けリンクステートルーティングプロトコルはOSPFv3。",
    },
    43: {
        "question": "OSPFv3の特徴として正しいものを選択してください。（3つ選択）",
        "choices": {
            "A": "OSPFパケットの認証にはIPsecを使用する",
            "B": "OSPFv3パケットの宛先IPアドレスには、リンクローカルアドレスを使用する",
            "C": "IPv6ヘッダのネクストヘッダには89を使用する",
            "D": "マルチアクセスネットワークでDR/BDRの選出を必要としない",
            "E": "効率的にネットワークアドレスを集約するため、大規模ネットワークにおいてもエリアによる階層型ネットワークを必要としない",
            "F": "OSPFv3のルータIDは、IPv6リンクローカルアドレスを使用する",
            "G": "新しく2つのLSAを定義している",
        },
        "answer": ["A", "C", "G"],
        "selectCount": 3,
        "explanation": "OSPFv3はIPsecで認証し、ネクストヘッダ89、新規LSAを定義。宛先は主にマルチキャスト。ルータIDは32ビット。エリア階層とDR/BDRは引き続き必要。",
    },
    44: {
        "question": "OSPFv3の基本設定で使用されるコマンドは次のどれですか。(3つ選択)",
        "choices": {
            "A": "(config)#router ipv6 ospf <process-id>",
            "B": "(config-router)#network <address> <wildcard> area <area-id>",
            "C": "(config-if)#ipv6 ospf <process-id> area <area-id>",
            "D": "(config-rtr)#router-id <router-id>",
            "E": "(config-router)#ipv6 ospf interface <interface> area <area-id>",
            "F": "(config)#ipv6 router ospf <process-id>",
        },
        "answer": ["C", "D", "F"],
        "selectCount": 3,
        "explanation": "OSPFv3は ipv6 router ospf でプロセス起動、router-id 設定、インターフェイスで ipv6 ospf <pid> area <id> を有効化する。networkコマンドは使わない。",
    },
}

for qid, upd in updates.items():
    if qid in by_id:
        by_id[qid].update(upd)
    else:
        data["questions"].append({"id": qid, **upd})

data["questions"].sort(key=lambda x: x["id"])
path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("updated", list(updates))
