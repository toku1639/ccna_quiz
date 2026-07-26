# -*- coding: utf-8 -*-
"""Chapter 4 explanation override bodies (without leading 正解: line)."""

CH4 = {
    "1": "VLAN（Virtual LAN）は、スイッチでネットワークを分割する機能です。VLANを使用すると、スイッチドネットワークにブロードキャストドメインを形成できます（C）。\nVLANでは物理的な接続に依存せずに仮想的なグループを形成できるため、部署ごとにネットワークへのアクセスを許可できます（A）。管理者はVLANの設定を変更するだけで、ネットワーク上のホストの追加・移動・削除を簡単に行えます（F）。\nVLANはブロードキャストドメインの数を増やしサイズを小さくできますが、選択肢Dの内容（コリジョンドメインを減らしながらブロードキャストドメインを大きくする）は誤りです。VLANでIPアドレスが節約されるわけではなく（B）、パケットフィルタリングを行うわけでもありません（E）。",
    "2": "VLANを利用する主なメリットは次のとおりです。\n・ブロードキャストドメインの分割……VLAN作成によりブロードキャストドメインが分割されサイズが小さくなり、ブロードキャストストームを抑制できます（D）。選択肢Fは数を減らしてサイズを大きくする記述なので誤りです。\n・論理的なセグメントの構成……VLAN単位で論理分割し、部署ごとにグループ化されたユーザが同じネットワークインフラを共有するため、帯域幅をより効果的に活用できます（A）。「多数の物理ネットワークが共有する」とするBは誤りです。\n・セキュリティの強化……重要なデータトラフィックとその他のトラフィックを分離し、高度なネットワークセキュリティを確保できます（E）。\n・柔軟なネットワーク設計……物理接続に依存せずユーザ追加や分離ができます。ただし選択肢Gは「物理的な接続変更が容易になる」としており趣旨がずれます。またVLANでトラブルシューティングが容易になるとはいえません（C）。",
    "3": "VLANを作成するには、グローバルコンフィギュレーションモードで vlan <vlan-id> を実行し、VLANコンフィギュレーションモードへ移行します。<vlan-id> にはカンマやハイフンで複数指定も可能です。\nオプションの name で識別しやすい名前を付けられます。省略するとVLAN番号に基づく名前になります（D）。\nVLANデータベースへの追加と保存が完了するのは、VLANコンフィギュレーションモードから別モードへ移行したタイミングです。設問ではまだモードを退出していないため、VLAN2の作成は完了していません（C）。したがって do show vlan を実行してもVLAN2は表示されません（A、B、Eは不可）。\n構文例:\n(config)#vlan <vlan-id>\n(config-vlan)#name <vlan-name>（省略可）\n(config-vlan)#exit（このタイミングで作成完了）",
    "4": "VLAN IDは0〜4095ですが、イーサネットで使用できるのは1〜1001および1006〜4094です。\n・0、4095……予約（システム内部）\n・1……標準（デフォルトVLAN）\n・2〜1001……標準（イーサネット用）\n・1002〜1005……標準（FDDI／トークンリング用デフォルトVLAN）\n・1006〜4094……拡張（イーサネット用拡張VLAN）\nデフォルトVLANは削除・名前変更できません。拡張VLANを使うにはVTPをトランスペアレントにする必要があります。したがってデフォルト設定のCatalystスイッチで追加・変更・削除できるのはVLAN 2〜1001です（B）。",
    "5": "スイッチポートは次のように分類されます。\n・アクセスポート……1つのVLANトラフィックのみ転送する\n・トランクポート……複数のVLANトラフィックを転送する\nアクセスポートは1つのVLANのみ関連付けられ、そのVLANトラフィックのみ転送します（D）。通常はエンドユーザのPCやサーバを接続します（C）。\nデフォルトですべてのVLANフレームが許可されるわけではなく（A）、ルータ接続専用の定義でもありません（B）。複数VLANの関連付けはトランク側の話です（E）。",
    "6": "アクセスポートには1つのVLANを関連付けられます。工場出荷時（デフォルト）ではVLAN 1が割り当てられています（B）。\nVLAN 0はシステム内部用でスイッチポートに割り当てられません（A）。32768は有効なVLAN IDではありません（E）。",
    "7": "アクセスポートのVLAN変更には (config-if)#switchport access vlan <vlan-id> を使います。\n未作成のVLAN IDを指定すると「% Access VLAN does not exist. Creating vlan <VLAN ID>」と表示され、指定VLANが自動作成されてフラッシュの vlan.dat に追加されます（A）。\n明示的にアクセスモードへしていなくても本コマンドは設定でき、指定VLANのアクセスポートとして動作します（Bは不可）。vlan.dat未作成の警告は出ません（E）。コマンド拒否やLEDオレンジ化も起きません（C、D）。",
    "8": "VLAN2を作成してFa0/1へ割り当てるには次が必要です。\n・Switch(config)#vlan 2（G）\n・Switch(config)#interface fastethernet 0/1（B）\n・Switch(config-if)#switchport access vlan 2（F）\ninterface vlan 2 は管理用SVIの作成です（A）。switchport mode access は明示的アクセス設定で、必須ではありません（E）。CとDは不正なコマンドです。",
    "9": "同じサブネットのIPでも、VLANが異なれば通信できません。原因はARP要求が届かないことです（E）。\nホストA（VLAN10）がホストB（VLAN20）へ通信しようとすると、同一ネットワークと判断してARP要求を出します。SW1はVLAN10で受信するため、VLAN10またはトランクにだけフラッディングし、VLAN20のポートへは転送しません。ホストBはARPを受け取れず、MAC解決に失敗します。\nFa0/1・Fa0/2はアクセス固定のためDTP未動作は本題の原因ではありません（A）。アクセスポートにallowed vlanは使えません（B）。DNS未設定も無関係です（C）。ホスト接続ポートをトランクにする必要もありません（D）。",
    "10": "スイッチポートに割り当てられているVLANは、次のコマンドで確認できます。\n・show vlan（G）\n・show interfaces … switchport（D）\n・show running-config（A）\n・show interfaces status（F）\nshow startup-config では現在の割り当て状況は確認できません（B）。show vtp status（C）、show interfaces trunk（E）、show ip interface brief（H）も本設問の確認手段としては不適切です。",
    "11": "トランクは1本の物理リンク上で複数VLANのトラフィックを伝送する技術です（G）。同じVLANが複数スイッチにまたがる場合、スイッチ間は一般にトランクで接続します（F）。フレームはタグ（VLAN識別情報）で区別され、IEEE 802.1Qではタグを使ってVLANを識別します（D）。\nブロードキャスト削減が主目的ではなく（B）、ループ回避はSTP（E）、ポートセキュリティはアクセスポート向け（C）です。ポイントツーポイント全二重が必須というわけでもありません（A）。",
    "12": "トランクは1つのリンク上で複数のVLANフレームを転送できます。Catalystスイッチで使うトランクプロトコルは次の2種類です。\n・IEEE 802.1Q（D）……IEEE標準\n・ISL（B）……シスコ独自\n両端で同じ種類のトランクプロトコルが必要です。一部機種はISL非対応です。\nIEEE 802.1D（E）はスパニングツリー、VTP（A）はVLAN管理、DTP（C）はトランクネゴシエーションのプロトコルです。",
    "13": "802.1QとISLの両方をサポートするスイッチでFa0/1を802.1Qトランクにするには、次を設定します。\n・(config)#interface fastethernet 0/1（A）\n・(config-if)#switchport trunk encapsulation dot1q（E）\n・(config-if)#switchport mode trunk（D）\nCatalyst 2950／2960など802.1Qのみの機種では encapsulation コマンド自体が使えません。CとFは不正な構文です。",
    "14": "IEEE 802.1Qはトランク上でフレームにタグを挿入してVLANを識別します。10MbpsのイーサネットIFでも使用できます（A）。ネイティブVLANをサポートし、ネイティブVLANのフレームはタグなしです（E）。ネイティブVLAN IDはトランク両端で一致させる必要があります（C）。\n全二重ポイントツーポイント必須ではありません（B）。トランクをセキュアポート（ポートセキュリティ有効）にはできません（D）。",
    "15": "設問のフレームはIEEE 802.1Q形式です。802.1Qは送信元MACとTypeの間に4バイトタグを挿入し、タグ内のVIDは12ビットです（A）。FCS（CRC）はタグを含めた状態で再計算されます（B）。\nISL形式ではなく（C）、ネイティブVLANはタグ付けされません（D）。FCSを新規追加するのはISL側の扱いです（E）。",
    "16": "ネイティブVLANは802.1Qトランクでタグを付けずに転送するVLANです（C、Dは誤り）。CDPなどの制御トラフィックは、デフォルトでネイティブVLAN上に転送されます（B）。\nデフォルトのネイティブVLANはVLAN1で有効です（Eは誤り）。全VLANをタグなしネイティブで流すとVLAN識別ができなくなります（A）。",
    "17": "DTP（Dynamic Trunking Protocol）は対向スイッチポートとネゴシエーションし、アクセスまたはトランクに決定するシスコ独自プロトコルです（D）。2種類のトランクプロトコル対応機種では802.1QかISLかも決定します。\nDTPフレームはトランク上でネイティブVLANとして送信されます（A）。動作モードはdesirable／auto／on／offなどで、デフォルトは機種依存です（Eは断定できない）。BはCDP、CはVTPの説明です。",
    "18": "DTPのポートモード組み合わせでトランクになるのは次です。\n・auto と trunk（C）\n・desirable と auto（D）\n・desirable と desirable（E）\n・trunk と trunk（G）\nautoとauto、access同士、accessとdesirableなどはトランクになりません（または制限付き）。特に auto と auto はアクセスになる点に注意します。",
    "19": "ポートが dynamic desirable／dynamic auto のときDTPを無効にはできません（A）。明示的に access または trunk に設定する必要があります（C、D）。\naccessにするとDTPは自動で無効になります。また (config-if)#switchport nonegotiate でもDTPを無効化できます。VTPドメインやSTP無効化とは無関係です（B、E）。",
    "20": "インターフェイスのトランク設定確認には show interfaces trunk（A）と show interfaces switchport（E）を使います。\nshow ip interface brief（B）、show switchport（C・不正）、show interfaces vlan（D）ではトランク詳細は確認できません。",
    "21": "設問出力は show vlan です。Ports欄にはアクセスポートのみ表示され、トランクは出ません（Fは誤り）。Fa0/5が表示されないのでトランクとして動作していると判断できます（B）。VLAN20のPortsにFa0/3があるため、Fa0/3はVLAN20関連付けです（Cは誤り）。\n後半（タイプ等）は show vlan brief では省略されます（Dは誤り）。name省略時のデフォルト名はVLAN0020形式です（E）。VLAN1および1002〜1005は削除・名前変更できません（A）。VLAN1の削除・改名はできません（Gは誤り）。",
    "22": "トランクはデフォルトでVLAN1〜4094を許可します。必要なVLANだけ許可するのがallowed VLANです。\n構文: (config-if)#switchport trunk allowed vlan <vlan-id>（B）\n複数はカンマ／ハイフンで指定します。add は追加用（E）、その他は不正です。",
    "23": "トランクの許可VLANから特定VLANを外すには次を使います。\n(config-if)#switchport trunk allowed vlan remove 100（C）\naddは追加、no vlan 100はVLAN自体の削除、その他は不正です。",
    "24": "ネイティブVLANはポートごとに変更でき、デフォルトはVLAN1です。変更コマンドは次です。\n(config-if)#switchport trunk native vlan 99（D）\nその他は不正な構文です。",
    "25": "デフォルトではVLAN1がネイティブのため、VLAN1フレームはタグなしで転送されます。VLAN1にもタグを付けたい場合の方法は次の2つです。\n・switchport trunk native vlan でネイティブを別VLANへ変更（B）\n・(config)#vlan dot1q tag native ですべてのVLANにタグ付与（E）\n前者では新しいネイティブはタグなしのまま残ります。全VLANへタグ付けしたい場合は後者を使います。nonegotiateはDTP無効化です（D）。",
    "26": "show running-config から Fa0/1 は switchport mode trunk でトランク動作し、native vlan 10 です。アクセスVLAN11の行があっても、最後にmode trunkがあるためトランクとして動作します。\nタグなしフレームを受信すると、ネイティブVLANであるVLAN10のフレームとして処理します（B）。",
    "27": "ホストAとホストDは同じVLAN1ですが通信できません。SW1とSW2のトランク出力でネイティブVLANが1と2で不一致です。タグなしフレームの扱いが両端で食い違うため通信に失敗します（A）。\nカプセル化・モード・ネットワークアドレス・VLAN2のactive有無が主因ではありません（B〜E）。",
    "28": "同一VLAN100のホスト間通信不可のとき、トランクで確認すべき主な一致項目は①トランクプロトコル②ネイティブVLAN③allowed VLANです。\n出力では両端ともdot1qトランクですが、ネイティブが100と10で不一致です。SW1はVLAN100をタグなし送信し、SW2はタグなしをVLAN10として処理するためホストBへ届きません。原因はネイティブVLAN不一致です（C）。",
    "29": "Fa0/8を802.1Qトランクにしたいのに形成されません。show interfaces … switchport と running-config から Administrative／Operational Mode が static access で、明示的にアクセス設定されています。これがトランク非形成の原因です（C）。\nデフォルトでVLAN1・1002〜1005は存在するため新規VLAN作成は不要（A）。L2ポートにIPは付けられません（B）。shutdownされておらず（D）、encapsulationもdot1qです（E）。",
    "30": "SW1のネイティブVLANは10、SW2は100です。SW1はVLAN10をタグなし送信し、SW2はタグなしをVLAN100として処理します。逆方向も同様に食い違うため、VLAN10とVLAN100のトラフィックは正しく転送されません（E）。\nネイティブ不一致でもトランク自体は形成されます（A、Cは誤り）。err-disabledにもなりません（B）。正しく転送されるわけでもありません（D）。",
    "31": "ホストAとホストDはVLAN10接続ですが、SW1のネイティブは10、SW2は11です。SW1はタグなし送信、SW2はVLAN11扱いするためFa0/10へ届かず通信不可です（B）。\nホストBとホストCはVLAN20ですが、SW2のallowed VLANが1〜15のためVLAN20はトランクで送れず通信不可です（D）。",
    "32": "VLAN間通信にはルーティングデバイス（ルータまたはL3スイッチ）が必要です。RT1のFa0/0にサブインターフェイスを置けば、1物理IFで複数VLANを相互接続できます（B）。仮想サブIFを使うため複数LAN IFは不要です（C）。ルータ〜スイッチ間は通常ストレートケーブルです（D）。\nトランク両端では同じカプセル化タイプが必要です（A）。ホストDとFは別VLANなのでRT1経由が必要（Eは誤り）。ホストBとCも別VLANなので同一デフォルトGWにはしません（Fは誤り）。",
    "33": "show vlan brief から Fa0/2=VLAN10、Fa0/3=VLAN20です。外部ルータがFa0/1接続のためRouter-on-a-stickを構成できます。必要な要素は①ルータのサブIF②スイッチのトランク③PCのデフォルトGWです。\nルータ側はサブIFに encapsulation dot1q <vlan-id> と各VLAN用IPを設定するAが正しく、encapsulationにVLAN IDがないDは誤りです。スイッチFa0/1を trunk にするEが必要です。Fa0/2-3は既にアクセス、OSPFやスイッチ管理IPはホスト間通信に不要です（B、C、F）。",
    "34": "ルータは Fa0.1（dot1Q 2 / 192.168.2.1）と Fa0.2（dot1Q 3 / 192.168.3.1）を持ち、各サブIF IPが当該VLANのデフォルトGWになります。ホストAはVLAN2、ホストBはVLAN3です。\nホストBのデフォルトGWが192.168.2.1（VLAN2用）になっており、正しくは192.168.3.1です。通信不可の原因はホストBのデフォルトGW誤りです（C）。ホストAのGWは正しいためBではありません。物理IFへのIP付与は不要です（E）。",
    "35": "SW1／SW2のトランク設定からVLAN10・20のトラフィックが想定されます。R1とSW1の接続は1本なので、サブIFを使ったRouter-on-a-stickが必要です。\nしたがって Fa0/0.10／Fa0/0.20 に encapsulation dot1q 10／20 と各IPを設定するBが正解です。物理IFに直接IPだけ付けるA、encapsulationなしのC、物理IFへencapsulationするDは不正です。",
    "36": "サブIFを使うVLAN間ルーティングはRouter-on-a-stickです。別方式としてレイヤ3スイッチを使います（B）。ブリッジ／L2スイッチ／リピータではVLAN間ルーティングできません。ルータ自体はRouter-on-a-stick側のデバイスです。",
    "37": "L3スイッチのVLAN間ルーティングでは、VLANを内部ルータへつなぐ仮想IFであるSVI（Switch Virtual Interface）を使います（D）。SVIにIPを付けて有効化すると、直接接続網がルーティングテーブルに載りVLAN間転送が可能になります。Serial／Loopback／PortChannel／Trunkそのものは本設問の答えではありません。",
    "38": "VTP（VLAN Trunking Protocol）はトランクで接続された複数スイッチ間でVLAN情報を共有するシスコ独自プロトコルです（C）。\nCDPは隣接機器情報収集、DTPはトランクネゴシエーション、ISLはトランクプロトコル、STPはループ防止です。",
    "39": "VTPにはサーバ／クライアント／トランスペアレントの3モードがあります。デフォルトはサーバです。変更は (config)#vtp mode {server|client|transparent} です。\nVLANを作成できるのはサーバとトランスペアレントです（E、C）。クライアントは作成できません。desirable／managementは不正なモード名です（B、D）。",
    "40": "必要なVLANのトラフィックだけをトランクへ流し、不要VLANを抑止する機能がVTPプルーニングです（C）。動的にallowed VLANに近い効果を持ち帯域を増やせます。ただしデフォルトVLAN（1、1002〜1005）は対象外です。\n設問図ではVLAN2の端末はSW1とSW3のみです。プルーニング有効時、SW5→SW4→SW1と不要通知が伝わり、SW1はホストAのブロードキャストをSW4へ転送しません。",
    "41": "出力は show vtp status で、VTP Operating Mode: Transparent です。トランスペアレントの特徴は次のとおりです。\n・自装置だけでVLANの作成・変更・削除ができる（B）\n・他スイッチからのVTPアドバタイズを転送する（C）\n・受信しても自VLAN DBへ保存しない（F）\n・自VLAN DBを他へ送信しない（G）\nリビジョンは常に0で、受信で増えません（Aは誤り）。show vtp ではなく show vtp status です（D）。出力からV2無効でv1動作です（Eは誤り）。",
    "42": "音声VLANは、1つのスイッチポートにCisco IP PhoneとPCを接続したとき、音声とデータを論理的に分離する機能です。CatalystはCDPで音声VLAN IDをPhoneへ通知し、Phoneは音声だけに802.1Qタグを付けます。設定はスイッチ側のアクセスポートで switchport voice vlan を使い、CDP有効が必要です。\nよって「1つのアクセスポート上にIP PhoneとPCを接続する」が正しい説明です（E）。トランク必須ではなく（A）、voiceは access vlan ではなく voice vlan で設定し（B、D）、CDP無効化は不要です（C）。",
    "43": "2ポートを持つIP Phoneは、一方をスイッチ、他方をPCへ接続できます。PCからのデータを受信したPhoneは、タグを付けずにそのままスイッチへ送ります（A）。Phone自身の音声にはVoice VLANのタグを付けて送ります（C）。ドロップやVLAN1／99タグ付与ではありません（B、D、E）。",
    "44": "Fa0/2は access で voice vlan 50、アクセスVLAN指定がないためデータ側はデフォルトVLAN1です。PCからのフレームはタグなしでVLAN1として扱われ、Phoneの音声はVLAN50タグ付きで送られます（C）。両方タグ付き／両方タグなし、PC送信不可、PCにVLAN1タグ、などは誤りです（A、B、D、E）。",
}

# Questions that get explanationImage from answer-page crops
ANS_IMAGE_IDS = {
    4,
    9,
    10,
    11,
    15,
    18,
    26,
    28,
    30,
    32,
    33,
    37,
    38,
    39,
    41,
    42,
    44,
}

# Answer-page figure crops: key -> meta (page is book_images basename)
# Page size 2532x1170; left column ~550-1210, right ~1320-2050
ANS_CROPS = {
    "4-4-ans": {
        "page": "089",
        "box": [560, 280, 1210, 560],
        "file": "images/figures/ch04_q04_ans.png",
        "note": "VLAN ID range table from answer page",
    },
    "4-9-ans": {
        "page": "090",
        "box": [560, 780, 1210, 1050],
        "file": "images/figures/ch04_q09_ans.png",
        "note": "ARP request blocked across VLAN10/20 diagram",
    },
    "4-10-ans": {
        "page": "090",
        "box": [1320, 300, 2050, 680],
        "file": "images/figures/ch04_q10_ans.png",
        "note": "show vlan output example with Ports annotation",
    },
    "4-11-ans": {
        "page": "091",
        "box": [1320, 280, 2050, 980],
        "file": "images/figures/ch04_q11_ans.png",
        "note": "Access-link vs trunk-link switch interconnection diagrams",
    },
    "4-15-ans": {
        "page": "093",
        "box": [560, 220, 1210, 620],
        "file": "images/figures/ch04_q15_ans.png",
        "note": "IEEE 802.1Q vs ISL comparison table",
    },
    "4-18-ans": {
        "page": "094",
        "box": [1320, 380, 2050, 820],
        "file": "images/figures/ch04_q18_ans.png",
        "note": "DTP port mode combination link-state table",
    },
    "4-26-ans": {
        "page": "097",
        "box": [560, 220, 1210, 480],
        "file": "images/figures/ch04_q26_ans.png",
        "note": "show running-config trunk/native vlan annotations",
    },
    "4-28-ans": {
        "page": "098",
        "box": [560, 200, 1210, 620],
        "file": "images/figures/ch04_q28_ans.png",
        "note": "SW1/SW2 switchport outputs highlighting native VLAN mismatch",
    },
    "4-30-ans": {
        "page": "099",
        "box": [560, 200, 1210, 480],
        "file": "images/figures/ch04_q30_ans.png",
        "note": "Native VLAN 10 vs 100 untagged frame mis-handling diagram",
    },
    "4-32-ans": {
        "page": "099",
        "box": [1390, 745, 1985, 1100],
        "file": "images/figures/ch04_q32_ans.png",
        "note": "Router-on-a-stick with Fa0/0.2/.3 + trunk encapsulation notes",
    },
    "4-33-ans": {
        "page": "101",
        "box": [560, 40, 1210, 580],
        "file": "images/figures/ch04_q33_ans.png",
        "note": "Router-on-a-stick configuration example with subinterfaces",
    },
    "4-37-ans": {
        "page": "102",
        "box": [560, 200, 1210, 700],
        "file": "images/figures/ch04_q37_ans.png",
        "note": "L3 switch SVI inter-VLAN routing internal diagram",
    },
    "4-38-ans": {
        "page": "102",
        "box": [1320, 250, 2050, 780],
        "file": "images/figures/ch04_q38_ans.png",
        "note": "VTP domain sync vs domain-name mismatch topology",
    },
    "4-39-ans": {
        "page": "103",
        "box": [560, 120, 1210, 420],
        "file": "images/figures/ch04_q39_ans.png",
        "note": "VTP operating modes comparison table (server/client/transparent)",
    },
    "4-41-ans": {
        "page": "103",
        "box": [1320, 280, 2050, 900],
        "file": "images/figures/ch04_q41_ans.png",
        "note": "Annotated show vtp status output (Transparent mode)",
    },
    "4-42-ans": {
        "page": "104",
        "box": [560, 200, 1210, 560],
        "file": "images/figures/ch04_q42_ans.png",
        "note": "Voice VLAN: tagged voice + untagged data on access port",
    },
    "4-44-ans": {
        "page": "105",
        "box": [560, 400, 1210, 820],
        "file": "images/figures/ch04_q44_ans.png",
        "note": "Voice VLAN50 tagged voice with untagged PC data on Fa0/2",
    },
}

# Preserve existing question-page crops for 4-32 / 4-35 (not overwritten here as ans)
QUESTION_CROPS_KEEP = {
    "4-32": {
        "page": "083",
        "box": [1420, 130, 1990, 440],
        "file": "images/figures/ch04_q32.png",
        "note": "RT1/SW1/SW2 VLAN2/VLAN3 trunk topology from question page",
        "source": "book_images/083.png",
    },
    "4-35": {
        "page": "085",
        "box": [1415, 160, 1975, 475],
        "file": "images/figures/ch04_q35.png",
        "note": "R1-SW1-SW2 topology + SW trunk CLI from question page (sidebar trimmed)",
        "source": "book_images/085.png",
    },
}

QUESTION_FIXES = {
    3: {
        "question": "次の出力を参照し、説明が正しいものを選択してください。（2つ選択）",
        "imageNote": "Switch>enable\nSwitch#configure terminal\nSwitch(config)#vlan 2\nSwitch(config-vlan)#name Sales\nSwitch(config-vlan)#",
    },
    7: {
        "question": "初期化されたCatalystスイッチで次のコマンドを実行すると、どうなりますか。",
        "imageNote": "Switch(config)#interface fastethernet 0/1\nSwitch(config-if)#switchport access vlan 10",
    },
    9: {
        "question": "次の設定がされているスイッチにホストAとホストBを接続しましたが、ホストAとホストBは通信することができません。通信できない原因として正しいものは次のどれですか。",
        "imageNote": "Fa0/1=VLAN10（ホストA 10.1.1.10/24）、Fa0/2=VLAN20（ホストB 10.1.1.11/24）、いずれも mode access / nonegotiate",
    },
    33: {
        "question": "次の図とスイッチの出力を参照し、Catalyst 2960スイッチに接続されたホストAとホストB間の通信を可能にするために必要な設定を選択してください。（2つ選択）",
        "choices": {
            "A": "Router(config)#interface fastethernet 0/0\nRouter(config-if)#no shutdown\nRouter(config-if)#interface fastethernet 0/0.1\nRouter(config-subif)#encapsulation dot1q 10\nRouter(config-subif)#ip address 192.168.10.1 255.255.255.0\nRouter(config-subif)#interface fastethernet 0/0.2\nRouter(config-subif)#encapsulation dot1q 20\nRouter(config-subif)#ip address 192.168.20.1 255.255.255.0",
            "B": "Switch(config)#interface range fastethernet 0/2 - 3\nSwitch(config-if-range)#switchport mode access",
            "C": "Router(config)#router ospf 1\nRouter(config-router)#network 192.168.10.0\nRouter(config-router)#network 192.168.20.0",
            "D": "Router(config)#interface fastethernet 0/0\nRouter(config-if)#no shutdown\nRouter(config-if)#interface fastethernet 0/0.10\nRouter(config-subif)#encapsulation dot1q\nRouter(config-subif)#ip address 192.168.10.1 255.255.255.0\nRouter(config-subif)#interface fastethernet 0/0.20\nRouter(config-subif)#encapsulation dot1q\nRouter(config-subif)#ip address 192.168.20.1 255.255.255.0",
            "E": "Switch(config)#interface fastethernet 0/1\nSwitch(config-if)#switchport mode trunk",
            "F": "Switch(config)#ip default-gateway 192.168.1.1\nSwitch(config)#interface vlan 1\nSwitch(config-if)#ip address 192.168.1.3 255.255.255.0\nSwitch(config-if)#no shutdown",
        },
    },
    34: {
        "question": "Catalyst 2960スイッチにVLAN2とVLAN3に所属するホストが接続されており、ルータと接続しているスイッチポートはトランクに設定しています。この構成においてホスト間の通信を実現するためルータに設定をしましたが、ホストAとホストB間の通信ができません。原因と考えられるものを選択してください。",
        "selectCount": 1,
        "answer": ["C"],
    },
    35: {
        "question": "図のネットワークでルータにVLAN間ルーティングを設定します。SW1とSW2の出力を参照し、R1のルータに設定するコマンドを選択してください。",
        "choices": {
            "A": "R1(config)#interface fa0/0\nR1(config-if)#ip address 10.1.10.1 255.255.255.0\nR1(config)#interface fa0/1\nR1(config-if)#ip address 10.1.20.1 255.255.255.0",
            "B": "R1(config)#interface fa0/0.10\nR1(config-subif)#encapsulation dot1q 10\nR1(config-subif)#ip address 10.1.10.1 255.255.255.0\nR1(config)#interface fa0/0.20\nR1(config-subif)#encapsulation dot1q 20\nR1(config-subif)#ip address 10.1.20.1 255.255.255.0",
            "C": "R1(config)#interface fa0/0.10\nR1(config-subif)#ip address 10.1.10.1 255.255.255.0\nR1(config)#interface fa0/0.20\nR1(config-subif)#ip address 10.1.20.1 255.255.255.0",
            "D": "R1(config)#interface fa0/0\nR1(config-if)#encapsulation dot1q 10\nR1(config-if)#ip address 10.1.10.1 255.255.255.0\nR1(config)#interface fa0/1\nR1(config-if)#encapsulation dot1q 20\nR1(config-if)#ip address 10.1.20.1 255.255.255.0",
        },
    },
}
