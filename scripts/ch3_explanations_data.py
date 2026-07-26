# -*- coding: utf-8 -*-
"""Chapter 3 explanation override bodies (without leading 正解: line)."""

CH3 = {
    "1": "新規ルータを設定するための管理アクセス（管理接続）を行うには、ルータにコンソール接続をする必要があります。コンソール接続は、ルータのコンソールポートとPCのシリアルポートを専用のロールオーバーケーブルで直接接続します。このとき、管理者のPCにはターミナルソフト（通信ソフト）を準備する必要があります。ターミナルソフトを介してルータへシリアル通信でコマンドを送り、設定や管理を行います。\n以上から、PC（A）、コンソールポート（B）、ターミナルソフト（D）、ロールオーバーケーブル（F）が正解です。\nVTY（仮想端末）（C）は、TelnetやSSHでリモートから管理アクセスを行うための仮想ポートです。VTYへアクセスするにはルータ側にあらかじめ設定が必要で、工場出荷時の新規ルータではTelnet／SSHによるリモート接続はできません。",
    "2": "ルータの起動時にコンフィギュレーションファイルが存在しない場合、「Would you like to enter the initial configuration dialog? [yes/no]:」というメッセージが表示され、セットアップモードを開始するか確認します。ルータを初期状態で起動すると、NVRAMにstartup-configが格納されていないため、同様のメッセージで起動します（E）。\nyesを選択すると対話形式の初期設定プログラムが実行されます（A）。noを選択するとCLI（Command Line Interface）で設定を行うことができます（F）。\nyesでGUI設定ができるわけではなく（B）、IOS未発見が原因でもありません（C）。また、起動時に必ず表示されるわけではなく、startup-configがある場合はこの確認は出ません（D）。",
    "3": "Cisco IOSの代表的なCLIモードは次のとおりです。\n①IPアドレスを設定できる……インターフェイスコンフィギュレーションモード Router(config-if)#（D）\n②ホスト名を設定できる……グローバルコンフィギュレーションモード Router(config)#（A）\n③限られた情報表示やping……ユーザEXECモード Router>（B）\n④全設定の表示・消去・デバッグ……特権EXECモード Router#（E）\nラインコンフィギュレーションモード Router(config-line)#（C）はコンソールやVTYの設定用です。",
    "4": "出力結果の末尾（画面左下）に「--More--」が表示された場合、表示に続きがあることを示します。「--More--」表示時のキー操作は次のとおりです。\n・スペースキー……続きを1画面ずつ表示する（B）\n・Enterキー……続きを1行ずつ表示する（A）\n・その他のキー……出力表示を中止する（C）",
    "5": "Cisco IOSでは、誤ったコマンド入力時に原因特定に役立つエラーメッセージが表示されます。一般的なものは次のとおりです。\n・% Incomplete command.……入力したコマンドが不完全（後ろに引数が足りない）（D）\n・% Ambiguous command: 'xx'……入力文字数が不十分でコマンドを識別できなかった（B）\n・% Unknown command or computer name, or unable to find computer address.……コマンドが存在しない／名前解決失敗（E）\n・% Invalid input detected at '^' marker.……「^」が指す位置の構文が誤っている（C）",
    "6": "ルータは起動時にNVRAM内のstartup-configをRAMへロードし、running-configとして実行します。したがって再起動後に使われる設定を確認するコマンドは show startup-config です（D）。\nshow running-config（A）は稼働中の設定、show flash:（B）はフラッシュ内のファイル一覧です。show setup-config／show backup-config（C、E）は不正なコマンドです。",
    "7": "Catalystスイッチを初期化するには、startup-configに加え、フラッシュメモリ内のvlan.dat（VLAN関連情報）も削除する必要があります。手順は次のとおりです。\n①startup-configの削除……# erase startup-config（B）\n②vlan.datの削除……# delete vlan.dat（D）\n③スイッチの再起動……# reload（A）\n①と②の順番は前後しても構いません。",
    "8": "ICMPエコー要求はレイヤ2でカプセル化されるため、宛先MACがARPテーブルにない場合はARP解決を待ってパケットがバッファされ、最初の数パケットがタイムアウトして成功率が100%未満になり得ます。取得したMACはしばらくキャッシュされるため、直後の再実行では100%になります。\n図ではスイッチとTFTPサーバが同一ネットワーク（ブロードキャストドメイン）にないため、デフォルトゲートウェイのMACをARPで解決する必要があり、Cが正解です。\nL2スイッチにルーティングテーブルはない（B）。ストアアンドフォワードだけでタイムアウトするとは限らず（D）、MACテーブル検索だけでは自装置のpingがタイムアウトしません（A）。ブロードキャストストームなら再実行でも100%にはなりません（E）。",
    "9": "ping <IP-address> の後ろに付けられる主なオプションは次のとおりです。\n・data……パディングデータのパターン（デフォルト0xABCD）\n・df-bit……Don't Fragmentビットをオン（デフォルトオフ）\n・repeat……送信回数（デフォルト5）\n・size……データサイズ（デフォルト100バイト）\n・source……送信元IPアドレスまたは名前を指定（C）。未指定時は出力インターフェイスのIPが送信元になる\n・timeout……応答待ち時間（デフォルト2秒）\n・validate……応答データの検証（デフォルトno）\npingはICMP（レイヤ3）を使うため、標準pingでは宛先／送信元ポート番号や出力インターフェイス、プロトコルの指定はできません（A、B、D、E）。プロトコル指定などは拡張pingの領域です。",
    "10": "拡張pingでは、送信元IPをルータ上の任意アドレスに変えたり、パケット数・サイズ・タイムアウトなどを変更したりでき、より高度な疎通確認ができます。実行するには特権EXECモードで ping とだけ入力してEnterします（宛先IPを付けない）。\n拡張pingで指定できる主な項目は、プロトコル（レイヤ3）、ターゲットIPアドレス（B）、リピートカウント＝パケット数（C）、データグラムサイズ（D）、タイムアウト、送信元アドレス（インターフェイス名指定可）などです。\nTCP／UDPなどのトランスポート層プロトコル指定（A）や二重モード指定（E）はできません。",
    "11": "tracerouteを使うと、パケットが宛先に到着するまでのルート（通過するルータ）を確認できます。Cisco IOSではUDPデータグラムを使い、IPヘッダのTTLを1ずつ増やしながら経路を調べます。途中ルータはTTLが0になるとICMP時間超過を返し、最終宛先はICMPポート到達不能でトレース終了を通知します。\n出力から、R1→TFTPサーバへのトレースは1行目「10.1.3.2」（R3）→2行目「10.1.5.2」（R4）を経由しているため、使用ルートは R1 → R3 → R4 です（B）。途中破棄なら2行目以降に * * * が出ます。",
    "12": "通常、スイッチ（またはルータ）の設定で最初に行うのは識別情報となる名前付けです。ホスト名はプロンプト先頭に表示され、Telnetなどで遠隔操作する際にどの機器か判別しやすくなります。デフォルトのホスト名は「Switch」です。\n変更にはグローバルコンフィギュレーションモードで hostname <name> を使います（E）。A、B、Dは不正なコマンド、Cの ip host は名前とIPのマッピング登録（名前解決用）です。",
    "13": "スイッチにIPアドレスを設定すると、離れた場所からTelnet／SSHで管理アクセスしたり、SNMPで監視したりといったリモート管理が可能になります（E）。\nフレーム転送はMACアドレスに基づくため、同一LAN上のホスト間通信のためにスイッチへIPは不要です（B）。デフォルトゲートウェイをホストへ提供するのはルータ等のルーティングデバイスです（A）。ARP応答やVLAN機能の実装とも直接関係ありません（C、D）。",
    "14": "Catalyst 2960などのレイヤ2スイッチが持つイーサネットインターフェイスはスイッチポートであり、レイヤ3のIPアドレスは割り当てできません（A）。代わりに、スイッチ内部の仮想的な管理インターフェイス（デフォルトはVLAN 1）にIPを割り当てます（D）。\nコンソール（B）、VTY（C）、AUX（E）は管理アクセス用の回線で、ここにIPを設定することはできません。",
    "15": "異なるネットワークから新規CatalystスイッチへTelnet接続するには、管理用IPアドレス（F）、リモート到達のためのデフォルトゲートウェイ（D）、およびVTYパスワードなどTelnet受け入れ設定（E）が必要です。\nコンソールパスワード（A）やポートセキュリティ（B）、MACアドレス設定（G）は必須ではありません。VLANインターフェイスはデフォルトでVLAN 1が存在するため、新規作成（C）は必須ではありません。",
    "16": "ホストAからSW2への通信はルータを挟む異ネットワーク間通信です。レイヤ2スイッチでは物理ポートにIPを付けず、管理VLAN（通常VLAN 1）にIPを割り当て、所属LAN上のルータIFをデフォルトゲートウェイにします。SW2側LANのルータIFは192.168.2.254なので、vlan 1にIP、グローバルで ip default-gateway 192.168.2.254、あわせて no shutdown が必要です（E）。",
    "17": "Catalystスイッチに設定したデフォルトゲートウェイは show running-config で確認できます（A）。選択肢B、C、Eではデフォルトゲートウェイは表示されず、Dは不正なコマンドです。",
    "18": "FCS（Frame Check Sequence）にはCRC値が格納され、受信側が再計算して不一致ならエラーと判断してフレームを破棄します（CRCエラー）。原因はNIC／ケーブル不良のほか、全二重／半二重の不一致などです。\n検出数はインターフェイス統計の input errors（各種エラー合計）（D）と CRC（CRC不一致）（E）で確認できます。BW／DLYは帯域・遅延、runtsは最小サイズ未満フレームのカウンタです。",
    "19": "show interfaces status はスイッチポートの要約を一覧表示します。\n・Status……connected／notconnect／disabled など。Fa0/5はconnectedなので「ケーブル未接続」（D）は誤り。Fa0/6はnotconnectで、shutdownならdisabledになるため（F）も誤り\n・Vlan……アクセスならVLAN番号、トランクならtrunk。Fa0/1はアクセス（A）、Fa0/2はトランク（B）\n・Duplex／Speed……a-full／a-100はオートネゴ結果の全二重／100Mbps（E）。全二重ではコリジョンは発生しないためFa0/2の（C）も正しい\nハブ接続なら半二重になりやすいが、Fa0/4は全二重なので（G）は誤り。",
    "20": "MACアドレステーブルにはVLAN番号、MACアドレス、学習タイプ、ポート番号が格納されます（B）。学習タイプはダイナミックとスタティックがあり、ダイナミックは再起動で消去されます（A）。確認は show mac-address-table（または show mac address-table）で、show address-table（C）ではありません。デフォルトエージングタイムは300秒で50秒ではありません（D）。ブロードキャストFFFF.FFFF.FFFFはテーブルに登録されません（E）。1ポートに複数MACを登録でき（F）、最大サイズ超過時は空きができるまで新宛先フレームはフラッディングされます（G）。",
    "21": "0010.7b98.32ac はMACアドレステーブルに未登録です。未知のユニキャスト宛フレームを受信したスイッチは、受信ポートを除くすべてのポートへフラッディングします（C）。破棄（A）、デフォルトゲートウェイ転送（B）、ARPリクエスト送信（D）ではありません。",
    "22": "学習されたMACは一定時間参照がないと削除されます。この時間をエージングタイムといい、デフォルトは300秒（5分）です（D）。",
    "23": "エージングタイムの変更には mac-address-table aging-time コマンドを使います（C）。例: (config)# mac-address-table aging-time 1800",
    "24": "接続機器同士で速度・二重モードが合っていないと正しく通信できません。スイッチポートはデフォルトでオートネゴシエーション有効です。固定で全二重にするには (config-if)# duplex full を使います（E）。",
    "25": "PoE（Power over Ethernet）はUTPケーブル上で電力を供給する技術です（B）。IEEE 802.3af／802.3atなどで標準化されており、Cisco独自技術ではありません（Eは誤り）。受電デバイスが設定しきい値を超える電力を要求すると、ポートをシャットダウンして err-disabled にできます（D）。しきい値より少ない消費で落とすわけではありません（C）。PPPとは無関係です（A）。",
    "26": "Ciscoルータに電源を投入すると、最初にPOST（Power-On Self Test）でハードウェアを自己診断し、問題がなければIOSのロードを開始します（C）。NVRAMはコンフィグ格納用メモリ（D）、SETUPはstartup-configがない場合の初期設定対話（B）、STPはループ回避のL2プロトコル（A）、PoEはLANケーブル給電（E）です。",
    "27": "Ciscoルータのイーサネットインターフェイスは、工場出荷時に次のような設定です。IPアドレスは未設定（no ip address）（Cは誤り）、インターフェイスは shutdown（B）、speed／duplex は auto（A、D、Eは固定値ではない）です。したがって設定されているコマンドとして正しいのは shutdown です（B）。",
    "28": "インターフェイスへのIP設定は (config-if)# ip address <ip> <subnet-mask> です。／27のマスクは255.255.255.224なので、Eが正しい構文とマスクの組み合わせです。Aはマスクが／28相当（.240）で誤り、Bは mask キーワードが不正、Cは address だけでは不正、DのCIDR表記（／27）はこのコマンドでは使えません。",
    "29": "ルータインターフェイスをDHCPクライアントにするには (config-if)# ip address dhcp を使います（C）。ISPなどからグローバルアドレスを自動取得する用途で使います。",
    "30": "show interfaces では「物理層状態, line protocol is データリンク層状態」の形で表示されます。シリアルでは左側がキャリア検知、右側がキープアライブ等のデータリンク状態を示します。\n①up/up……物理・データリンクとも正常。レイヤ2通信が可能（D）。ping成功（A）はL3の話なので該当しない\n②up/down……物理は正常だがデータリンクに問題。カプセル化不一致（E）、クロック未設定（F）、キープアライブなし（H）など\n③administratively down/down……ローカルでshutdownされている（B）\n④down/down……物理層異常。ケーブル不良・未接続（G）、対向側shutdown（C）、対向電源オフなど",
    "31": "「administratively down, line protocol is down」は shutdown により管理的に無効化されている状態です（D）。カプセル化不一致やキープアライブ未受信は通常 up/down、対向電源オフやケーブル断は down/down になります。シリアルのカプセル化デフォルトはHDLCです。",
    "32": "インターフェイスに設定したIPとサブネットマスクを確認できるのは show running-config（A）と show protocols（D）です。show ip interface brief はIPと状態は出ますがマスクは出ません。show startup-configは保存済み設定、show fastethernet 0 は不正です。",
    "33": "ルータインターフェイスの状態確認に使えるのは show interfaces（A）、show protocols（B）、show ip interface（C）、show ip interface brief（D）です。show running-configは設定確認用、show ip protocolsはルーティングプロトコル用、show interfaces briefは不正です。",
    "34": "Catalyst 2960（L2）の物理ポートはデフォルトで no shutdown、IPはポートごとではなくスイッチ全体（管理IF）に1つ割り当てます。ルータの物理IFはデフォルトで shutdown、IFごとにIPを割り当てます。したがって B と E が正しいです。",
    "35": "スイッチとルータの主な違いは転送方式です。\n①Catalyst 2960スイッチ……宛先MACに基づくレイヤ2転送（B）、デフォルト no shutdown（D）、転送時にMACアドレステーブルを参照（E）\n②ルータ……宛先IPに基づくレイヤ3転送（A）、デフォルト shutdown（C）、転送時にルーティングテーブルを参照（F）",
    "36": "図の出力は show ip interface brief です（C）。Serial0/0/0 の Status が administratively down なので、管理的に無効です。解決には Serial0/0/0 で no shutdown を実行します（E）。shutdownは無効化、カプセル化変更やIP変更、ケーブル交換はこの出力だけでは第一選択ではありません。",
    "37": "Ciscoルータで接続トラブル確認に使えるのは ping（到達性）（A）、show interfaces（IFのIPや状態）（B）、show ip route（ルーティングテーブル）（C）です。show terminalは端末設定表示、tracert／ipconfigはWindowsコマンドです。",
    "38": "show ip interface brief でRT1のS0/0/0が line protocol down（Statusはup）なら、データリンク層に問題があります。シリアルで line protocol down になる典型原因は、カプセル化不一致、DCEからのクロック未受信／clock rate不足、キープアライブ／認証失敗、ケーブル接触不良などです。したがって A と B が妥当です。\nIPがサブネット外やマスク誤りなら別の症状、ケーブル完全断なら物理Statusもdown、管理ダウンなら administratively down になります。",
    "39": "出力はRT1のFa0に対する show interfaces です。Full-duplex とあるためRT1 Fa0は全二重（C）。ログでは対向SW1 Fa0/1が半二重と報告されデュプレックス不一致です（B）。半二重側は送信中の受信をコリジョンとみなしジャムを送り、全二重側ではCRCエラーが増えます（F）。Last clearing ... never からカウンタ未クリア（D）。RT1が半二重（A）やSW1が全二重（E）、10Mbps（G）は出力と矛盾。Encapsulation ARPA（H）は正しいが、設問の正解セット外です。",
    "40": "logging synchronous を設定すると、入力途中にログが割り込んでも入力中のコマンドが新しい行に再表示され、続き入力とログの可読性が上がります。コンソールやVTYのラインコンフィギュレーションモードで設定します（A）。\nno logging console（B）はコンソールログ無効、privilege level 15（C）はログイン直後を特権EXECに、logging console 7（D）はコンソールログ重大度の指定です。Eは不正コマンドです。",
    "41": "ルータ初期設定ではDNS名前解決が有効です。コマンドとして認識できない文字列はホスト名と解釈され、ブロードキャストでDNS問い合わせ＝IPアドレスへの解決を試みます（B）。解決中はプロンプト操作ができなくなるため、一般に no ip domain-lookup で無効化します。タイプミス時に自動修正や類似コマンド実行はしません。",
    "42": "インターフェイス説明文は (config-if)# description <string> で設定します（C）。show running-config や show interfaces で確認できます。グローバルモードでの description や banner は用途が異なります。",
    "43": "Linuxでは ip route でルーティングテーブル、ip addr show でNICのIP／MACなどを確認できます。\n①デフォルトゲートウェイ……default via のアドレス → 192.168.100.1\n②ホストIP……inet のアドレス → 192.168.100.111\n③サブネットマスク……／24 → 255.255.255.0\n④MAC……link/ether の値 → 09:00:26:38:8f:84\n⑤ベンダーコード（OUI）……MAC前半3オクテット → 09:00:26",
    "44": "Windowsでは route print でローカルルーティングテーブルを表示できます。\n①デフォルトゲートウェイ……宛先0.0.0.0のゲートウェイ → 192.168.0.1\n②ホストIP……自ホスト経路（マスク255.255.255.255）などから → 192.168.0.3\n③サブネットマスク……接続ネットワークのネットマスク → 255.255.255.0\n④MAC……インターフェイス一覧の物理アドレス → 319d230d6583\n⑤ベンダーコード（OUI）……MAC前半3オクテット → 319d23",
}

# Questions that get explanationImage from answer-page crops
ANS_IMAGE_IDS = {
    1, 3, 5, 9, 10, 17, 18, 23, 27, 29, 30, 35, 39, 41, 43, 44,
}

# Answer-page figure crops: key -> meta (page is book_images basename)
# Page size 2532x1170; left column ~550-1210, right ~1320-2050
ANS_CROPS = {
    "3-1-ans": {
        "page": "060",
        "box": [560, 300, 1210, 580],
        "file": "images/figures/ch03_q01_ans.png",
        "note": "Console connection diagram (DB-9 / rollover / RJ-45) from answer page",
    },
    "3-3-ans": {
        "page": "060",
        "box": [1320, 520, 2050, 1050],
        "file": "images/figures/ch03_q03_ans.png",
        "note": "IOS CLI modes table (prompt vs role) from answer page",
    },
    "3-5-ans": {
        "page": "061",
        "box": [560, 450, 1210, 720],
        "file": "images/figures/ch03_q05_ans.png",
        "note": "Common IOS CLI error messages table from answer page",
    },
    "3-9-ans": {
        "page": "062",
        "box": [1360, 60, 2050, 480],
        "file": "images/figures/ch03_q09_ans.png",
        "note": "ping source option topology and IP header comparison from answer page",
    },
    "3-10-ans": {
        "page": "063",
        "box": [560, 520, 1210, 820],
        "file": "images/figures/ch03_q10_ans.png",
        "note": "Extended ping example topology with source IP change from answer page",
    },
    "3-17-ans": {
        "page": "066",
        "box": [560, 180, 1210, 580],
        "file": "images/figures/ch03_q17_ans.png",
        "note": "show running-config with management IP and default-gateway annotations",
    },
    "3-18-ans": {
        "page": "066",
        "box": [1360, 480, 2050, 920],
        "file": "images/figures/ch03_q18_ans.png",
        "note": "show interfaces counters highlighting input errors and CRC",
    },
    "3-23-ans": {
        "page": "068",
        "box": [560, 700, 1210, 860],
        "file": "images/figures/ch03_q23_ans.png",
        "note": "mac-address-table aging-time 1800 CLI example from answer page",
    },
    "3-27-ans": {
        "page": "069",
        "box": [560, 200, 1210, 480],
        "file": "images/figures/ch03_q27_ans.png",
        "note": "Factory-default FastEthernet running-config (shutdown/duplex auto)",
    },
    "3-29-ans": {
        "page": "069",
        "box": [1360, 200, 2050, 620],
        "file": "images/figures/ch03_q29_ans.png",
        "note": "ip address dhcp example and show ip interface brief Method=DHCP",
    },
    "3-30-ans": {
        "page": "070",
        "box": [560, 60, 1210, 780],
        "file": "images/figures/ch03_q30_ans.png",
        "note": "Four serial interface status combinations with causes from answer page",
    },
    "3-35-ans": {
        "page": "072",
        "box": [560, 50, 2050, 580],
        "file": "images/figures/ch03_q35_ans.png",
        "note": "Layer-2 and Layer-3 forwarding comparison diagrams from answer page",
    },
    "3-39-ans": {
        "page": "073",
        "box": [1360, 40, 2050, 280],
        "file": "images/figures/ch03_q39_ans.png",
        "note": "Duplex mismatch RT1 full vs SW1 half diagram from answer page",
    },
    "3-41-ans": {
        "page": "074",
        "box": [560, 300, 1210, 1000],
        "file": "images/figures/ch03_q41_ans.png",
        "note": "DNS lookup enabled vs no ip domain-lookup CLI comparison",
    },
    "3-43-ans": {
        "page": "074",
        "box": [1360, 520, 2050, 1100],
        "file": "images/figures/ch03_q43_ans.png",
        "note": "Linux ip route / ip addr show with ①-⑤ annotations from answer page",
    },
    "3-44-ans": {
        "page": "075",
        "box": [560, 200, 1210, 1000],
        "file": "images/figures/ch03_q44_ans.png",
        "note": "Windows route print with ①-⑤ annotations from answer page",
    },
}

# Optional question-text / type / mappingLabels / choices fixes (applied by fill script)
QUESTION_FIXES = {
    2: {
        "question": "ルータを起動したとき、次のような出力が表示されました。この出力の説明として正しいのは次のどれですか。（3つ選択）",
        "imageNote": "--- System Configuration Dialog ---\nWould you like to enter the initial configuration dialog? [yes/no]:",
    },
    3: {
        "question": "IOSのモードに関する説明①～④に該当するプロンプトを選択してください。",
        "type": "mapping",
        "mappingLabels": [
            "IPアドレスを設定することができる",
            "ホスト名を設定することができる",
            "限られた一部の情報表示やpingを実行することができる",
            "すべての設定や状態を表示したり、設定情報の消去をしたり、デバッグ機能を有効にすることができる",
        ],
        "selectCount": 4,
    },
    14: {
        "question": "Catalyst 2960スイッチに対してIPアドレスを設定します。スイッチのどこにIPアドレスを設定しますか。",
    },
    15: {
        "question": "新規導入したCatalystスイッチに対して、ネットワーク管理者は異なるネットワークからTelnet接続する必要があります。スイッチに必要な設定は次のどれですか。（3つ選択）",
    },
    28: {
        "question": "ルータのFa0インターフェイスにIPアドレス192.168.1.62/27を割り当てるためのコマンドは次のどれですか。",
        "choices": {
            "A": "(config)#interface fastethernet 0\n(config-if)#ip address 192.168.1.62 255.255.255.240",
            "B": "(config)#interface fastethernet 0\n(config-if)#ip address 192.168.1.62 mask 255.255.255.240",
            "C": "(config)#interface fastethernet0\n(config-if)#address 192.168.1.62 255.255.255.224",
            "D": "(config)#interface fastethernet 0\n(config-if)#ip address 192.168.1.62/27",
            "E": "(config)#interface fastethernet0\n(config-if)#ip address 192.168.1.62 255.255.255.224",
        },
    },
    30: {
        "question": "シリアルインターフェイスの状態①～④それぞれに当てはまる説明をすべて選択してください。",
        "imageNote": "①up/up ②up/down ③administratively down/down ④down/down",
    },
    35: {
        "question": "Catalyst 2960スイッチ①とルータ②の特徴として正しいものを、それぞれ3つ選択してください。",
        "imageNote": "①スイッチ向けの特徴を3つ、②ルータ向けの特徴を3つ選択（合計6つ）",
    },
}
