# -*- coding: utf-8 -*-
"""Chapter 6 explanation override bodies (without leading 正解: line) + question defs.

Book pages (scan files): questions 128–131, answers 131–135.
Printed pages approx. 266–272 (Q) / 273–280 (A). 12 questions.
"""

# Explanation bodies only (正解 line is prepended by fill script)
CH6 = {
    "1": "EtherChannel（イーサチャネル）は、複数のイーサネットポートを1つの論理チャネルにグループ化する技術であり、シリアルポートでは使用できません（C）。\nEtherChannelはシスコが開発したポートチャネルテクノロジーですが、のちにIEEEによって802.3adで規定されました（B）。一般的にはリンクアグリゲーション（Link Aggregation）と呼ばれ、シスコ製以外の機器でも使用されています（E）。\nレイヤ3スイッチの場合、L2ポート（スイッチポート）とL3ポート（ルーテッドポート）の両方で使用可能です（A）。\nEtherChannelはSTPの下で動作し、チャネルグループ内の複数の物理ポートを1つのポートチャネルインターフェイスとして扱います（D）。",
    "2": "EtherChannelには、次のメリットがあります。\n・帯域幅の増加（B）……複数の物理リンクを1本の論理リンクとして扱うことで、フレームが転送可能な帯域幅が増加します。\n・耐障害性の向上（E）……チャネルグループ内の1つの物理リンクに障害が発生した場合、即時（STPの再計算なし）にグループ内の別のアクティブポートに振り分けることができるため、可用性と耐障害性が向上します。\n・ロードバランシング（A）……転送するフレームはチャネルグループ内の個々の物理ポートに振り分けられ、ロードバランシング（負荷分散）できます。\n・設定の簡素化（C）……1つのポートチャネルインターフェイスに対して設定変更を行うと、その設定はチャネルグループ内のすべての物理ポートに反映されるため、管理者の設定作業は簡素化できます。\nセキュリティ強化（D）、ブロードキャストストーム回避（F）、コリジョンドメイン分割（G）はEtherChannelのメリットではありません。",
    "3": "EtherChannelを構成する場合、チャネルグループ内のすべてのポートで次の項目の設定を同じにする必要があります。\n・同じ速度（10／100／1000Mbps）（C）\n・同じ二重モード（全二重／半二重）（C）\n・アクセスポートまたはトランクポートのいずれかに揃える（A）\n・アクセスポートの場合、同じVLANを割り当てる（E）\n・トランクポートの場合、ネイティブVLANおよびAllowed VLAN（許可VLAN）を揃える（B）\n・トランクポートの場合、同じトランクプロトコル（IEEE 802.1QまたはISL）に揃える\n・DTPを使用する場合、ネゴシエート結果として同じモード（トランクまたはアクセス）に揃える\ndescriptionコマンドは、個々のインターフェイス（ポート）に対して説明文を設定します。チャネルグループ内の個々の物理ポートで異なる説明文を設定できます（D）。",
    "4": "Catalystスイッチでは、次のいずれかのプロトコルを使用すると、ポートチャネル作成時に対向ポートとネゴシエートしてEtherChannelを動的に形成・維持することができます。\n・PAgP……Port Aggregation Protocol。シスコ独自のポート集約プロトコル（C）\n・LACP……Link Aggregation Control Protocol。IEEE 802.3ad標準のリンク集約制御プロトコル（D）\n設問は「シスコ独自」を求めているため、正解はPAgPです（C）。LAPD（A）やPAdP（B）は該当しません。",
    "5": "PAgPには、desirable（D）とauto（B）のモードがあります。passive（A）とactive（E）はLACPのモードです。\n● PAgPモード\n・desirable……ポートをアクティブネゴシエーションステートにする。PAgPパケットを送信し、積極的にチャネル形成をネゴシエーションする。対向ポートがdesirableまたはautoの場合、ポートチャネルを形成する\n・auto……ポートをパッシブネゴシエーションステートにする。PAgPパケットに応答するが、自身からはネゴシエーションを開始しない。対向ポートがdesirableの場合、ポートチャネルを形成する\n● LACPモード\n・active……ポートをアクティブネゴシエーションステートにする。LACPパケットを送信し、積極的にチャネル形成をネゴシエーションする。対向ポートがactiveまたはpassiveの場合、ポートチャネルを形成する\n・passive……ポートをパッシブネゴシエーションステートにする。LACPパケットに応答するが、自身からはネゴシエーションを開始しない。対向ポートがactiveの場合、ポートチャネルを形成する\non（C）はネゴシエートせずに固定でEtherChannelを設定するためのモードです。",
    "6": "ネゴシエートせずに固定でEtherChannelを設定する場合、channel-group mode onコマンドを使用します。\n構文（スタティックなEtherChannelの設定）:\n(config-if-range)#channel-group <channel-group-number> mode on ……（E）\nスタティックにEtherChannelを設定する場合、両側の機器でchannel-group mode onコマンドを使用する必要があります。その他の選択肢は不正なコマンドです。",
    "7": "動的なEtherChannelの設定では、プロトコルによって設定時のモードが異なります（解答5を参照）。\nPAgPとLACPに互換性はなく、EtherChannelの両端で同じプロトコルを使用する必要があります。チャネルグループの番号は、スイッチ上でローカルにポートチャネルを識別する番号なので、接続の対向機器と揃える必要はありません。\nDSW1ではchannel-group 2 mode autoコマンドを設定しています。これはPAgPモードであるため、対向でLACPモードのactiveやpassiveは使用できません（B、D）。\nautoモードはネゴシエーションに消極的なため、対向ではdesirableモードを使用する必要があります（C）。autoモードとautoモードではポートチャネルが形成できないため、注意が必要です（A）。on同士でもネゴシエートしませんが、本設問の対向要件としてはdesirableが正解です。",
    "8": "レイヤ3のEtherChannelを形成するには、次の手順で設定します。\n①論理ポートの作成\n(config)#interface port-channel <group-number>\n②論理ポートをレイヤ3（ルーテッドポート）に変更\n(config-if)#no switchport\n③論理ポートにIPアドレスを設定\n(config-if)#ip address <ip-address> <subnet-mask>\n④物理ポートをレイヤ3（ルーテッドポート）に変更\n(config-if-range)#no switchport\n⑤物理ポートにチャネルグループを設定\n(config-if-range)#channel-group <group-number> mode { on | desirable | auto | active | passive }\nEtherChannelではグループ化された複数の物理的なポートをチャネルグループといい、チャネルグループで扱う1つの論理ポートをポートチャネル（またはポートチャネルインターフェイス）といいます。\nIPアドレスは論理ポートに設定する必要があるため、選択肢Bのポートチャネル1インターフェイスが正解です。",
    "9": "設問の要件にはオープンスタンダードとあるので、標準プロトコルのLACPでEtherChannelを設定します。LACPでEtherChannelを設定するには、activeモードを指定します。レイヤ3スイッチの物理ポートは、デフォルトではレイヤ2ポートとして動作しているので、レイヤ3のEtherChannelを構成するには、物理ポートをレイヤ3ポートに変更する必要があります（A、B、C、D）。\nまた、物理ポートを設定する前に、論理ポートをレイヤ3ポートに変更する必要があります。論理ポートをレイヤ3ポートに変更することで、レイヤ3スイッチの仮想ルータに論理ポートを接続できます（E、F）。\nしたがって、物理側はno switchport＋channel-group 1 mode active（A）、論理側はinterface po 1＋no switchport＋IP設定（E）が正解です。desirableはPAgPなのでオープンスタンダードではありません（D）。switchportのままではL3になりません（C、F）。Bはinterfaceのスペル誤りもあり不正です。",
    "10": "show etherchannelコマンドは、EtherChannelの設定状況を表示します。\nEtherChannelの設定では、複数の物理ポートで速度や二重モードなどの設定を揃える必要があります。show interfacesコマンドの出力を比較すると、Fa0/1は「100Mb/s」、Fa0/2は「10Mb/s」と表示されており、2つの物理ポートの速度が異なっていることが確認できます。そのため、Fa0/2の状態は「FastEthernet0/2 is up, line protocol is down」と表示されるように、データリンク層レベルでダウンしています。以上から、選択肢Aが正解です。\n接続しているケーブルに問題がある場合、ポートは物理層レベルでダウンします（E）。\nshow interfacesの出力に「Full-duplex」と表示され、二重モードの設定はFa0/1とFa0/2で一致しています（B）。\nチャネルグループ番号は、対向の機器と一致させる必要はありません（C）。\nポートチャネルインターフェイスにIPアドレスを割り当てるのは、レイヤ3EtherChannelの場合です。今回は「Group state = L2」からわかるようにレイヤ2EtherChannelなので、IPアドレスを割り当てる必要はありません（D）。",
    "11": "show etherchannel summaryコマンドは、EtherChannelの設定情報の概要を表示します。\nDSW1の出力は、論理ポートはレイヤ2ポートとして動作していることを示しています（Po1(SU)のSフラグ）。したがって、no switchportコマンドは設定されていないと判断できます（A、E）。\nまた、「Protocol」は「LACP」となっているので、モードはactiveまたはpassiveが設定されていると判断できます（C、DはPAgPのdesirable／autoのため除外）。レイヤ2ポートとして動作し、なおかつプロトコルにLACPを使用するコマンドは、選択肢Bになります。",
    "12": "show lacp neighborコマンドは、対向スイッチのLACPの状態を表示します。\n出力の一番下の行の「Flags」列には、対向スイッチのモードが表示されます。「P」はpassiveモードを意味するため、対向スイッチのモードはpassiveであることがわかります（A）。\nFlagsの「A」はActive、「P」はPassiveです。desirable／autoはPAgP、onは静的設定であり、本出力からは読み取れません。",
}

QUESTIONS = [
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
        "answer": ["A", "B"],
        "selectCount": 2,
    },
    {
        "id": 2,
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
        "answer": ["A", "B", "C", "E"],
        "selectCount": 4,
    },
    {
        "id": 3,
        "question": "EtherChannelを設定するとき、チャネルグループ内で同じ設定にする必要がないのは次のどれですか。",
        "choices": {
            "A": "アクセスポートまたはトランクポートの設定",
            "B": "トランクポートにおけるネイティブVLANの設定",
            "C": "ポートのspeedおよびduplexの設定",
            "D": "ポートのdescriptionの設定",
            "E": "アクセスポートにおけるVLANの割り当て",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 4,
        "question": "EtherChannelを動的に形成および維持するためのシスコ独自のプロトコルは次のどれですか。",
        "choices": {
            "A": "LAPD",
            "B": "PAdP",
            "C": "PAgP",
            "D": "LACP",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 5,
        "question": "EtherChannelにおけるPAgPのモードは次のどれですか。（2つ選択）",
        "choices": {
            "A": "passive",
            "B": "auto",
            "C": "on",
            "D": "desirable",
            "E": "active",
        },
        "answer": ["B", "D"],
        "selectCount": 2,
    },
    {
        "id": 6,
        "question": "ネゴシエートしないでEtherChannelを設定するときのコマンドは次のどれですか。",
        "choices": {
            "A": "(config-if-range)#channel-group <channel-group-number> static",
            "B": "(config-if-range)#channel-group <channel-group-number> on",
            "C": "(config-if-range)#channel-group <channel-group-number> enable",
            "D": "(config-if-range)#channel-group <channel-group-number> active",
            "E": "(config-if-range)#channel-group <channel-group-number> mode on",
        },
        "answer": ["E"],
        "selectCount": 1,
    },
    {
        "id": 7,
        "question": (
            "2台のディストリビューションスイッチ間でEtherChannelを設定する必要があります。"
            "DSW1に次のコマンドを設定したとき、DSW2に必要なコマンドを選択してください。\n\n"
            "DSW1(config)#interface range gigabitethernet 1/1 - 2\n"
            "DSW1(config-if-range)#channel-group 2 mode auto\n"
            "DSW1(config-if-range)#switchport trunk encapsulation dot1q\n"
            "DSW1(config-if-range)#switchport mode trunk"
        ),
        "choices": {
            "A": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#channel-group 2 mode auto\n"
                "DSW2(config-if-range)#switchport trunk encapsulation dot1q\n"
                "DSW2(config-if-range)#switchport mode trunk"
            ),
            "B": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#channel-group 1 mode passive\n"
                "DSW2(config-if-range)#switchport trunk encapsulation dot1q\n"
                "DSW2(config-if-range)#switchport mode trunk"
            ),
            "C": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#channel-group 1 mode desirable\n"
                "DSW2(config-if-range)#switchport trunk encapsulation dot1q\n"
                "DSW2(config-if-range)#switchport mode trunk"
            ),
            "D": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#channel-group 2 mode active\n"
                "DSW2(config-if-range)#switchport trunk encapsulation dot1q\n"
                "DSW2(config-if-range)#switchport mode trunk"
            ),
            "E": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#channel-group 2 mode on\n"
                "DSW2(config-if-range)#switchport trunk encapsulation dot1q\n"
                "DSW2(config-if-range)#switchport mode trunk"
            ),
        },
        "answer": ["C"],
        "selectCount": 1,
        "imageNote": "DSW1 Gi1/1・Gi1/2 と DSW2 Gi3/1・Gi3/2 を2本リンクで接続",
    },
    {
        "id": 8,
        "question": (
            "ネットワーク管理者はチャネルグループ1に4つの物理インターフェイスをまとめて"
            "レイヤ3 EtherChannelを形成します。このとき、IPアドレスはどのインターフェイス上に"
            "設定する必要がありますか。"
        ),
        "choices": {
            "A": "最も番号の小さい物理インターフェイス",
            "B": "ポートチャネル1インターフェイス",
            "C": "最も番号の大きい物理インターフェイス",
            "D": "チャネルグループ内のいずれか1つのインターフェイス",
            "E": "チャネルグループ内のすべてのインターフェイス",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 9,
        "question": (
            "オープンスタンダードな方法によりレイヤ3 EtherChannelを構成する必要があります。"
            "設定として正しいものを選択してください。（2つ選択）"
        ),
        "choices": {
            "A": "interface range fa0/1 - 2\nno switchport\nchannel-group 1 mode active",
            "B": "intreface range fa0/1 - 2\nchannel-group 1 mode active",
            "C": "interface range fa0/1 - 2\nswitchport\nchannel-group 1 mode active",
            "D": "interface range fa0/1 - 2\nno switchport\nchannel-group 1 mode desirable",
            "E": "interface po 1\nno switchport\nip address 10.1.1.1 255.255.255.0",
            "F": "interface po 1\nswitchport\nip address 10.1.1.1 255.255.255.0",
        },
        "answer": ["A", "E"],
        "selectCount": 2,
    },
    {
        "id": 10,
        "question": (
            "2台のスイッチ同士を2本のリンクで接続し、EtherChannelで1つの仮想ポートとして"
            "使用したいと考えています。しかし、1つのポートがEtherChannelのポートとして"
            "適切に動作していません。次の出力を参照し、原因と考えられるものを選択してください。\n\n"
            "SW1#show etherchannel\n"
            "Channel-group listing:\n"
            "Group: 1\n"
            "Group state = L2\n"
            "Ports: 2  Maxports = 16\n"
            "Port-channels: 1  Max Port-channels = 16\n"
            "Protocol: LACP\n\n"
            "SW1#show interfaces fa0/1\n"
            "FastEthernet0/1 is up, line protocol is up (connected)\n"
            "… Full-duplex, 100Mb/s …\n\n"
            "SW1#show interfaces fa0/2\n"
            "FastEthernet0/2 is up, line protocol is down (notconnect)\n"
            "… Full-duplex, 10Mb/s …"
        ),
        "choices": {
            "A": "Fa0/1とFa0/2の速度が一致していない",
            "B": "Fa0/1とFa0/2の二重モードが一致していない",
            "C": "チャネルグループ番号が一致していない",
            "D": "ポートチャネルインターフェイスにIPアドレスを割り当てていない",
            "E": "Fa0/2に接続しているケーブルに問題がある",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 11,
        "question": (
            "2台のディストリビューションスイッチ間でEtherChannelを設定しました。"
            "DSW1の出力が次のような状態の場合、DSW2にはどのようなコマンドが設定されていると"
            "推察できますか。正しいものを選択してください。\n\n"
            "DSW1#show etherchannel summary\n"
            "…\n"
            "Group  Port-channel  Protocol  Ports\n"
            "1      Po1(SU)       LACP      Gi1/1(P) Gi1/2(P)\n"
            "（S=Layer2、U=in use、P=in port-channel）"
        ),
        "choices": {
            "A": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#no switchport\n"
                "DSW2(config-if-range)#channel-group 1 mode active"
            ),
            "B": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#channel-group 1 mode active"
            ),
            "C": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#channel-group 1 mode desirable"
            ),
            "D": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#channel-group 1 mode auto"
            ),
            "E": (
                "DSW2(config)#interface range gigabitethernet 3/1 - 2\n"
                "DSW2(config-if-range)#no switchport\n"
                "DSW2(config-if-range)#channel-group 1 mode desirable"
            ),
        },
        "answer": ["B"],
        "selectCount": 1,
        "imageNote": "DSW1 Gi1/1・Gi1/2 と DSW2 Gi3/1・Gi3/2 を2本リンクで接続",
    },
    {
        "id": 12,
        "question": (
            "次のスイッチの出力を参照し、対向デバイスのモードを選択してください。\n\n"
            "Switch#show lacp neighbor\n"
            "Flags: S - Slow LACPDUs, F - Fast LACPDUs, A - Active, P - Passive\n"
            "Channel group 1 neighbors\n"
            "Partner's information:\n"
            "Port Fa1/0/9  Flags SP …\n"
            "Port Fa1/0/11 Flags SP …"
        ),
        "choices": {
            "A": "passive",
            "B": "active",
            "C": "desirable",
            "D": "auto",
            "E": "on",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
]

ANS_IMAGE_IDS = {8, 10, 11, 12}

ANS_CROPS = {
    "6-8-ans": {
        "page": "133",
        "box": [1325, 175, 1995, 860],
        "file": "images/figures/ch06_q08_ans.png",
        "note": "L3 EtherChannel setup steps + syntax boxes only",
    },
    "6-10-ans": {
        "page": "134",
        "box": [545, 430, 1180, 720],
        "file": "images/figures/ch06_q10_ans.png",
        "note": "Annotated show etherchannel output (Group/L2/Ports/LACP)",
    },
    "6-11-ans": {
        "page": "134",
        "box": [1325, 220, 2000, 700],
        "file": "images/figures/ch06_q11_ans.png",
        "note": "Annotated show etherchannel summary CLI box only",
    },
    "6-12-ans": {
        "page": "135",
        "box": [545, 155, 1180, 555],
        "file": "images/figures/ch06_q12_ans.png",
        "note": "Annotated show lacp neighbor (P=passive)",
    },
}

QUESTION_CROPS = {
    "6-7": {
        "page": "129",
        "box": [560, 175, 1180, 360],
        "file": "images/figures/ch06_q07.png",
        "note": "DSW1-DSW2 dual Gi links topology (+ DSW1 config box)",
        "source": "book_images/129.png",
    },
    "6-10": {
        "page": "130",
        "box": [555, 250, 1185, 900],
        "file": "images/figures/ch06_q10.png",
        "note": "show etherchannel + show interfaces fa0/1-2 from question page",
        "source": "book_images/130.png",
    },
    "6-11": {
        "page": "130",
        "box": [1320, 160, 2000, 620],
        "file": "images/figures/ch06_q11.png",
        "note": "DSW1-DSW2 topology + show etherchannel summary with Po1(SU)",
        "source": "book_images/130.png",
    },
    "6-12": {
        "page": "131",
        "box": [555, 135, 1185, 450],
        "file": "images/figures/ch06_q12.png",
        "note": "show lacp neighbor CLI from question page",
        "source": "book_images/131.png",
    },
}
