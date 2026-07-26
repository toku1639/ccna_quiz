# -*- coding: utf-8 -*-
"""Chapter 7 explanation override bodies (without leading 正解: line) + question defs.

Book pages (scan files): questions 136–139, answers 140–145 (142 is .jpeg).
Printed pages approx. 282–289 (Q) / 290–301 (A). 20 questions.
"""

CH7 = {
    "1": "FHRP（First Hop Redundancy Protocol：ファーストホップ冗長化プロトコル）は、複数のルーティングデバイスをグループ化し、デフォルトゲートウェイの透過的なフェイルオーバーを実現するプロトコルの総称です。\nFHRPは複数のレイヤ3デバイスをグループ化して「仮想ルータ」を構成し、仮想ルータのIPアドレスをホストのデフォルトゲートウェイとして設定します。グループ内でプライマリとしてパケットを転送しているルータに障害が発生すると、グループ内のほかのルータが役割を引き継いでパケットを転送します。新しい転送ルータは、仮想ルータのIPアドレスとMACアドレスの両方を引き継ぐため、ホストは同じデフォルトゲートウェイを継続して使用できます。以上から、選択肢Cが正解です。\nEIGRP（A）はシスコ独自の拡張ディスタンスベクタールーティングプロトコル、DHCP（B）はクライアントにIPアドレスなどの情報を自動的に割り当てるためのプロトコル、IPCP（D）はPPP接続の際にIPアドレスなどの情報を取得するためのネゴシエーションプロトコルです。",
    "2": "デフォルトゲートウェイの冗長化を行うプロトコルには、次の3つがあります。\n・HSRP（C）……シスコ独自のプロトコル\n・VRRP（F）……RFC3768で定義されている標準プロトコル\n・GLBP（E）……シスコ独自のプロトコル。デフォルトゲートウェイの冗長化に加え、ロードバランシング（負荷分散）も実現できる\nRARP（A）はMACアドレスからIPアドレスを取得するためのプロトコル、EBGP（B）は異なるASのピア間で使用するルーティングプロトコル、OSPF（D）はリンクステートルーティングプロトコルです。",
    "3": "HSRP（ホットスタンバイルータプロトコル）はシスコ独自のデフォルトゲートウェイ冗長化プロトコルで、同一サブネット上の複数のルータでHSRPグループを形成します。\nHSRPグループには、複数の物理的なルータ（実ルータ）と1台の仮想ルータが含まれます。複数の実ルータは連携して動作します。仮想ルータは物理的には存在せず、HSRPグループの複数の実ルータをあたかも1台のルータであるかのように見せかけます。\nHSRPグループでは1台のアクティブルータと1台のスタンバイルータが選出されます。アクティブルータは、ホストから仮想ルータに送信されたパケットを実際に転送する役割を持ちます。アクティブルータで障害が発生すると、スタンバイルータがアクティブルータの役割を引き継いでパケットを転送します。\n以上から、HSRPグループの構成要素は仮想ルータ（A）、アクティブルータ（D）、スタンバイルータ（B）になります。マスター／バックアップ（C、E）はVRRPの用語、制御ルータ（F）は該当しません。",
    "4": "HSRPでは、仮想ルータに仮想IPアドレス（VIP）を割り当て、仮想IPアドレスをホスト（クライアント）のデフォルトゲートウェイに設定します。これにより、デフォルトゲートウェイの冗長化が可能になります。\nホストが外部ネットワークと通信する際には、デフォルトゲートウェイのMACアドレスを調べるためにARP要求を送り、アクティブルータがARP応答を返してデフォルトゲートウェイのMACアドレスを通知します。このときアクティブルータは、自分の物理MACアドレスではなくHSRP用の仮想MACアドレスをホストに通知します。アクティブルータは仮想IPアドレスと仮想MACアドレスを保持するので、ホストからの外部ネットワーク宛のパケットはアクティブルータにより転送されます（A）。\nアクティブルータに障害が発生した場合は、スタンバイルータがアクティブルータに昇格し、仮想IPアドレスと仮想MACアドレスを保持します。ホストからのARP要求には新たなアクティブルータが応答を返し、ホストからのパケットは新たなアクティブルータにより転送されます。\n選択肢Bはルーティングプロトコルによるルート冗長化についての説明です。CはPVST+（Per VLAN Spanning Tree Plus）、DはEtherChannelについての説明です。",
    "5": "HSRPグループのアクティブルータは、クライアントからのARPリクエストに応答します。このとき使用するのは仮想MACアドレスです。\nアクティブルータは、次の選出方法で決定されます。\n①プライオリティが最大のルータ（デフォルトは100）\n②IPアドレスが最大のルータ（プライオリティが同じ場合）\n2台のルータのプライオリティはデフォルト値であるため、IPアドレスで比較します。RT2のIPアドレス（192.168.1.102）の方がRT1のIPアドレス（192.168.1.101）よりも大きいため、RT2がアクティブルータと考えられます。したがって、RT2が仮想ルータのMACアドレスを含むARPリプライを返信します（E）。\n※プリエンプト（standby preemptコマンド）を設定していない場合、アクティブルータの選出は、HSRPを設定（またはインターフェイスが起動）した順に影響されます。",
    "6": "HSRPグループのアクティブルータは、ホストから仮想MACアドレス宛に送信されたパケットを実際に転送する役割を持ちます。アクティブルータで障害が発生すると、スタンバイルータがアクティブルータの役割を引き継いでパケットの転送を行うことでデフォルトゲートウェイの冗長化を実現します。したがって、HSRPで定義した仮想IPアドレス（仮想ルータのIPアドレス192.168.1.100）をPCのデフォルトゲートウェイに設定する必要があります（B）。\n実ルータのIP（192.168.1.101／102）やスイッチ側アドレス（192.168.1.1）をゲートウェイにすると、フェイルオーバー時にホスト設定の変更が必要になります。",
    "7": "仮想ルータには、HSRPグループ番号を基にした仮想MACアドレスが自動的に割り当てられます。仮想MACアドレスの先頭から5バイトは固定で「0000.0c07.ac」となり、残りの1バイトはHSRPのグループ番号になります（A）。\nHSRPの仮想MACアドレス = 0000.0c07.acXX（XXはグループ番号の16進数）\nグループ1の場合は0000.0c07.ac01となります。",
    "8": "アクティブルータとスタンバイルータはHelloメッセージを定期的に送信し合い、Holdタイマーの時間が経過してもHelloを受信できなければ相手がダウンしたと判断します。タイマーのデフォルト値は、Helloタイマー3秒、Holdタイマー10秒です（B）。",
    "9": "HSRPを3台以上で構成した場合、1台をアクティブルータ、1台をスタンバイルータとして選出し、残りのルータはその他ルータという扱いになります（Aは誤り、Bが正しい）。HSRPでは、最大4台までのルータを同じグループ内に含めることができます。グループ内のルータは、同じ仮想IPアドレスと仮想MACアドレスを共有します（C）。\nHSRPでは、同じグループのルータ間でHelloメッセージをやり取りしています。アクティブルータとスタンバイルータがHelloメッセージを送信し、その他ルータはHelloメッセージを送信しません（Dは誤り）。定期的にHelloメッセージを送信することで、アクティブルータとスタンバイルータのプライオリティやIPアドレスなどのパラメータを互いに把握しています。デフォルトでは3秒ごとにHelloメッセージを送信します（Eは誤り）。",
    "10": "HSRPはサブネットごとに有効にするため、インターフェイスコンフィギュレーションモードから次のコマンドで設定します。\n(config-if)#standby [<group-number>] ip [<ip-address>]\n・group-number……グループ番号を0〜255の範囲で指定（オプション）。デフォルトは0\n・ip-address……仮想IPアドレスを指定（オプション）。省略した場合、Helloを受信するまで仮想ルータを認識できずにラーニングステートになる\nしたがって、グループ番号、仮想IPアドレスともに同じ値の選択肢Cが正解です。\n選択肢Bはグループ番号が異なるため、同一のHSRPグループとして認識できません。また、Aは仮想IPアドレスが異なるため、同一グループとして認識できません。Dはグループ番号と仮想IPアドレスの両方が異なっています。",
    "11": "HSRPグループ内にアクティブルータが存在している状態で、あとからもう1台、よりプライオリティが大きいルータを追加しても、アクティブルータの権利を得ることはできません。\nプリエンプト機能を設定しておくと、あとから追加した場合でも即時にプライオリティが最大のルータをアクティブルータとして動作させることができます。\nプリエンプトを有効化するには、次のコマンドを設定します。\n(config-if)#standby [<group-number>] preempt\n以上から、選択肢Bが正解です。",
    "12": "HSRPではアクティブルータの安定性を重視するため、いったんアクティブルータが選出されると、現在のアクティブルータより上位のルータが起動してもアクティブルータの権利を渡しません。したがって、アクティブルータがシャットダウンし、スタンバイルータがアクティブルータに昇格したあとは、元のアクティブルータが起動してもアクティブルータには復帰しません。\n再起動後でも確実にアクティブルータに復帰させたい場合は、プリエンプト機能を設定する必要があります（B）。デフォルトでは、HSRPのプリエンプト機能は無効になっています。\n選択肢Aはプライオリティを設定するコマンドです。CはHSRPのバージョンを指定するコマンド、DはHSRPのタイマー値を指定するコマンドです（設問の例ではHelloタイマーを1秒、Holdタイマーを3秒に指定）。Eは、HSRPを有効にして仮想IPアドレスを指定するコマンドです。",
    "13": "show standby briefコマンドは、HSRPの要約情報を表示します。\n出力から、RT1のFa0インターフェイスにHSRPグループ10が設定され、仮想IPアドレスは172.16.1.200です。また、プライオリティはデフォルト（100）のままであり、プリエンプトは有効になっています（P列）。RT1はアクティブルータとして動作していることが確認できます。\nしたがって正しい設定は次のとおりです。\nRT1(config)#interface fastethernet 0\nRT1(config-if)#standby 10 ip 172.16.1.200\nRT1(config-if)#standby 10 preempt ……（C）\nAはプリエンプトの設定でグループ番号10が不足しています。BとDはプリエンプト設定のコマンドが不足しています。Eのstandby 10 localは不正なコマンドです。",
    "14": "プライオリティ値、およびアクティブ／スタンバイの状態を確認するには、show standbyコマンドを使用します（C）。\nshow interfacesは、ポートごとの受信フレームの統計情報とレイヤ1とレイヤ2の状態を表示するコマンドです（A）。show hsrpは、不正なコマンドです（B）。show running-configは、設定情報を表示するためのコマンド（D）、show cdp neighborは、CDPの隣接デバイス情報を要約表示するコマンドです（E）。",
    "15": "HSRPインターフェイストラッキングは、インターフェイスの状態を追跡する機能です。トラッキング対象のインターフェイスがダウンすると、自動的にHSRPプライオリティを小さくしたHelloメッセージを送信し、グループ内のスタンバイルータをアクティブルータに切り替えます。\n設定構文:\n(config-if)#standby [<group-number>] track <interface-type> [<decrement>]\n・interface-type……トラッキング（追跡）するインターフェイス名を指定\n・decrement……プライオリティから減算する値を1〜255の範囲で指定（オプション）。デフォルトは10\nトラッキング対象に指定したインターフェイスがダウンすると、ルータのプライオリティ値がdecrementの値だけ減少するので（Eは「0になる」ではないため誤り）、減算されたプライオリティがスタンバイルータのプライオリティより小さくなるようにdecrementの値を設定します。また、フェイルオーバーするには、対向のスタンバイルータにプリエンプトを設定しておく必要があります（A）。トラッキングを設定する側に必ずプリエンプトが必要というB、Hello停止で切り替わるというC、常に高プライオリティがアクティブになるというD（これはプリエンプトの説明）は誤りです。",
    "16": "出力はRT1のHSRPグループ1の情報を表示しています。\n・2行目「State is Active」から、RT1はアクティブであり、対向のRT2はスタンバイルータであることがわかります（Aは誤り）。\n・4行目「Virtual IP address is 192.168.1.250」から、HSRPグループ1の仮想ルータのIPアドレスは192.168.1.250です（D）。\n・5行目「Active virtual MAC address is 0000.0c07.ac01」はHSRPグループ1の仮想MACアドレスを示しています。アクティブルータであるRT1が送信するHelloの送信元は仮想ルータのMACアドレスになりますが、RT2（スタンバイルータ）のHelloは自身のMACアドレスが送信元になります（Eは誤り）。\n・9行目「Preemption enabled」はRT1自身がstandby 1 preemptによりプリエンプトが有効であることを示しますが、対向のRT2で有効かどうかは不明です（Cは誤り）。\n・12行目「Priority 110 (configured 110)」はRT1がstandby 1 priority 110によりプライオリティを110に変更していることを示しています（F）。\n・13行目「Track interface FastEthernet1 state Up decrement 10」はstandby 1 track fastethernet 1（decrement 10はデフォルト）により、RT1にインターフェイストラッキングを設定していることを示しています（B）。",
    "17": "HSRPにはバージョン1とバージョン2があります。HSRPv1はグループ番号を0〜255の範囲で設定しますが、HSRPv2では0〜4095の範囲が有効です。つまり、新機能として255を超えるグループ番号をサポートしています（D）。\nバージョン1と2では、仮想MACアドレス、Helloメッセージの宛先マルチキャストアドレス、パケットフォーマットなどが異なるため、同一グループ内のすべてのルータを同じバージョンで設定する必要があります。デフォルトはバージョン1で動作し、standby version {1 | 2}コマンドを使用して変更できます。\nインターフェイストラッキング（A）とプリエンプト（B）はHSRPv1からサポートされている機能です。バージョンによって仮想MACアドレスは異なりますが新機能ではありません（C）。",
    "18": "VRRP（仮想ルータ冗長プロトコル）は、デフォルトゲートウェイの冗長化を行う標準プロトコルです。基本的な仕組みはHSRPと同様ですが、使用する用語やメッセージのタイマーなどのパラメータが異なります。VRRP特有の用語には「マスタールータ」と「アドバタイズメント」があります。\nマスタールータは、HSRPの「アクティブルータ」に相当します。グループ内で1台のマスタールータを選出し、マスタールータ以外のルータはすべてバックアップルータとして動作します（A）。マスタールータの選出には、HSRPと同様、次のルールが適用されます。\n①最大のプライオリティを持つルータ（デフォルトは100）（Bは「200」なので誤り）\n②最大のIPアドレスを持つルータ（プライオリティが同じ場合）\nなお、VRRPではプリエンプト機能がデフォルトで有効です（Eは誤り）。\nアドバタイズメントは、HSRPの「Hello」に相当します。アドバタイズメントを送信するのはマスタールータのみであり（Cは誤り）、送信間隔はデフォルトで1秒です（Dは「3秒」なので誤り）。一定期間（デフォルトは3秒）アドバタイズメントを受信しない場合は、マスタールータがダウンしたと判断します。",
    "19": "VRRPを有効にすると、VRRPの仮想MACアドレスが自動で割り当てられます。仮想MACアドレスの先頭から5バイトは固定で「0000.5e00.01」となり、残りの1バイトはグループ番号になります。\nVRRPの仮想MACアドレス = 0000.5e00.01XX（XXはグループ番号の16進数）\nグループ1の場合は0000.5e00.0101となります（C）。0000.0c07.ac01はHSRPの仮想MACアドレスです。",
    "20": "show vrrpコマンドは、VRRPの動作情報を表示します。\n・2行目の「State is Backup」から、RT1はバックアップであることがわかります（Eは誤り）。\n・3行目の「Virtual IP address is 10.1.10.254」から、VRRPグループ1の仮想ルータのIPアドレスは10.1.10.254であるとわかります（Cは誤り）。\n・4行目の「Virtual MAC address is 0000.5e00.0101」は、VRRPグループ1の仮想MACアドレスを示しています（D）。ネットワーク内のホストがデフォルトゲートウェイのMACアドレスを問い合わせた際には、この仮想MACアドレスを通知します。\n・5行目の「Advertisement interval is 1.000 sec」は、アドバタイズメントのタイマーを示しています。デフォルトは1秒なので、デフォルトから変更していないことがわかります（Bは誤り）。\n・6行目の「Preemption enabled」から、プリエンプト機能は有効であることがわかります（F）。デフォルトでは、VRRPのプリエンプト機能は有効になっています。\n・7行目の「Priority is 100」から、プライオリティは100となります。VRRPではプライオリティのデフォルト値は100なので、デフォルトから変更していないことがわかります（A）。",
}

QUESTIONS = [
    {
        "id": 1,
        "question": "Ciscoのルーティングデバイスにおいて、仮想のIPアドレスをアドバタイズすることで透過的なフェイルオーバーを実現するプロトコルは次のどれですか。",
        "choices": {
            "A": "EIGRP",
            "B": "DHCP",
            "C": "FHRP",
            "D": "IPCP",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 2,
        "question": "デフォルトゲートウェイの冗長化を行うプロトコルは次のどれですか。（3つ選択）",
        "choices": {
            "A": "RARP",
            "B": "EBGP",
            "C": "HSRP",
            "D": "OSPF",
            "E": "GLBP",
            "F": "VRRP",
        },
        "answer": ["C", "E", "F"],
        "selectCount": 3,
    },
    {
        "id": 3,
        "question": "HSRPグループの構成要素を選択してください。（3つ選択）",
        "choices": {
            "A": "仮想ルータ",
            "B": "スタンバイルータ",
            "C": "マスタールータ",
            "D": "アクティブルータ",
            "E": "バックアップルータ",
            "F": "制御ルータ",
        },
        "answer": ["A", "B", "D"],
        "selectCount": 3,
    },
    {
        "id": 4,
        "question": "HSRPが提供する冗長機能の説明として適切なものは次のどれですか。",
        "choices": {
            "A": "仮想IPアドレスと仮想MACアドレスをクライアントに提供することで、デフォルトゲートウェイを冗長化する",
            "B": "複数ルートをメトリック値で管理し、メトリックが一番小さいルートをメインパスとする",
            "C": "VLANごとにルートブリッジを指定でき、VLANごとに使用するパスを変更して負荷分散する",
            "D": "複数の物理リンクを1つの論理的なリンクとして扱い、帯域の拡張やリンクの負荷分散機能を提供する",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 5,
        "question": (
            "図のような構成でRT1とRT2のFa0インターフェイス上でHSRPグループ1を設定しました。"
            "仮想IPアドレスは192.168.1.100を指定しています。その他のHSRPの設定はデフォルトのままです。"
            "このとき、クライアントからのARPリクエストに応答するのは次のどれですか。"
        ),
        "choices": {
            "A": "RT2が仮想ルータのIPアドレスを応答する",
            "B": "RT1がFa0インターフェイスのMACアドレスを応答する",
            "C": "RT1が仮想ルータのMACアドレスを応答する",
            "D": "RT1が仮想ルータのIPアドレスを応答する",
            "E": "RT2が仮想ルータのMACアドレスを応答する",
            "F": "RT2がFa0インターフェイスのMACアドレスを応答する",
        },
        "answer": ["E"],
        "selectCount": 1,
    },
    {
        "id": 6,
        "question": "問5の構成で、クライアントのPCに設定するデフォルトゲートウェイのIPアドレスとして最適なものを選択してください。",
        "choices": {
            "A": "192.168.1.1",
            "B": "192.168.1.100",
            "C": "192.168.1.101",
            "D": "192.168.1.102",
            "E": "192.168.1.101または192.168.1.102",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 7,
        "question": "HSRPの仮想MACアドレスは次のどれですか。",
        "choices": {
            "A": "0000.0c07.ac01",
            "B": "0000.5e00.ac01",
            "C": "0007.c007.0110",
            "D": "000c.07ac.0001",
            "E": "0007.5e00.0101",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 8,
        "question": "HSRPのデフォルトのタイマー値は次のどれですか。",
        "choices": {
            "A": "Hello：1秒、Hold：3秒",
            "B": "Hello：3秒、Hold：10秒",
            "C": "Hello：5秒、Hold：15秒",
            "D": "Hello：30秒、Hold：90秒",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 9,
        "question": "HSRPの動作として正しいものを選択してください。（2つ選択）",
        "choices": {
            "A": "グループの中でアクティブルータを1台選出し、残りのルータすべてがスタンバイルータとして動作する",
            "B": "グループの中でアクティブルータとスタンバイルータをそれぞれ1台選出し、残りのルータはその他ルータとして扱われる",
            "C": "グループ内のルータで仮想IPアドレスと仮想MACアドレスを共有する",
            "D": "アクティブルータのみがHelloメッセージを送信する",
            "E": "デフォルトでHelloメッセージを1秒ごとに送信する",
        },
        "answer": ["B", "C"],
        "selectCount": 2,
    },
    {
        "id": 10,
        "question": "2台のCiscoルータでHSRPを構成するための適切な設定は次のどれですか。",
        "choices": {
            "A": "RT1(config-if)#standby 1 ip 172.16.1.253\nRT2(config-if)#standby 1 ip 172.16.1.254",
            "B": "RT1(config-if)#standby 1 ip 172.16.1.254\nRT2(config-if)#standby 2 ip 172.16.1.254",
            "C": "RT1(config-if)#standby 1 ip 172.16.1.254\nRT2(config-if)#standby 1 ip 172.16.1.254",
            "D": "RT1(config-if)#standby 1 ip 172.16.1.253\nRT2(config-if)#standby 2 ip 172.16.1.254",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 11,
        "question": "プライオリティが最大のHSRPルータが即時にアクティブな役割を持つためのキーワードは次のどれですか。",
        "choices": {
            "A": "ip address",
            "B": "preempt",
            "C": "version",
            "D": "priority",
            "E": "active",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 12,
        "question": "HSRPのアクティブルータを再起動後にも必ずアクティブルータにしたい場合、必要なコマンドは次のどれですか。",
        "choices": {
            "A": "standby 1 priority 0",
            "B": "standby 1 preempt",
            "C": "standby version 2",
            "D": "standby 1 timers 1 3",
            "E": "standby 1 ip 10.1.1.254",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 13,
        "question": (
            "次の出力を参照し、RT1に設定しているHSRPのコマンドを選択してください。\n\n"
            "RT1#show standby brief\n"
            "                     P indicates configured to preempt.\n"
            "Interface   Grp  Pri P State   Active          Standby         Virtual IP\n"
            "Fa0         10   100 P Active  local           172.16.1.253    172.16.1.200"
        ),
        "choices": {
            "A": (
                "RT1(config)#interface fastethernet 0\n"
                "RT1(config-if)#standby 10 ip 172.16.1.200\n"
                "RT1(config-if)#standby preempt"
            ),
            "B": (
                "RT1(config)#interface fastethernet 0\n"
                "RT1(config-if)#standby 10 ip 172.16.1.200"
            ),
            "C": (
                "RT1(config)#interface fastethernet 0\n"
                "RT1(config-if)#standby 10 ip 172.16.1.200\n"
                "RT1(config-if)#standby 10 preempt"
            ),
            "D": (
                "RT1(config)#interface fastethernet 0\n"
                "RT1(config-if)#standby 10 ip 172.16.1.200\n"
                "RT1(config-if)#standby 10 priority 100"
            ),
            "E": (
                "RT1(config)#interface fastethernet 0\n"
                "RT1(config-if)#standby 10 ip 172.16.1.200\n"
                "RT1(config-if)#standby 10 local"
            ),
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 14,
        "question": "priorityの値、およびルータのactive／standby状態を確認できるコマンドは次のどれですか。",
        "choices": {
            "A": "show interfaces",
            "B": "show hsrp",
            "C": "show standby",
            "D": "show running-config",
            "E": "show cdp neighbor",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 15,
        "question": "HSRPインターフェイストラッキングの説明として適切なものを選択してください。",
        "choices": {
            "A": "インターフェイストラッキングを利用してルートを切り替えるには、スタンバイルータにプリエンプトを設定する必要がある",
            "B": "インターフェイストラッキングを設定するルータには、プリエンプトも設定しなければならない",
            "C": "トラッキング対象として指定されたインターフェイスがダウンしたとき、アクティブルータはHelloメッセージの送信を停止するため、スタンバイルータがアクティブになる",
            "D": "インターフェイストラッキングを有効にすると、常にプライオリティの高いルータがアクティブルータとして動作する",
            "E": "トラッキング対象として指定されたインターフェイスがダウンすると、プライオリティ値は0になるため、スタンバイルータがアクティブになる",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 16,
        "question": (
            "RT1とRT2に対して同一グループのHSRPを設定しています。次の出力を参照し、"
            "説明が適切なものを選択してください。（3つ選択）\n\n"
            "RT1#show standby\n"
            "FastEthernet0 - Group 1\n"
            "  State is Active\n"
            "    5 state changes, last state change 00:03:03\n"
            "  Virtual IP address is 192.168.1.250\n"
            "  Active virtual MAC address is 0000.0c07.ac01\n"
            "    Local virtual MAC address is 0000.0c07.ac01 (v1 default)\n"
            "  Hello time 3 sec, hold time 10 sec\n"
            "    Next hello sent in 1.552 secs\n"
            "  Preemption enabled\n"
            "  Active router is local\n"
            "  Standby router is 192.168.1.253, priority 100 (expires in 9.760 sec)\n"
            "  Priority 110 (configured 110)\n"
            "    Track interface FastEthernet1 state Up decrement 10\n"
            "  Group name is \"hsrp-Fa0-1\" (default)"
        ),
        "choices": {
            "A": "RT2はHSRPグループ1のアクティブルータである",
            "B": "RT1にはstandby 1 track fastethernet 1コマンドを設定している",
            "C": "RT2にはstandby 1 preemptコマンドを設定している",
            "D": "HSRPグループ1の仮想IPアドレスは192.168.1.250である",
            "E": "RT1およびRT2が送信するHSRP Helloの送信元MACアドレスは0000.0c07.ac01である",
            "F": "RT1にはstandby 1 priority 110コマンドを設定している",
        },
        "answer": ["B", "D", "F"],
        "selectCount": 3,
    },
    {
        "id": 17,
        "question": "HSRPv2の新機能として適切なものは次のどれですか。",
        "choices": {
            "A": "インターフェイストラッキング",
            "B": "プリエンプト",
            "C": "仮想MACアドレス",
            "D": "255を超えるグループ番号",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 18,
        "question": "VRRPの説明として正しいものは次のどれですか。",
        "choices": {
            "A": "グループの中からマスタールータを1台選出し、残りのルータすべてがバックアップルータとして動作する",
            "B": "プライオリティのデフォルト値は200である",
            "C": "すべてのルータがアドバタイズメントメッセージを送信する",
            "D": "アドバタイズメントメッセージの送信間隔は、デフォルトで3秒である",
            "E": "デフォルトではプリエンプト機能が無効である",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 19,
        "question": "VRRPの仮想MACアドレスは次のどれですか。",
        "choices": {
            "A": "0000.0c07.ac01",
            "B": "0000.0c07.ab01",
            "C": "0000.5e00.0101",
            "D": "0000.5eac.0101",
            "E": "0000.5c07.ac01",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 20,
        "question": (
            "次の出力を参照し、説明が正しいものを選択してください。（3つ選択）\n\n"
            "RT1#show vrrp\n"
            "FastEthernet0/1 - Group 1\n"
            "  State is Backup\n"
            "  Virtual IP address is 10.1.10.254\n"
            "  Virtual MAC address is 0000.5e00.0101\n"
            "  Advertisement interval is 1.000 sec\n"
            "  Preemption enabled\n"
            "  Priority is 100\n"
            "  Master Router is 10.1.10.3, priority is 100\n"
            "  Master Advertisement interval is 1.000 sec\n"
            "  Master Down interval is 3.609 sec (expires in 3.477 sec)"
        ),
        "choices": {
            "A": "プライオリティはデフォルトのままである",
            "B": "アドバタイズメントメッセージの送信間隔は、デフォルトから変更されている",
            "C": "仮想IPアドレスは10.1.10.3である",
            "D": "仮想MACアドレスは0000.5e00.0101である",
            "E": "このルータがマスタールータである",
            "F": "プリエンプト機能は有効である",
        },
        "answer": ["A", "D", "F"],
        "selectCount": 3,
    },
]

ANS_IMAGE_IDS = {3, 4, 5, 7, 13, 14, 16, 17, 19, 20}

ANS_CROPS = {
    "7-3-ans": {
        "page": "140",
        "box": [1385, 470, 1960, 625],
        "file": "images/figures/ch07_q03_ans.png",
        "note": "HSRP group diagram (active/virtual/standby) only",
    },
    "7-4-ans": {
        "page": "141",
        "box": [560, 380, 1180, 740],
        "file": "images/figures/ch07_q04_ans.png",
        "note": "HSRP normal operation ARP/forward diagram",
    },
    "7-5-ans": {
        "page": "141",
        "box": [1320, 40, 2000, 380],
        "file": "images/figures/ch07_q05_ans.png",
        "note": "HSRP failure: standby promotes to active",
    },
    "7-7-ans": {
        "page": "142",
        "box": [560, 430, 1180, 545],
        "file": "images/figures/ch07_q07_ans.png",
        "note": "HSRP virtual MAC = 0000.0c07.acXX diagram box only",
    },
    "7-13-ans": {
        "page": "143",
        "box": [545, 600, 1185, 980],
        "file": "images/figures/ch07_q13_ans.png",
        "note": "show standby brief with numbered column legend",
    },
    "7-14-ans": {
        "page": "143",
        "box": [1325, 450, 1995, 860],
        "file": "images/figures/ch07_q14_ans.png",
        "note": "Annotated show standby CLI box only",
    },
    "7-16-ans": {
        "page": "144",
        "box": [545, 620, 1185, 1100],
        "file": "images/figures/ch07_q16_ans.png",
        "note": "Annotated show standby output (lines 1-14)",
    },
    "7-17-ans": {
        "page": "144",
        "box": [1320, 725, 1990, 920],
        "file": "images/figures/ch07_q17_ans.png",
        "note": "HSRP v1 vs v2 comparison table only",
    },
    "7-19-ans": {
        "page": "145",
        "box": [560, 740, 1180, 880],
        "file": "images/figures/ch07_q19_ans.png",
        "note": "VRRP virtual MAC = 0000.5e00.01XX diagram box only",
    },
    "7-20-ans": {
        "page": "145",
        "box": [1365, 155, 2000, 505],
        "file": "images/figures/ch07_q20_ans.png",
        "note": "Annotated show vrrp output",
    },
}

QUESTION_CROPS = {
    "7-5": {
        "page": "136",
        "box": [1405, 485, 2000, 680],
        "file": "images/figures/ch07_q05.png",
        "note": "HSRP dual-router topology from question page",
        "source": "book_images/136.png",
    },
    "7-13": {
        "page": "138",
        "box": [640, 140, 1185, 275],
        "file": "images/figures/ch07_q13.png",
        "note": "show standby brief from question page",
        "source": "book_images/138.png",
    },
    "7-16": {
        "page": "139",
        "box": [635, 130, 1185, 505],
        "file": "images/figures/ch07_q16.png",
        "note": "show standby detailed from question page",
        "source": "book_images/139.png",
    },
    "7-20": {
        "page": "139",
        "box": [1415, 590, 1985, 880],
        "file": "images/figures/ch07_q20.png",
        "note": "show vrrp from question page",
        "source": "book_images/139.png",
    },
}
