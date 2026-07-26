# -*- coding: utf-8 -*-
"""Chapter 14 explanation override bodies (without leading 正解: line) + question defs.

Book pages (scan files): questions 271–278L, answers 278R–293L.
Printed pages approx. P552–P596. 46 questions. Ch13 ends 270; Ch15 TOC on 293R.
"""

CH14 = {
    "1": "CDP（Cisco Discovery Protocol）は、隣接するシスコデバイスを検出し、プロトコルやアドレス情報などを知ることができるシスコ独自のプロトコルです（G、H）。直接接続されていないシスコデバイスの情報は検出できません（D、F）。CDPを使用すると、不適切なケーブリングやアドレス設定などのトラブルシューティングを行うことができます（A）。\nCDPはデータリンク層で動作し、ネットワーク層プロトコルに依存しません（C誤り）。このため、インターフェイスがデータリンク層レベルでアップしていれば、IPアドレス未設定でもCDPは動作します。CDPメッセージにはネットワーク層のアドレス情報も含まれるため、データリンク層動作だから収集できないとするEは誤りです。IEEE標準とするBも誤りです。",
    "2": "CDPはデフォルトで有効になっているため、インターフェイスがデータリンク層レベルで有効になると、CDPメッセージが自動的に送受信されます（A）。CDPメッセージはSNAPでカプセル化されて物理層に渡されます。SNAPはイーサネット、トークンリング、フレームリレー、ATMなどほとんどの物理メディアでサポートされるため、イーサネット以外でも使用可能です（D誤り）。\n各シスコデバイスは、自身の情報を含むCDPメッセージをマルチキャストアドレス01-00-0C-CC-CC-CCへ60秒間隔で送信します（Bの30秒、Cのブロードキャストは誤り）。受信したCDPメッセージは180秒間保持されます。CDPはグローバルまたはインターフェイス単位で無効にできます（E誤り）。",
    "3": "CDP機能を持つデバイスがCDPメッセージを受信しても、ほかのデバイスへ転送しません。そのためCDPは直接接続しているシスコデバイスのみ検出できます。ただし、隣接機器がリピータハブやCDP非対応スイッチの場合、CDPメッセージをフラッディングします。\n図ではRT2に直接つながるのはSW1とRT3、およびHUB1経由のSW2です。ハブはフラッディングするためSW2も検出できます。したがってRT2から検出できるのはSW1、SW2、RT3です（A、B、D）。RT1はSW1の先、SW3〜SW5はRT3の先にあり直接接続ではないため検出できません。",
    "4": "設問の出力はshow cdp neighborsコマンドによるものです（D）。このコマンドはCDPで検出された隣接デバイスの要約情報を表示します。検出デバイス名、接続インターフェイス、プラットフォームなどが1行ずつ並ぶ形式が特徴です。\nAはルーティングテーブル、BはMACアドレステーブル、Cは各インターフェイスのIP情報、Eはインターフェイス状態と統計情報を表示するコマンドで、設問の出力形式とは異なります。",
    "5": "show cdp neighborsは隣接デバイスを1行で表示し、ケーブリング確認に役立ちます。Device ID列にSwitch2とRouter1があるため、コマンド実行機器は両者の間にあるRouter2です（③＝I）。\nLocal Intrfceは自身のIF、Port IDは隣接側のIFです。トポロジよりRouter1のSer 1/0とRouter2のSer 1/1が接続されているので④はS1/1（G）。Switch2行のPort IDがFas 0/12のため、図の②はFa0/12（E）。Platform列からRouter1は1760シリーズなので①はCisco 1760（B）。",
    "6": "隣接シスコデバイスの情報はCDPで収集できます。show cdp neighborsのあとにdetailを付けると詳細情報が表示され、ネットワーク層アドレス（IPアドレス）も含まれます（D）。show cdp entry *もshow cdp neighbors detailと同じ詳細情報を出力します（A）。\nshow cdp neighbors単体は要約のみでIPは出ません（C）。show cdp addressやshow ip addressは不正なコマンドです（B、E）。",
    "7": "show cdp entry *は検出した全隣接デバイスの詳細を表示します。設問はCentral上で実行しBranchの情報を示しています。Entry addressのIPが10.1.1.2で、/30（255.255.255.252）ならホストは2つなのでCentral側は10.1.1.1です（D、A誤り）。PlatformよりBranchはCisco 2811です（C）。Centralの機種はこの出力からは分かりません（B誤り）。\nInterfaceは自身（Central）のIF、Port IDは隣接（Branch）のIFです。したがってCDPはCentralのSerial0/0/0で受信され（E）、Branch側はSerial0/0/1です（FのSerial0/0/0は誤り）。",
    "8": "CDPはデータリンク層で動作するため、インターフェイスにIPアドレスが未設定でもCDPメッセージを送信できます。メッセージには接続IFやプラットフォームなどは含まれますが、未設定のIP情報は含まれません（C）。\nIP未設定でもCDP自体は動作します（A誤り）。ほかのIFのIPを流用することはなく（B）、ネイバー情報すべてが消えるわけでも、他デバイスからの受信ができなくなるわけでもありません（D、E誤り）。",
    "9": "LLDP（Link Layer Discovery Protocol）は近隣探索プロトコルで、IEEE 802.1ABにより標準化されています。したがってシスコ独自とするBは誤りです。データリンク層で動作し、UDPで動作するわけではありません（C誤り）。TLV（Type／Length／Value）をサポートし、属性を使って情報をアドバタイズします（A）。\n送信間隔のデフォルトは30秒で、60秒ではありません（D誤り）。グローバルのlldp timer <sec>で間隔を変更できます（E）。",
    "10": "LLDPをデバイス全体で有効化するには(config)#lldp runを使います（A）。LLDPはデフォルトで無効です。再度無効化するにはno lldp runです。特定IFで受信／送信だけ止めるには(config-if)#no lldp receive／no lldp transmitを使います。lldp enable／lldp onは不正、lldp receive／transmitはIF単位の制御用です（B〜E）。",
    "11": "LLDPで収集した詳細情報を表示するにはshow lldp neighbors detail、またはshow lldp entry { * | <device-id> }を使います（D）。show lldpはグローバルな要約、show lldp neighborsは隣接の要約表示です。show lldp detail／show lldp allは不正なコマンドです。",
    "12": "リモートルータ（Telnetクライアント）からTCP/IP経由で他デバイスのVTYへログインを開始するには、EXECモードでtelnetコマンドを使います（B）。vty単体（A）は不正です。pingは接続性確認（C）、line vty 0 4はVTY設定モードへの移行（D）、loginはパスワード認証の有効化（E）で、ログイン開始コマンドではありません。",
    "13": "Cisco IOSでは、Telnet／SSHでリモートログインした状態から、Ctrl＋Shift＋6を押したあとxキーを押すと、セッションを保持したまま元デバイスのCLIへ戻れます（B）。これがセッションの中断です。exitはリモート側でセッションを終了するコマンドです（A）。その他のキー組み合わせは不正です。",
    "14": "Telnetセッションを中断したあとEnterを押すと、直前に中断したセッションが再開されます。設問ではRT2>でログインしていたため、再開後のプロンプトはRT2>です（D）。RT1のプロンプトに戻るわけではなく、特権モードのRT2#になるわけでもありません。",
    "15": "デフォルトではデバッグなどのログメッセージはコンソールポートにのみ出力されます。Telnet接続時にデバッグメッセージを表示するには、特権EXECでterminal monitorを実行する必要があります（C）。ほかの選択肢は不正なコマンドです。デバッグは特定プロセスの動作をリアルタイム表示でき、トラブルシュートに役立ちます。",
    "16": "syslogメッセージはファシリティ（facility）によって分類できます。ファシリティは0〜23の合計24種類あり、OSやアプリケーションによって意味合いが異なります。Cisco IOSがsyslogサーバへメッセージを送る際のデフォルトファシリティはlocal7です（D）。local4〜6やlocal8ではありません。",
    "17": "syslogの重大度（severity）は0〜7で、値が小さいほど重要度が高いです。対応は次のとおりです。\nEmergency（緊急）＝D、Alerts、Critical（重要）＝C、Errors（エラー）＝E、Warnings（警告）＝A、Notifications、Informational（情報）＝F、Debugging（デバッグ）＝B。\n設問の6つを重要度の高い順に並べると D → C → E → A → F → B です。",
    "18": "logging trap <severity>を使うと、syslogサーバへ送る重大度を制限できます。指定値以下（重大度の高い側）が送信されます。logging trap 4ではseverity 0〜4が送られ、5のNotifications（B）、6のInformational、7のDebuggingは送信されません。Emergency／Alerts／Errors／Warningsは0〜4に含まれるため送信されます。",
    "19": "ログをsyslogサーバへ送るにはlogging <ip-address>でサーバを指定し、送信レベル制限にはlogging trapを使います。severity 4以下ならlogging 172.16.1.254とlogging trap 4の組み合わせが正解です（C）。syslog serverやlogging server、trapへのアドレス併記などは不正な構文です。",
    "20": "logging trap notificationsを設定すると、severity数値0〜5（Emergency〜Notifications）が通知されます。ネットワークデバイスの再起動はこれに該当します（A）。syslog送信開始そのもの、debug実行時メッセージ（Debugging＝7）、ルートフラッピングはnotifications以下の対象外／別事象です（B、C、D）。",
    "21": "デバッグ出力の先頭には日付時刻、または起動からの経過時間がスタンプされます。タイムスタンプ設定は(config)#service timestamps debugです（C）。uptime／datetime［msec］などのオプションがあります。ほかの選択肢は不正な構文です。",
    "22": "コンピュータ内部にはクロックと呼ばれる独自の時計があり、システム起動直後から稼働して各種時刻サービスに使われます。これをシステムクロックといいます。Ciscoデバイスの現在のシステムクロックを表示するにはshow clockコマンドを使用します（A）。show system clockやshow system time、show clock systemなど他の選択肢は不正なコマンドです。",
    "23": "CiscoルータにはROM、RAM、NVRAM、フラッシュが内蔵されます。\n①起動に必要なプログラム……ROM（D）。POST（L）、ブートストラップ（B）、ROMモニタ（C）がここに属します。\n②稼働中の作業領域……RAM（E）。running-config（A）、ルーティングテーブル（I）など。\n③電源OFFでも消えず起動時設定を保持……NVRAM（J）。startup-config（F）、コンフィギュレーションレジスタ（H）。\n④読み書き可能で電源OFFでも消えない……FLASH（K）。IOSソフトウェアイメージ（G）を格納します。",
    "24": "フラッシュ上のIOSイメージを外部TFTPサーバへバックアップするには、特権EXECでcopy flash: tftp:を実行します（A）。コピー元ファイル名、リモートホスト、宛先ファイル名を入力します。running-configやnvramへのコピーはIOSイメージバックアップではありません。",
    "25": "RAM上の現在の設定（running-config）をTFTPなどへバックアップするにはcopy running-config tftp:を使います（B）。機器トラブル時や設定を戻すときに便利で、テキストとしてエディタでも確認できます。startup-configのコピーやnvram／flashへの保存は設問の「外部サーバへ」の目的と異なります。",
    "26": "NTP（Network Time Protocol）は、ネットワーク上の機器の時刻情報を同期するためのプロトコルです（C）。時刻を揃えるとログのタイムスタンプに基づくイベント解析が容易になります。SSHは安全な仮想端末、SNMPは監視制御、HTTPはWeb通信、STPはL2ループ防止です。",
    "27": "ルータをNTPクライアントにするには、グローバルでntp server <ip-address>を設定します（B）。ntp masterは自身をNTPサーバにするコマンドです（A）。ntp clientなど他の選択肢は不正です。",
    "28": "CiscoルータをNTPサーバとして動作させるにはntp masterを使います（C）。上位NTPサーバとの接続が失われた場合でも、自身の時刻データでサーバとして動作できます。ntp serverはクライアント設定、ntp peerは同レベル機器との相互同期、ntp authenticateは認証有効化です。",
    "29": "show ntp statusでNTPの動作状況を確認できます。同期中のNTPサーバのIPアドレスや、時刻が同期されているかなどが表示されます（A、C）。設定されているサーバ一覧やピアのバージョン／静的構成の有無など、設問の他選択肢の情報はこの出力の主目的ではありません。",
    "30": "NTPはサーバ認証をサポートします。クライアントが正規サーバか確認するには、サーバ／クライアント双方で認証を有効にしキーを作成します（A）。クライアント側ではサーバIPを指定し、認証キーを割り当てます（C）。サーバでのプライベートキー生成やタイムゾーン確認、バージョン確認は必須ではありません（B、D、E）。",
    "31": "SNMPはネットワーク機器を一元管理するプロトコルです。構成要素はMIB（A）、SNMPマネージャ（B）、SNMPエージェント（E）です。マネージャがエージェントから情報を集め解析し、エージェントは管理対象機器上で情報収集し応答／自発通知します。MIBは管理オブジェクトのデータベースです。SyslogサーバやPIDはSNMP構成要素ではありません。",
    "32": "SNMPエージェントはMIB（Management Information Base）というデータベースを保持します（D）。設定情報や統計などが含まれ、平常時はマネージャ要求に応答し、イベント時は自発的にメッセージを生成します。トポロジテーブル、LLDP、LSDB、MACアドレステーブルは別用途の表／プロトコルです。",
    "33": "SNMP監視にはポーリングとトラップがあります。ポーリングはマネージャが定期取得し、トラップはエージェントがイベント時に自発送信します。エージェントからマネージャへ送られるのはTrap（A）とInform（B）です。Informは到達確認付きでSNMPv2で追加されました。Get／Setはマネージャ側の要求系です。",
    "34": "エージェントがトラップを送るにはsnmp-server hostでマネージャのアドレス等を指定する必要があります（E）。あわせてsnmp-server enable trapsでトラップ送信を有効化しますが、設問の「トラップを送信するための設定」として正解はsnmp-server hostです。他の選択肢は不正な構文です。",
    "35": "SNMPv2cまではコミュニティ名（平文）で認証していました。SNMPv3でセキュリティが強化され、認証と暗号化が可能になり、ユーザ／グループ単位のセキュリティポリシーでアクセス制限ができます。ユーザベースのアクセスが最初に許可されたのはSNMPv3です（D）。",
    "36": "SNMPv1にはGetRequest、GetNextRequest、SetRequest、GetResponse、Trapがあります。SNMPv2（SNMPv2c）で追加されたのはGetBulkRequest（A）とInformRequest（B）です。GetBulkは複数情報の高速取得、Informは到達確認付きの自発通知です。",
    "37": "SNMPv3では認証・暗号化・メッセージ完全性が追加されました（F）。ユーザベースのアクセスが初めて許可されたバージョンでもあります（A）。ユーザ認証のためグループとユーザの定義が必要です（C）。セキュリティレベルはnoAuthNoPriv／authNoPriv／authPrivの3つで、2つとするBは誤り。コミュニティ認証（D）やGetBulk／Inform追加（E）はv2の話です。",
    "38": "Cisco IOS MIBを使い、TFTPサーバ上でIOS MIBの構成ファイルのオブジェクト番号を指定してルータ構成ファイルをバックアップできます。その際に使われるのはSNMPです（D）。LLDP／CDPは隣接通知、ARPはIP→MAC解決、FTPはファイル転送用で、このMIBバックアップ手順の主体ではありません。",
    "39": "NetFlowはルータを通過するトラフィック統計をフロー単位で収集します。主な目的は、アプリ／ユーザの継続監視（A）、トラフィック集計によるセキュリティ分析（D）、リソース使用に基づく従量課金（E）、測定に基づく設計などです。パケットキャプチャ目的ではなく（C）、セキュリティ機能そのものの実装でもありません（B）。",
    "40": "フローは次の7つのkeyフィールドの組み合わせで識別されます。入力インターフェイス（A）、ToS、L3プロトコル、送信元IP（C）、宛先IP（E）、送信元ポート、宛先ポート（G）。1つでも違えば別フローです。送信元MAC、出力IF、ネクストホップはkeyの必須一致条件として挙げられません。",
    "41": "Fa0で送受信IPv4をNetFlow v5で収集するには、IFでip flow ingressとip flow egressを有効にし、ip flow-export destinationでコレクタ（192.168.1.100／9996）を、ip flow-export version 5で版を指定します（C）。CEFはデフォルト有効のため必須ではありません。ingressのみ、またはegressのみでは送受信の両方を拾えません。",
    "42": "NetFlowで収集したキャッシュを確認するにはshow ip cache flowを使います（B）。パケットサイズ分布、キャッシュサイズ、アクティブ／非アクティブタイマ、フロー表（SrcIf／SrcIP／DstIf／DstIP／プロトコル／ポート／パケット数など）が表示されます。show ip flow exportはエクスポート設定の確認用です。",
    "43": "Flexible NetFlowは、固定7 keyに縛られずフィールドを選んでフローを柔軟に識別できます。コンポーネントはフローレコード、フローエクスポータ、フローモニタ、フローサンプラです。IPv4トラフィックを追跡するためにインターフェイスへ適用するのはフローモニタです（A）。レコードは識別定義、エクスポータは出力先、サンプラは抽出制限です。",
    "44": "IP SLAは測定用パケットを定期生成して特定アドレスへ送り、ネットワークのパフォーマンスを監視・測定するIOS機能です。エンドツーエンドの接続性確認（A）や、遅延・応答時間・パケットロスなどパフォーマンス監視（B）ができます。暗号化リモートアクセス、パケットフィルタ、事業者QoS保証そのものではありません（C〜E）。",
    "45": "IP SLAのICMPエコー動作はICMPパケットの頻度を定義します（D）。実行間隔はfrequencyで秒単位（ミリ秒ではない）（A誤り）。スケジューリングはテスト実行開始後は変更できません（B誤り）。送信元IPはデフォルトで宛先に最も近いIFのIPが使われ、宛先IPの設定は必要ですが送信元必須ではありません（C誤り）。",
    "46": "show ip sla statisticsでIP SLA計測結果を確認できます。Latest RTTは宛先までの往復時間（RTT）で、ネットワーク遅延の指標です（D）。Number of successesは成功回数、Operation time to liveは残り処理時間、Latest operation start timeは最新開始時刻、Latest operation return codeは戻りコードです。",
}


def _q(
    qid: int,
    question: str,
    choices: dict,
    answer: list,
    select_count: int | None = None,
    qtype: str | None = None,
    mapping_labels: list | None = None,
) -> dict:
    d: dict = {
        "id": qid,
        "question": question,
        "choices": choices,
        "answer": answer,
        "selectCount": select_count if select_count is not None else len(answer),
    }
    if qtype:
        d["type"] = qtype
    if mapping_labels:
        d["mappingLabels"] = mapping_labels
    return d


QUESTIONS = [
    _q(
        1,
        "CDPの説明として正しいものは次のどれですか。（3つ選択）",
        {
            "A": "CDPを使用するとケーブルリングミスによるトラブルを解決できる",
            "B": "IEEEで規定された標準プロトコルである",
            "C": "ネットワーク層で動作するプロトコルである",
            "D": "ブロードキャストドメイン内にあるシスコデバイスの情報を収集できる",
            "E": "データリンク層で動作するため、ネットワーク層のアドレス情報を収集できない",
            "F": "直接接続されていないシスコデバイスの情報を検出できる",
            "G": "直接接続された隣接するシスコデバイスの情報を収集できる",
            "H": "シスコ独自のプロトコルである",
        },
        ["A", "G", "H"],
        3,
    ),
    _q(
        2,
        "CDPの動作の説明として正しいものを選択してください。",
        {
            "A": "CDPはデフォルトで有効化されている",
            "B": "30秒間隔で定期的にCDPメッセージを送信している",
            "C": "CDPメッセージはブロードキャストで定期的に送信される",
            "D": "CDPメッセージはイーサネットインターフェイスのみサポートしている",
            "E": "CDPはグローバルで有効化され、特定インターフェイス上でのみ無効化できない",
        },
        ["A"],
    ),
    _q(
        3,
        "図を参照し、RT2でCDPを利用して検出できるデバイスを挙げてください。",
        {
            "A": "SW1",
            "B": "SW2",
            "C": "RT1",
            "D": "RT3",
            "E": "SW3",
            "F": "SW4",
            "G": "SW5",
            "H": "HUB1",
        },
        ["A", "B", "D"],
        3,
    ),
    _q(
        4,
        "次の出力を表示するためのコマンドを選択してください。",
        {
            "A": "show ip route",
            "B": "show mac-address-table",
            "C": "show ip interface",
            "D": "show cdp neighbors",
            "E": "show interfaces",
        },
        ["D"],
    ),
    _q(
        5,
        "次の図と出力を参照し、①〜④に当てはまるものを選択してください。",
        {
            "A": "Cisco 2811",
            "B": "Cisco 1760",
            "C": "Catalyst 2954",
            "D": "Fa0/0",
            "E": "Fa0/12",
            "F": "S1/0",
            "G": "S1/1",
            "H": "Router1",
            "I": "Router2",
            "J": "Switch2",
        },
        ["B", "E", "I", "G"],
        4,
        "mapping",
        ["①", "②", "③", "④"],
    ),
    _q(
        6,
        "隣接するCiscoルータのIPアドレスを確認できるコマンドは次のどれですか。（2つ選択）",
        {
            "A": "show cdp entry *",
            "B": "show cdp address",
            "C": "show cdp neighbors",
            "D": "show cdp neighbors detail",
            "E": "show ip address",
        },
        ["A", "D"],
        2,
    ),
    _q(
        7,
        (
            "図のようなネットワークにおいて2台のCiscoデバイスを接続しています。"
            "ルータ間のシリアルネットワークはサブネットマスク255.255.255.252を設定しています。"
            "次の出力を参照し、説明として正しいものを選択してください。（3つ選択）"
        ),
        {
            "A": "CentralのシリアルインターフェイスのIPアドレスは10.1.1.2である",
            "B": "CentralルータはCisco 2811である",
            "C": "BranchルータはCisco 2811である",
            "D": "CentralのシリアルインターフェイスのIPアドレスは10.1.1.1である",
            "E": "CDPメッセージはCentralのSerial0/0/0で受信された",
            "F": "CDPメッセージはBranchのSerial0/0/0から送信された",
        },
        ["C", "D", "E"],
        3,
    ),
    _q(
        8,
        (
            "CDPが有効になっているネイバーデバイスのインターフェイスで、"
            "IPアドレスが設定されていませんでした。そのときCDPはどのように動作しますか。"
            "正しい説明を選択してください。"
        ),
        {
            "A": "CDPは動作しない",
            "B": "CDPは動作するが、ほかのインターフェイスのIPアドレスを流用して通知する",
            "C": "CDPは動作するが、ネイバーのIPアドレスの情報は通知されない",
            "D": "CDPは動作するが、ネイバーの情報はすべて通知されない",
            "E": "CDPは動作するが、ほかのデバイスからの情報を受信しない",
        },
        ["C"],
    ),
    _q(
        9,
        "LLDPの説明として正しいものは次のどれですか。（2つ選択）",
        {
            "A": "TLVをサポートしている",
            "B": "シスコ独自のプロトコルである",
            "C": "UDPで動作する",
            "D": "LLDPは60秒間隔で送信される",
            "E": "LLDPの送信間隔を変更することができる",
        },
        ["A", "E"],
        2,
    ),
    _q(
        10,
        "LLDPをグローバルに有効化するためのコマンドは次のどれですか。",
        {
            "A": "lldp run",
            "B": "lldp enable",
            "C": "lldp receive",
            "D": "lldp on",
            "E": "lldp transmit",
        },
        ["A"],
    ),
    _q(
        11,
        "LLDPで収集したすべての情報を表示するコマンドは次のどれですか。",
        {
            "A": "show lldp",
            "B": "show lldp detail",
            "C": "show lldp neighbors",
            "D": "show lldp neighbors detail",
            "E": "show lldp all",
        },
        ["D"],
    ),
    _q(
        12,
        "リモートルータからVTY（仮想端末）にログインを開始するために使用するIOSコマンドは次のどれですか。",
        {
            "A": "Router#vty",
            "B": "Router#telnet",
            "C": "Router#ping",
            "D": "Router(config)#line vty 0 4",
            "E": "Router(config-line)#login",
        },
        ["B"],
    ),
    _q(
        13,
        "リモートデバイス上でTelnetセッションを中断する方法は次のどれですか。",
        {
            "A": "exitコマンド",
            "B": "[Ctrl] + [Shift] + [6]キーを押したあとに、[x]キーを押す",
            "C": "[Ctrl] + [x]キーを押す",
            "D": "[Ctrl] + [Alt] + [6]キーを押したあとに、[x]キーを押す",
            "E": "[Ctrl] + [Alt] + [X]キーを押したあとに、[6]キーを押す",
        },
        ["B"],
    ),
    _q(
        14,
        (
            "RT1にコンソール接続している管理者が、次の出力のように192.168.12.2へTelnet接続して"
            "RT2へリモートログインしました。さらに、Ctrl＋Shift＋6のあとxでセッションを中断して"
            "RT1のEXECモードへ戻ってきました。このとき、Enterキーを押すと、どのプロンプトが表示されますか。"
        ),
        {
            "A": "RT1#",
            "B": "RT1>",
            "C": "RT2#",
            "D": "RT2>",
        },
        ["D"],
    ),
    _q(
        15,
        (
            "あるルータへTelnet接続した管理者が、デバッグを実行してメッセージをモニタリングするために"
            "必要なコマンドは次のどれですか。"
        ),
        {
            "A": "#monitor debug",
            "B": "#debug terminal",
            "C": "#terminal monitor",
            "D": "#terminal debug enable",
            "E": "#service monitor",
        },
        ["C"],
    ),
    _q(
        16,
        "Syslogメッセージのデフォルトのファシリティは次のどれですか。",
        {
            "A": "local4",
            "B": "local5",
            "C": "local6",
            "D": "local7",
            "E": "local8",
        },
        ["D"],
    ),
    _q(
        17,
        "次のSyslogメッセージのseverityを重要度の高い順に並べてください。",
        {
            "A": "Warnings",
            "B": "Debugging",
            "C": "Critical",
            "D": "Emergency",
            "E": "Errors",
            "F": "Informational",
        },
        ["D", "C", "E", "A", "F", "B"],
        6,
        "ordered",
        ["①", "②", "③", "④", "⑤", "⑥"],
    ),
    _q(
        18,
        (
            "次のコマンドを実行したとき、送信されないトラップを選択してください。\n"
            "Router(config)#logging trap 4"
        ),
        {
            "A": "Emergency",
            "B": "Notifications",
            "C": "Alerts",
            "D": "Errors",
            "E": "Warnings",
        },
        ["B"],
    ),
    _q(
        19,
        (
            "172.16.1.254のSyslogサーバへseverity4以下のSyslogメッセージを送信するための"
            "正しい設定を選択してください。"
        ),
        {
            "A": "(config)#syslog server 172.16.1.254\n(config)#logging trap 4",
            "B": "(config)#logging server 172.16.1.254\n(config)#logging trap 0 4",
            "C": "(config)#logging 172.16.1.254\n(config)#logging trap 4",
            "D": "(config)#logging trap 4 172.16.1.254",
            "E": "(config)#syslog server 172.16.1.254\n(config)#logging trap 0 4",
        },
        ["C"],
    ),
    _q(
        20,
        (
            "次のコマンドを設定した場合、どのようなイベントが通知されますか。"
            "正しいものを選択してください。\n"
            "(config)#logging 10.1.1.10\n"
            "(config)#logging trap notifications"
        ),
        {
            "A": "ネットワークデバイスの再起動",
            "B": "syslogサーバへのログ送信の開始",
            "C": "debugコマンド実行時のメッセージ",
            "D": "ルートフラッピングの発生",
        },
        ["A"],
    ),
    _q(
        21,
        "デバッグメッセージのタイムスタンプを設定するためのコマンドは次のどれですか。",
        {
            "A": "(config)#service debug timestamps",
            "B": "(config)#enable debug timestamps",
            "C": "(config)#service timestamps debug",
            "D": "(config)#debug timestamps enable",
            "E": "(config)#debug service timestamps",
        },
        ["C"],
    ),
    _q(
        22,
        "Ciscoデバイスのシステムクロックを表示するコマンドは次のどれですか。",
        {
            "A": "show clock",
            "B": "show system clock",
            "C": "show system time",
            "D": "show clock system",
        },
        ["A"],
    ),
    _q(
        23,
        (
            "Ciscoルータに内蔵されているメモリとそれに関連する用語をすべて、①〜④に分類してください。\n"
            "①ルータが起動するために必要なプログラムが格納されている\n"
            "②ルータが稼働中、動作するために必要な多くの情報を格納している\n"
            "③電源をオフにしても内容が消えないメモリで、ルータの起動時に使用される設定を格納しておく\n"
            "④読み書き可能なメモリで、ルータの電源をオフにしても内容は消えない"
        ),
        {
            "A": "running-config",
            "B": "ブートストラップ",
            "C": "ROMモニタ",
            "D": "ROM",
            "E": "RAM",
            "F": "startup-config",
            "G": "Cisco IOSソフトウェアイメージ",
            "H": "コンフィギュレーションレジスタ",
            "I": "ルーティングテーブル",
            "J": "NVRAM",
            "K": "FLASH",
            "L": "POST",
        },
        ["B,C,D,L", "A,E,I", "F,H,J", "G,K"],
        4,
        "mapping",
        ["①", "②", "③", "④"],
    ),
    _q(
        24,
        "IOSイメージを外部サーバへバックアップする際に使用するコマンドは次のどれですか。",
        {
            "A": "#copy flash: tftp:",
            "B": "#copy running-config nvram:",
            "C": "#copy running-config flash:",
            "D": "#copy flash: nvram:",
            "E": "#copy nvram: tftp:",
        },
        ["A"],
    ),
    _q(
        25,
        "RAMにある現在のコンフィギュレーションを外部サーバへバックアップする際に使用するコマンドは次のどれですか。",
        {
            "A": "#copy flash: host:",
            "B": "#copy running-config tftp:",
            "C": "#copy startup-config tftp:",
            "D": "#copy running-config nvram:",
            "E": "#copy running-config startup-config",
        },
        ["B"],
    ),
    _q(
        26,
        "ネットワークデバイスの時刻同期を行うために利用されるプロトコルは次のどれですか。",
        {
            "A": "SSH",
            "B": "SNMP",
            "C": "NTP",
            "D": "HTTP",
            "E": "STP",
        },
        ["C"],
    ),
    _q(
        27,
        "CiscoルータをNTPクライアントに設定するコマンドは次のどれですか。",
        {
            "A": "(config)#ntp master",
            "B": "(config)#ntp server <ip-address>",
            "C": "(config)#ntp client",
            "D": "(config)#ntp service enable",
            "E": "(config)#ntp mode client",
        },
        ["B"],
    ),
    _q(
        28,
        "CiscoルータをNTPサーバとして動作させるコマンドは次のどれですか。",
        {
            "A": "ntp server",
            "B": "ntp peer",
            "C": "ntp master",
            "D": "ntp authenticate",
            "E": "ntp primary",
        },
        ["C"],
    ),
    _q(
        29,
        (
            "show ntp statusコマンドの出力で表示される情報には何がありますか。"
            "正しいものを選択してください。（2つ選択）"
        ),
        {
            "A": "時刻を同期しているNTPサーバのIPアドレス",
            "B": "設定されているNTPサーバ",
            "C": "時刻が同期されているか",
            "D": "NTPピアのバージョン",
            "E": "NTPピアが静的に構成されているか",
        },
        ["A", "C"],
        2,
    ),
    _q(
        30,
        (
            "NTPクライアントとして動作しているデバイスで、NTPサーバを信頼できるデバイスとして"
            "構成するにはどのような設定が必要ですか。適切な設定を選択してください。（2つ選択）"
        ),
        {
            "A": "NTP認証を有効にする",
            "B": "NTPサーバでプライベートキーを作成する",
            "C": "NTPサーバのIPアドレスを指定する",
            "D": "タイムゾーンを確認する",
            "E": "NTPのバージョンを確認する",
        },
        ["A", "C"],
        2,
    ),
    _q(
        31,
        "SNMPの構成要素は次のどれですか。（3つ選択）",
        {
            "A": "MIB",
            "B": "SNMPマネージャ",
            "C": "Syslogサーバ",
            "D": "PID",
            "E": "SNMPエージェント",
        },
        ["A", "B", "E"],
        3,
    ),
    _q(
        32,
        "SNMPエージェントが保持するデータベースは次のどれですか。",
        {
            "A": "トポロジテーブル",
            "B": "LLDP",
            "C": "LSDB",
            "D": "MIB",
            "E": "MACアドレステーブル",
        },
        ["D"],
    ),
    _q(
        33,
        "SNMPエージェントによって生成されるメッセージは次のどれですか。（2つ選択）",
        {
            "A": "Trap",
            "B": "Inform",
            "C": "Get",
            "D": "Set",
        },
        ["A", "B"],
        2,
    ),
    _q(
        34,
        "SNMPエージェントがトラップを送信するための設定は次のどれですか。",
        {
            "A": "(config)#ip snmp host",
            "B": "(config)#snmp-server location",
            "C": "(config)#ip snmp traps",
            "D": "(config)#snmp-server enable traps",
            "E": "(config)#snmp-server host",
        },
        ["E"],
    ),
    _q(
        35,
        "ユーザベースのアクセスが最初に許可されたSNMPのバージョンは次のどれですか。",
        {
            "A": "SNMPv1",
            "B": "SNMPv2",
            "C": "SNMPv2c",
            "D": "SNMPv3",
        },
        ["D"],
    ),
    _q(
        36,
        "SNMPv2で追加されたコマンドは次のどれですか。（2つ選択）",
        {
            "A": "GetBulkRequest",
            "B": "InformRequest",
            "C": "GetRequest",
            "D": "GetNextRequest",
            "E": "GetResponse",
        },
        ["A", "B"],
        2,
    ),
    _q(
        37,
        "SNMPv3の説明として正しいものは次のどれですか。（3つ選択）",
        {
            "A": "ユーザベースのアクセスが最初に許可されたバージョンである",
            "B": "セキュリティレベルはauthPrivとauthNoPrivの2つである",
            "C": "ユーザ認証を行うために、グループとユーザを定義する必要がある",
            "D": "コミュニティストリングによる認証が行われる",
            "E": "GetBulkRequestとInformRequestのメッセージが追加された最初のバージョンである",
            "F": "認証、暗号化、メッセージの完全性の機能が追加された",
        },
        ["A", "C", "F"],
        3,
    ),
    _q(
        38,
        "Cisco IOS MIBを利用してルータ構成をバックアップする際に使われるプロトコルはどれですか。",
        {
            "A": "LLDP",
            "B": "CDP",
            "C": "ARP",
            "D": "SNMP",
            "E": "FTP",
        },
        ["D"],
    ),
    _q(
        39,
        "NetFlowを使用する目的は次のどれですか。（3つ選択）",
        {
            "A": "ネットワークを利用するアプリケーションやユーザの監視",
            "B": "ネットワークセキュリティの実装",
            "C": "パケットキャプチャ",
            "D": "セキュリティ分析",
            "E": "従量制の課金",
        },
        ["A", "D", "E"],
        3,
    ),
    _q(
        40,
        (
            "NetFlowで、同一のフローであると識別するために一致しなければならないフィールドは"
            "次のどれですか。（4つ選択）"
        ),
        {
            "A": "入力インターフェイス",
            "B": "送信元MACアドレス",
            "C": "送信元IPアドレス",
            "D": "出力インターフェイス",
            "E": "宛先IPアドレス",
            "F": "ネクストホップアドレス",
            "G": "宛先ポート番号",
        },
        ["A", "C", "E", "G"],
        4,
    ),
    _q(
        41,
        (
            "図のようなネットワークにおいて、RT1のFa0インターフェイスで送受信されるIPv4トラフィックを"
            "計測するためにNetFlowを設定します。NetFlowはバージョン5を使用します。"
            "正しい設定を選択してください。"
        ),
        {
            "A": (
                "(config)#interface fastethernet 0\n"
                "(config-if)#ip flow ingress\n"
                "(config-if)#ip flow egress\n"
                "(config)#ip cef\n"
                "(config)#ip flow-export destination 192.168.1.100 9996"
            ),
            "B": (
                "(config)#interface fastethernet 0\n"
                "(config-if)#ip flow ingress\n"
                "(config)#ip cef\n"
                "(config)#ip flow-export destination 192.168.1.100 9996\n"
                "(config)#ip flow-export version 5"
            ),
            "C": (
                "(config)#interface fastethernet 0\n"
                "(config-if)#ip flow ingress\n"
                "(config-if)#ip flow egress\n"
                "(config)#ip flow-export destination 192.168.1.100 9996\n"
                "(config)#ip flow-export version 5"
            ),
            "D": (
                "(config)#interface fastethernet 0\n"
                "(config-if)#ip flow egress\n"
                "(config)#ip flow-export destination 192.168.1.100 9996\n"
                "(config)#ip flow-export version 5"
            ),
        },
        ["C"],
    ),
    _q(
        42,
        "NetFlowで収集したキャッシュ情報を確認することができるコマンドは次のどれですか。",
        {
            "A": "show ip flow export",
            "B": "show ip cache flow",
            "C": "show ip flow",
            "D": "show ip netflow",
            "E": "show netflow sampling",
        },
        ["B"],
    ),
    _q(
        43,
        "Flexible NetFlowでIPv4トラフィックを追跡するためにインターフェイスに適用するのは次のどれですか。",
        {
            "A": "フローモニタ",
            "B": "フローレコード",
            "C": "フローエクスポータ",
            "D": "フローサンプラ",
        },
        ["A"],
    ),
    _q(
        44,
        "IP SLAの説明として正しいものは次のどれですか。（2つ選択）",
        {
            "A": "特定の宛先へパケットを送信し、定期的な接続性の確認ができる",
            "B": "ネットワークパフォーマンスの測定を行うことができる",
            "C": "IPパケットを暗号化して安全にリモートアクセスを行うことができる",
            "D": "パケットのフィルタリングによってセキュリティレベルを高めることができる",
            "E": "インターネットを利用する際に事業者がIPパケットのサービス品質が保証される",
        },
        ["A", "B"],
        2,
    ),
    _q(
        45,
        "IP SLAのICMPエコー動作の説明として正しいものは次のどれですか。",
        {
            "A": "IP SLA動作の実行間隔はミリ秒単位で指定する",
            "B": "IP SLA動作のスケジューリングはいつでも変更することができる",
            "C": "ICMPパケットを送信するために、送信元と宛先の両方のIPアドレスを設定する必要がある",
            "D": "ICMPパケットの頻度を定義する",
        },
        ["D"],
    ),
    _q(
        46,
        "IP SLAのICMPエコー動作で、宛先アドレスまでのネットワークの遅延を確認できる項目は次のどれですか。",
        {
            "A": "Number Of successes",
            "B": "Operation time to live",
            "C": "Latest operation start time",
            "D": "Latest RTT",
            "E": "Latest operation return code",
        },
        ["D"],
    ),
]

# Question figures / answer figures (IDs)
QUESTION_IMAGE_IDS = [3, 4, 5, 7, 14, 41]
ANS_IMAGE_IDS = [6, 14, 28, 29, 42, 46]

# Absolute coords on full 2532x1170 spreads — refined after visual QA
QUESTION_CROPS = {
    "14-3": {
        "page": "271",
        "box": [520, 800, 1205, 1060],
        "file": "images/figures/ch14_q03.png",
        "note": "RT1-SW1-RT2-HUB1/SW2-RT3 topology for CDP detection",
        "source": "book_images/271.png",
    },
    "14-4": {
        "page": "271",
        "box": [1340, 95, 1990, 320],
        "file": "images/figures/ch14_q04.png",
        "note": "R2# show cdp neighbors output (command redacted)",
        "source": "book_images/271.png",
    },
    "14-5": {
        "page": "271",
        "box": [1355, 540, 1990, 855],
        "file": "images/figures/ch14_q05.png",
        "note": "Switch1-Router1-Router2-Switch2 + show cdp neighbors blanks",
        "source": "book_images/271.png",
    },
    "14-7": {
        "page": "272",
        "box": [530, 470, 1175, 760],
        "file": "images/figures/ch14_q07.png",
        "note": "Central-Branch serial + Central#show cdp entry *",
        "source": "book_images/272.png",
    },
    "14-14": {
        "page": "273",
        "box": [545, 760, 1175, 940],
        "file": "images/figures/ch14_q14.png",
        "note": "RT1#telnet 192.168.12.2 ... RT2> CLI",
        "source": "book_images/273.png",
    },
    "14-41": {
        "page": "277",
        "box": [580, 500, 1145, 710],
        "file": "images/figures/ch14_q41.png",
        "note": "RT1 Fa0 with NetFlow collector 192.168.1.100 UDP/9996",
        "source": "book_images/277.png",
    },
}

ANS_CROPS = {
    "14-6-ans": {
        "page": "280",
        "box": [520, 55, 1200, 1020],
        "file": "images/figures/ch14_q06_ans.png",
        "note": "【show cdp neighbors detailコマンドの出力例】 annotated",
        "source": "book_images/280.png",
    },
    "14-14-ans": {
        "page": "282",
        "box": [545, 280, 1195, 535],
        "file": "images/figures/ch14_q14_ans.png",
        "note": "Telnet suspend/resume annotated CLI (Ctrl+Shift+6 then x)",
        "source": "book_images/282.png",
    },
    "14-28-ans": {
        "page": "286",
        "box": [1360, 320, 1990, 880],
        "file": "images/figures/ch14_q28_ans.png",
        "note": "【時刻データの同期】 NTP server/peer diagrams",
        "source": "book_images/286.png",
    },
    "14-29-ans": {
        "page": "287",
        "box": [530, 210, 1185, 430],
        "file": "images/figures/ch14_q29_ans.png",
        "note": "【show ntp statusコマンドの出力例】",
        "source": "book_images/287.png",
    },
    "14-42-ans": {
        "page": "291",
        "box": [1345, 200, 2005, 1085],
        "file": "images/figures/ch14_q42_ans.png",
        "note": "【show ip cache flowコマンドの出力例】 annotated NetFlow table",
        "source": "book_images/291.png",
    },
    "14-46-ans": {
        "page": "293",
        "box": [540, 470, 1190, 760],
        "file": "images/figures/ch14_q46_ans.png",
        "note": "【show ip sla statisticsコマンドの出力例】 Latest RTT etc.",
        "source": "book_images/293.png",
    },
}
