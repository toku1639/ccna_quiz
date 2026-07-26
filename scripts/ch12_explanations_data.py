# -*- coding: utf-8 -*-
"""Chapter 12 explanation override bodies (without leading 正解: line) + question defs.

Book pages (scan files): questions 231–238, answers 239–254 (Q39 on 254L).
Printed pages approx. P472–P518. 39 questions. Chapter 13 title page starts 254R.
"""

CH12 = {
    "1": "DHCPを使用すると、TCP/IP通信に必要なIPアドレスなどの設定情報を自動的にクライアントに割り当てることができます。DHCPで割り当て可能な設定情報には、IPアドレス、サブネットマスク、リース（貸し出し）の有効期限、デフォルトゲートウェイのIPアドレス、ドメイン名、DNSサーバのIPアドレス、NTPサーバのIPアドレスなどがあります。\nDHCPサーバは、クライアントからアドレス割り当てやリース期限を更新する要求メッセージを受け取ると、事前に定義されたDHCPアドレスプール内のアドレス範囲からIPアドレスを割り当てます（A、B）。ネットワークパフォーマンスの監視はDHCPの用途ではありません（C）。また、IPアドレス設定を容易にしますがデバイス管理そのものではないためDは不正解です。",
    "2": "DHCPサーバとDHCPクライアントが同一サブネット上に接続されている場合、クライアントがサーバの設定情報を取得するときにやり取りされるメッセージは次の4つです。\n①DHCP DISCOVER（クライアント→ブロードキャスト）：使用可能なDHCPサーバを探す（C）\n②DHCP OFFER（サーバ）：DISCOVERに応答し、設定情報の候補を通知する（A）\n③DHCP REQUEST（クライアント→ブロードキャスト）：設定情報を正式に取得するために要求する（B）\n④DHCP ACK（サーバ）：設定情報をクライアントに提供する（D）\nしたがって①C、②A、③B、④Dです。DISCOVERとREQUESTはブロードキャストで送信されます。",
    "3": "ISPからダイナミックIPアドレスを取得する場合、インターネット接続用インターフェイスはDHCPクライアントとして動作するように設定します。Ciscoルータでは (config-if)#ip address dhcp を設定すると、そのインターフェイスがDHCPによってIPアドレスを取得できるようになります（A）。その他の選択肢は不正なコマンドです。",
    "4": "Cisco IOSはDHCPサーバとしての機能を備えており、ルータやCatalystスイッチをDHCPサーバとして動作させられます。設定の要点は次のとおりです。\n・(config)#ip dhcp pool <pool-name> でプール作成\n・(dhcp-config)#network でネットワーク指定\n・(dhcp-config)#default-router <ip-address> でデフォルトゲートウェイ指定\n・(config)#ip dhcp excluded-address で除外アドレス指定\nクライアントへ通知するデフォルトゲートウェイは、DHCPコンフィギュレーションモードの default-router で指定します（C）。その他は不正なコマンドです。",
    "5": "クライアントから送信されるDHCP DISCOVERはブロードキャストのため、ルータ（またはL3スイッチ）は既定では他サブネット上のDHCPサーバへ転送できません。ip helper-address はDHCPメッセージを指定したDHCPサーバへ中継するときに使い、クライアント側（ブロードキャストを受信する）インターフェイスに設定します（A）。この機能はDHCPリレーエージェントと呼ばれます。ヘルパーメッセージを送信するような機能はありません（D）。IP競合検出（B）やDNS設定（C）も本コマンドの説明ではありません。",
    "6": "NAT（Network Address Translation）はIPアドレスを相互に変換する技術で、プライベートアドレスとグローバルアドレスの相互変換に一般的に使われます。内部ホストにプライベートを割り当て、インターネットへ出る際に送信元をグローバルへ書き換え、応答では宛先を元のプライベートへ戻します。複数ユーザでグローバルアドレスを使い回せるためIPアドレスを節約できます（B）。また内部に割り当てたIPを外部から隠蔽でき、セキュリティ向上にも寄与します（E）。\n変換方式にはスタティックとダイナミックがあります（Cは「ダイナミックのみ」とする点で誤り）。ブロードキャストドメインの分割はルータ／L3スイッチの役割でNATの機能ではありません（D）。Aはグローバルとプライベートの変換方向が逆です。",
    "7": "NATは一般にプライベートをグローバルへ変換する技術です。ポート番号も同時に変換する拡張により、複数プライベートから1つのグローバルへ変換できIPv4枯渇対策になります。内部で使うIPを外部から隠蔽できるためセキュリティ保護にもつながります（B）。\n重複ネットワーク（同じプライベート空間を使う2社の合併など）では、NATを使うとホストIPを変更せずに相互通信できます（A）。\nルーティングの高速化（C）は利点ではありません。内部ローカルとプライベートの変換というDの表現も不適切です。内部と外部の中間にDMZを作り安全に接続するのはファイアウォールの仕組みで、NATとは関係ありません（E）。",
    "8": "IPv4のグローバルアドレス枯渇を軽減するために作成されたプライベートアドレス空間は、RFC1918で次のように予約されています（B）。\n・クラスA相当：10.0.0.0〜10.255.255.255\n・クラスB相当：172.16.0.0〜172.31.255.255\n・クラスC相当：192.168.0.0〜192.168.255.255\nRFC1878、RFC1774、RFC1930、RFC1035は本設問の正解ではありません。",
    "9": "シスコのNAT用語では、内部グローバルアドレスは外部ネットワーク上のホストから見た内部ホストのIPアドレスです（D）。通常はISPから割り当てられたグローバルアドレスです。\nAは外部グローバル、Bは内部ローカル、Cは外部ローカルの説明に相当します。",
    "10": "スタティックNATは、管理者があらかじめ手動でローカルとグローバルを1対1で対応付ける変換方式です。登録されたアドレスは常に同じアドレスに変換されます。変換規則が永続的にNATテーブルに登録されるため（A）、外部ネットワークから内部への接続開始が可能です（B）。WebやFTPサーバ公開などに使われます。\nアクセスリストで複数接続を構成する必要はなく（C）、inside／outsideのインターフェイス定義はスタティックNATでも必要です（Dは誤り）。",
    "11": "スタティックNATでは1対1の変換エントリが作成され、特定アドレスが指定アドレスへ常に変換されます。設定すると変換エントリが即座にNATテーブルへ登録され、内部・外部のどちらからでも接続を開始できます。\nWebサーバのプライベート10.1.1.1を常にグローバル2.2.2.2へ変換するには、ip nat inside source static 10.1.1.1 2.2.2.2（C）と、内部IFへ ip nat inside（B）、外部IFへ ip nat outside（A）が必要です。ローカル／グローバルを逆にしたGや不正コマンドは誤りです。",
    "12": "ダイナミックNATは、内部グローバルアドレスをあらかじめNATプールに登録し、通信開始時にプール内の未使用アドレスで内部ローカルを動的に変換する方式です（B）。プールに登録されたアドレス数が、同時にインターネットを利用できるユーザ数になります。NATは1対1変換のため、登録された内部グローバル数＝同時アクセス可能ユーザ数です。どのアドレスに変換されるかは事前確定でないため「多対多」ともいわれます。重複プライベート空間の相互接続などにも使われます。",
    "13": "内部ホスト数がグローバルアドレス数より多いと、一部ホストがインターネットへ出られない問題が起きます。NAPT（Network Address Port Translation）はNATの拡張で、1つのグローバルアドレスを複数ホストで共有します。IPにポート番号を対応付けた変換エントリをNATテーブルへ登録し、ポート変換で各ホストのエントリを識別します（A）。RFC2663ではNAPT、シスコではPAT（Port Address Translation）と呼ばれます。NAPTをシスコ独自でNATと同じとするB、ポート共有の主客を逆にしたC、MAC変換とするEなどは誤りです。",
    "14": "NAT設定に overload キーワードを付けるとPATが有効になり、1つの内部グローバルアドレスを複数の内部ローカルアドレスで共有できます（C）。ポート番号も変換することで同時アクセスが可能になります。帯域不足やプール枯渇、別プールへの振り分けを意味する選択肢ではありません。",
    "15": "show ip nat translations はNATテーブルを表示します。スタティックNATでは変換エントリが永続登録され、ダイナミックでは対象パケット受信時に動的追加されます。出力の1行が1エントリで、Inside local が内部ローカル、Inside global が内部グローバルです。例では内部ローカル192.168.79.129、内部グローバル198.18.167.110のため、ip nat inside source static 192.168.79.129 198.18.167.110（B）が正解です。Aはローカルとグローバルが逆です。",
    "16": "ダイナミックNATに必要な設定は次のとおりです。\n・ACLで変換対象の内部ローカルをpermit指定（C）\n・ip nat pool でプール作成（H）\n・ip nat inside source list <acl> pool <pool-name>（F）\n・各IFへ ip nat inside（I）／ip nat outside（E）\nAの overload 付きはPATになるため、ダイナミックNAT単体の正解セットからは外れます。その他は不正なコマンドです。",
    "17": "PATはトランスポート層のポート番号を識別子に使い、複数内部ホストが1つのグローバルIPでインターネットへ出られます。設定はアドレスプールを使う方法と、外部インターフェイスのIPを使う方法があります。本設問はSerial0の外部IFアドレスを使うPATです。\n必要なのは、permitのACL、ip nat inside source list 1 interface serial 0 overload、および inside／outside の設定です（E）。overload欠如（A）、denyのACL（B）、list欠落や inside 未設定（C、D）は要件を満たしません。",
    "18": "NAT設定に overload オプションを付けると、ポート番号を含めたアドレス変換（PAT／NAPT）が可能になります。ポートも変換することで、複数の内部ローカルアドレスを1つの内部グローバルアドレスへ対応付けできます（E）。static／list／pool／inside は本設問が求めるオプションではありません。overloadあり＝PAT、なし＝ダイナミックNATと覚えると整理しやすいです。",
    "19": "NATテーブルの Inside global 列には内部グローバルアドレスが表示され、これが変換後のアドレスです。したがって外部ネットワークへ送信するパケットの送信元IPは172.18.100.1です（A）。10.4.4.4／10.4.4.5は内部ローカル、172.18.110.1や165.18.115.1は宛先側のアドレスです。",
    "20": "NATテーブルの Inside global 列の内部グローバルが、外部へ出たあとのアドレスです。外部から内部への返信パケットでは、このアドレスが宛先になります。例では192.18.111.1です（A）。10.1.1.10／10.1.1.11は内部ローカル、200.18.110.1や211.10.200.1は外部側の送信元です。",
    "21": "show ip nat statistics はNATの統計情報を表示します（A）。アドレス変換の成功／失敗回数のほか、inside／outsideインターフェイス、NATプール、ダイナミックNATの設定情報なども確認できます。show ip nat translations は変換エントリ一覧用で、統計確認の本設問ではAが正解です。",
    "22": "WAN（Wide Area Network）は地理的に離れたLAN同士を相互接続する広域ネットワークです（B）。電気通信事業者（サービスプロバイダ／キャリア）が設置した機器や回線を利用して接続します（C）。企業はWANサービスに契約し、利用技術に応じてDSLモデムやケーブルモデムなど加入者側の専用通信機器が必要になります（A）。\n一般に通信速度はLANの方が高速です（D誤り）。LANは月額通信料が不要なのが一般的で、Eも誤りです。",
    "23": "WANで使われるデータリンク層カプセル化プロトコルには次があります。\n・HDLC（B）：同期シリアル回線上のカプセル化。ISO標準だがベンダ独自拡張あり\n・PPP（F）：同期／非同期のポイントツーポイント。RFC1661。認証・圧縮・マルチリンク等\n・フレームリレー（C）：X.25からエラー訂正／再送を除き高速化したプロトコル\n・ATM（G）：53バイトのセルで伝送し、音声・映像などリアルタイム向け\nPAP（A）はPPPの認証、ISDN（D）はデジタル通信網、T1（E）は専用回線、IPsec（H）はセキュリティ技術で、データリンク層カプセル化としては挙げません。",
    "24": "WANアクセスで使う基本デバイスの対応は次のとおりです。\n①通信回線とDTEを相互接続し信号同期や速度制御を行う回線終端装置……DCE（B）、モデム（C）、CSU/DSU（E）\n②データを送受信するユーザ側のデータ端末装置……DTE（A）、ルータ（F）\n③通信事業者と加入者宅を結ぶ通信回線……ローカルループ（D）\nCSU/DSUは現在一体型が多く、DCEに分類されます。ローカルループは分界点から事業者機器までの回線で、PSTN／ISDN以外ではアクセス回線とも呼びます。",
    "25": "シリアルのポイントツーポイントではデータリンク層にHDLCまたはPPPを使います。CiscoのHDLCは独自拡張のため、対向が非Ciscoルータの場合はPPPが必要です。カプセル化をPPPにするには (config-if)#encapsulation ppp を使います（C）。\nAはencapsulation pppが不足。encapsulation ietfは不正（B）。フレームリレーは本設問のポイントツーポイント用途ではなく、そのときCHAP認証も使えません（D）。",
    "26": "PPPの認証プロトコルはPAP（Password Authentication Protocol）（C）とCHAP（Challenge Handshake Authentication Protocol）（D）です。PAPはパスワードを平文で送るため盗聴時になりすましのリスクがあります。CHAPは認証情報のやり取りを暗号化するためPAPより安全で、現在は一般的です。\nSNMPは機器監視、SLIPはPPP以前の遠隔接続、RADIUSはユーザ認証用であり、PPP認証プロトコルではありません。",
    "27": "2台のルータ間でPPP CHAP相互認証を行うには、ホスト名設定、encapsulation ppp、ppp authentication chap、username（相手ホスト名と共通パスワード）が必要です。\n図の構成では、R1とR2がusernameで誤って自身のホスト名を指定しています（B）。usernameでは相手のホスト名を指定し、お互いに共通パスワードを設定します。Serial0/0のIPは同一サブネット192.168.25.32/30のホストとして正しく（Aは誤り指摘ではない）、双方でencapsulation pppが一致しているためカプセル化不一致でもありません（D）。",
    "28": "VPN（Virtual Private Network）はインターネットなど公衆網を介して離れた拠点を仮想的に接続する技術です。主な利点は次の3つです。\n・コスト削減（D）：専用線より安価なブロードバンドで拠点間を実現\n・セキュリティ（B）：高度な暗号化と認証でデータを保護\n・スケーラビリティ／拡張性（E）：公衆網経由のため大規模インフラ追加なしに拠点・ユーザを追加しやすい\n可用性（A）や冗長性（C）はVPN固有の利点としては挙げられません。",
    "29": "IPsec（IP security／Security Architecture for the Internet Protocol）はオープン規格のフレームワークで、インターネットを介したエンドツーエンド通信の安全性を保証します（E）。PPTPやL2TPはPPPフレームをIPでカプセル化するレイヤ2トンネリング、GREは任意パケットへGREヘッダを付けるトンネリング、PPPoEはイーサネット上でPPPを使う接続方式であり、本設問のオープンなセキュリティフレームワークとしてはIPsecが該当します。",
    "30": "インターネットVPNにはサイト間VPNとリモートアクセスVPNがあります。サイト間VPNは、インターネット経由で離れた拠点のVPNゲートウェイ（ルータ等）同士をIPsecでトンネル接続し（A）、拠点間を相互接続します（D）。ユーザPCへのVPN Clientインストールは不要です（Cはリモートアクセス側の説明）。ゲートウェイにはルータやファイアウォール、セキュリティアプライアンスも使え、ルータ不可とするEは誤りです。利用したいときだけ接続するBはリモートアクセスVPNの特徴です。",
    "31": "サイト間VPNでは暗号化や認証をVPNゲートウェイで行います。拠点から送られたデータはゲートウェイで暗号化されてインターネットへ転送され、対向拠点のゲートウェイで復号されます。ユーザデータ保護に使うのはIPsecです（D）。\nMD5は整合性用ハッシュ、802.1Xはクライアント認証、PPPoEはISP接続、PKIは証明書基盤であり、本設問のサイト間VPNデータ保護プロトコルとしてはIPsecが正解です。",
    "32": "DMVPN（Dynamic Multipoint VPN）は複数拠点を効率的にIPsec VPN接続するシスコ独自ソリューションで、マルチベンダでは使えません（B）。トポロジはハブ＆スポークにする必要があります（E）。フルメッシュとするAは誤りです。ハブルータ負荷を抑えフルメッシュに近い性能を得られますが、スポークルータ負荷軽減とするCは設問の正解組み合わせには含めません。\nNHRP（Next Hop Resolution Protocol）でトンネルの宛先アドレスを解決します。GREが宛先を解決するDや、NHRPが送信元を解決するFは誤りです。tunnel mode gre multipoint でマルチポイントGRE（mGRE）にする必要があります（G）。",
    "33": "MPLS（Multiprotocol Label Switching）はIPパケットにラベル（固定長識別子）を付け、ラベルを参照して高速転送するために開発された技術です（A）。主にIP-VPNサービスで利用されます（C）。MPLS VPNはMPLS技術でIP-VPNを実現するWANサービスです。\n用語は CE（顧客側）、PE（顧客にMPLSバックボーン接続を提供）、P（ラベルのみで転送するコア）です。顧客接続を提供するのはPEでありCEとするDは誤り。MPLSタグで識別・レイヤ2フレームをMPLSヘッダでカプセル化というB・Eの表現も本設問の正解ではありません。",
    "34": "IPsecはIPパケットの保護や認証を行うネットワーク層のセキュリティ技術です（C）。IPパケットを暗号化して送受信し、TCP／UDPなど上位を使うアプリケーションはIPsecの存在を意識する必要がありません。トランスポート／セッション／データリンク／アプリケーション層ではありません。",
    "35": "IPsecは次のセキュリティ機能を提供します。\n・リプレイ攻撃防止（A）……複製パケットの大量送信などから受信側を防御\n・データ機密性（B）……暗号化で盗聴から守る\n・データ整合性（C）……改ざんされていないことを保証\n・送信元認証（E）……信頼できる正規ユーザからのデータであることを保証\n認証局によるデジタル証明書発行（D）はIPsec自体の機能ではありません。ポートセキュリティ（F）はL2スイッチのMACベース機能です。",
    "36": "GRE（Generic Routing Encapsulation）はシスコが開発したトンネルプロトコルです（F）。暗号化機能は持たないため（A）、機密性が必要な場合はGRE over IPsecを使います（B）。IPsecは主にユニキャスト向けで、OSPF／RIPなどのマルチキャスト／ブロードキャストをそのまま運びにくい一方、GREでカプセル化すればトンネル上でルーティングプロトコルを使えます（E）。\n設定にループバックが必須とするDは誤りです（実装はトンネルインターフェイス）。「インターネット経由でIPパケットを転送するプロトコル」とするCは、多様なプロトコルをIPトンネルへ載せるGREの説明として本設問の正解セットには含まれません。",
    "37": "GREトンネルは、トンネルインターフェイスを使って2つのVPNゲートウェイ（ルータ）間に仮想のポイントツーポイント接続を構成します（A）。SVI、ループバック、ポイントツーポイントサブインターフェイス、GREインターフェイスという名称の必須IFではありません。",
    "38": "GREトンネルの設定手順は次のとおりです。\n①トンネルインターフェイスの作成\n②トンネルIFへのIPアドレス設定\n③GREの送信元／宛先IPの指定\n④トンネルモード設定（デフォルトがGREのため省略可）\ntunnel source／destination で指定するアドレスは転送用（外側）IPヘッダに使われ、トンネルIF自身のIPとは別です。RT2では source 2.2.2.2、destination 1.1.1.1 とするEが正解です。トンネルIFアドレスをsourceにしたり、source／destinationを取り違えたり、multipointや不正な組み合わせは要件に合いません。",
    "39": "GREトンネルIFが up/down になる主な理由は次のとおりです。\n・tunnel source で指定したインターフェイスがダウンしている、またはIP未設定（B）\n・tunnel destination へのルートがルーティングテーブルにない（F）\n・宛先へのルートがトンネル自身経由（再帰ルーティング）でフラップする（E）\n・source／destination未設定や誤設定などのコンフィグエラー\nトンネルIF自身のIPが間違っていてもIF状態は up/up になり得ます（Dは本設問の理由に含めない）。ISPによるブロック（A）やACLによる遮断（C）では、宛先へ到達可能ならIFは up/up のまま通信だけ失敗します。",
}

QUESTIONS = [
    {
        "id": 1,
        "question": "DHCPによって実現できるのは次のどれですか。（2つ選択）",
        "choices": {
            "A": "DHCPサーバからホストへIPアドレスを割り当てる",
            "B": "プールからIPアドレスの割り当てと更新を行う",
            "C": "DHCPサーバを使用してネットワークのパフォーマンスを監視する",
            "D": "レイヤ3デバイスの管理を容易にする",
        },
        "answer": ["A", "B"],
        "selectCount": 2,
    },
    {
        "id": 2,
        "question": "図を参照し、①～④に該当するDHCPメッセージを選択してください。",
        "choices": {
            "A": "DHCP OFFER",
            "B": "DHCP REQUEST",
            "C": "DHCP DISCOVER",
            "D": "DHCP ACK",
        },
        "answer": ["C", "A", "B", "D"],
        "selectCount": 4,
        "type": "mapping",
        "mappingLabels": ["①", "②", "③", "④"],
    },
    {
        "id": 3,
        "question": (
            "Ciscoルータのインターネット接続用インターフェイスに対して、"
            "IPアドレスをDHCPによって動的に割り当てるためのコマンドは次のどれですか。"
        ),
        "choices": {
            "A": "(config-if)#ip address dhcp",
            "B": "(config-if)#ip dhcp address",
            "C": "(config-if)#ip address dynamic",
            "D": "(config-if)#ip dhcp address enable",
            "E": "(config-if)#ip dhcp",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 4,
        "question": (
            "CiscoルータにDHCPサーバの設定をする際、ルータをデフォルトゲートウェイとして指定し、"
            "DHCPクライアントにアドバタイズするためのコマンドは次のどれですか。"
        ),
        "choices": {
            "A": "(config-if)#default-gateway <ip-address>",
            "B": "(config)#default-router <ip-address>",
            "C": "(dhcp-config)#default-router <ip-address>",
            "D": "(config-dhcp)#default-gateway <ip-address>",
            "E": "(config)#ip default-gateway <ip-address>",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 5,
        "question": "ip helper-addressコマンドの説明として正しいものは次のどれですか。",
        "choices": {
            "A": "DHCPメッセージをDHCPサーバへ中継する",
            "B": "IPアドレスの競合を検出する",
            "C": "名前解決を行うためのDNSサーバを設定する",
            "D": "DHCPサーバが検出できないとき、指定したアドレスへヘルパーメッセージを送信する",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 6,
        "question": "NATの説明として正しいものを選択してください。（2つ選択）",
        "choices": {
            "A": "内部ユーザがインターネットにアクセスするために複数のグローバルアドレスを1つのプライベートアドレスに変換する",
            "B": "IPアドレスを節約することができる",
            "C": "IPアドレスの変換方法はダイナミックNATと呼ばれる方法のみである",
            "D": "ブロードキャストドメインを分割することができる",
            "E": "内部ネットワークのIPアドレスを隠蔽することができる",
        },
        "answer": ["B", "E"],
        "selectCount": 2,
    },
    {
        "id": 7,
        "question": "NATを使用する利点として正しいものを選択してください。（2つ選択）",
        "choices": {
            "A": "重複ネットワークにおいて、外部アクセスを必要とするすべてのホストのIPアドレスを設定し直す必要がない",
            "B": "プライベートネットワークのアドレスをアドバタイズしないため、ネットワークのセキュリティを保護する",
            "C": "パケットを変更する必要がないため、ルーティングプロセスを高速に処理できる",
            "D": "内部ローカルアドレスとプライベートアドレスを変換することができる",
            "E": "内部ネットワークと外部ネットワークを分けることで企業ネットワークを安全にインターネットに接続することができる",
        },
        "answer": ["A", "B"],
        "selectCount": 2,
    },
    {
        "id": 8,
        "question": "IPv4アドレスの枯渇問題を軽減するために作成されたRFCは次のどれですか。",
        "choices": {
            "A": "RFC1878",
            "B": "RFC1918",
            "C": "RFC1774",
            "D": "RFC1930",
            "E": "RFC1035",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 9,
        "question": "内部グローバルアドレスの説明として正しいものは次のどれですか。",
        "choices": {
            "A": "外部ネットワーク上のホストに割り当てられているIPアドレス",
            "B": "内部ネットワーク上のホストのローカルIPアドレス",
            "C": "内部ネットワーク上のホストから見た、外部のIPアドレス",
            "D": "外部ネットワーク上のホストから見た、内部のIPアドレス",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 10,
        "question": "スタティックNATの説明として正しいものを選択してください。（2つ選択）",
        "choices": {
            "A": "変換エントリは常にNATテーブルに存在している",
            "B": "外部ネットワークから接続を開始することを可能にする",
            "C": "外部ネットワークから2つ以上の接続を開始するために、アクセスリストを使用して構成することができる",
            "D": "アドレスを静的に定義しているため、インターフェイスにinsideとoutsideの設定を必要としない",
        },
        "answer": ["A", "B"],
        "selectCount": 2,
    },
    {
        "id": 11,
        "question": (
            "Webサーバ（内部10.1.1.1、外部2.2.2.2）を公開するために必要な設定は次のどれですか。"
            "（3つ選択）"
        ),
        "choices": {
            "A": "(config-if)#ip nat outside",
            "B": "(config-if)#ip nat inside",
            "C": "(config)#ip nat inside source static 10.1.1.1 2.2.2.2",
            "D": "(config)#ip nat outside static 10.1.1.1 2.2.2.2",
            "E": "(config-if)#ip nat static 10.1.1.1 2.2.2.2",
            "F": "(config-if)#ip nat translation",
            "G": "(config)#ip nat inside source static 2.2.2.2 10.1.1.1",
            "H": "(config)#ip routing",
        },
        "answer": ["A", "B", "C"],
        "selectCount": 3,
    },
    {
        "id": 12,
        "question": (
            "プロバイダから割り当てられたアドレス範囲をアドレスプールに登録し、"
            "未使用アドレスで変換する方式は次のどれですか。"
        ),
        "choices": {
            "A": "スタティックNAT",
            "B": "ダイナミックNAT",
            "C": "オーバーローディング",
            "D": "NATプール",
            "E": "ステートフルNAT",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 13,
        "question": "NATとNAPTの違いについての説明として正しいものを選択してください。",
        "choices": {
            "A": "NATは1ホストに1グローバルアドレスが必要だが、NAPTは複数ホストが1グローバルアドレスで同時アクセスできる",
            "B": "NAPTはシスコ独自の呼び方であり、NATと同じ技術である",
            "C": "NATはポート番号で複数ホストが1アドレスを共有可能だがNAPTにはその機能がない",
            "D": "NATはIPアドレス変換、NAPTは複数ルーテッドプロトコルをサポート",
            "E": "NAPTはMACアドレスで複数ホストが1アドレスを共有可能だがNATにはその機能がない",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 14,
        "question": "NATの設定において、overloadキーワードは何を意味しますか。",
        "choices": {
            "A": "帯域幅不足時、一部のホストはアドレス変換が停止されアクセスできない",
            "B": "NATプールのIPアドレスがすべて使用されている",
            "C": "複数の内部ホストが外部ネットワークのリソースにアクセスするために、同じIPアドレスを使用する",
            "D": "利用可能なIPアドレスの数を超えた場合、超過トラフィックはほかのアドレスプールを使用する",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 15,
        "question": "次の出力を参照し、スタティックNATを定義したときのコマンドを選択してください。",
        "choices": {
            "A": "(config)#ip nat inside source static 198.18.167.110 192.168.79.129",
            "B": "(config)#ip nat inside source static 192.168.79.129 198.18.167.110",
            "C": "(config)#ip nat source static 198.18.167.110 192.168.79.129",
            "D": "(config)#ip nat source static 192.168.79.129 198.18.167.110",
            "E": "(config)#ip nat static inside 198.18.167.110 192.168.79.129",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 16,
        "question": "ダイナミックNATを設定するために必要なコマンドは次のどれですか。（5つ選択）",
        "choices": {
            "A": "ip nat inside source list <acl> pool <pool-name> overload",
            "B": "ip nat routing",
            "C": "access-list <acl> permit <source>",
            "D": "ip nat translations",
            "E": "ip nat outside",
            "F": "ip nat inside source list <acl> pool <pool-name>",
            "G": "ip nat inside source dynamic <start-ip> <end-ip>",
            "H": "ip nat pool <pool-name> <start-ip> <end-ip> netmask <mask>",
            "I": "ip nat inside",
        },
        "answer": ["C", "E", "F", "H", "I"],
        "selectCount": 5,
    },
    {
        "id": 17,
        "question": (
            "172.16.2.0/24上のすべてのホストが、ルータのSerial0インターフェイスのIPアドレスを使用して"
            "同時にインターネットへアクセスできるようにする設定は次のどれですか。"
        ),
        "choices": {
            "A": (
                "(config)#access-list 1 permit 172.16.2.0 0.0.0.255\n"
                "(config)#ip nat inside source list 1 interface serial 0\n"
                "(config-if)#ip nat inside\n"
                "(config-if)#ip nat outside"
            ),
            "B": (
                "(config)#access-list 1 deny 172.16.2.0 0.0.0.255\n"
                "(config)#ip nat inside source list 1 interface serial 0 overload"
            ),
            "C": (
                "(config)#access-list 1 permit 172.16.2.0 0.0.0.255\n"
                "(config)#ip nat inside source list 1 interface serial 0 overload\n"
                "(config-if)#ip nat inside\n"
                "(config-if)#ip nat outside"
            ),
            "D": (
                "(config)#access-list 1 permit 172.16.2.0 0.0.0.255\n"
                "(config)#ip nat inside source list 1 interface serial 0 overload\n"
                "(config-if)#ip nat outside"
            ),
            "E": (
                "(config)#access-list 1 permit 172.16.2.0 0.0.0.255\n"
                "(config)#ip nat inside source list 1 interface serial 0 overload\n"
                "(config-if)#ip nat inside\n"
                "(config-if)#ip nat outside"
            ),
        },
        "answer": ["E"],
        "selectCount": 1,
    },
    {
        "id": 18,
        "question": (
            "複数の内部ローカルアドレスを、外部ネットワークに接続するインターフェイスの"
            "1つのアドレスに対応させるには、NATの設定にどのオプションを追加しますか。"
        ),
        "choices": {
            "A": "static",
            "B": "list",
            "C": "pool",
            "D": "inside",
            "E": "overload",
        },
        "answer": ["E"],
        "selectCount": 1,
    },
    {
        "id": 19,
        "question": (
            "PAT設定後のNATテーブル出力を参照し、外部ネットワークへ送信するパケットの"
            "送信元IPアドレスを選択してください。"
        ),
        "choices": {
            "A": "172.18.100.1",
            "B": "10.4.4.4",
            "C": "10.4.4.5",
            "D": "172.18.110.1",
            "E": "165.18.115.1",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 20,
        "question": (
            "PAT設定後のNATテーブル出力を参照し、外部から内部宛パケットの宛先IPアドレスを"
            "選択してください。"
        ),
        "choices": {
            "A": "192.18.111.1",
            "B": "10.1.1.10",
            "C": "10.1.1.11",
            "D": "200.18.110.1",
            "E": "211.10.200.1",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 21,
        "question": "アドレス変換の統計情報を確認することができるコマンドは次のどれですか。",
        "choices": {
            "A": "show ip nat statistics",
            "B": "show ip nat translations",
            "C": "show nat traffic",
            "D": "show nat status",
            "E": "show ip nat total translations",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 22,
        "question": "WANの特徴として正しいものを選択してください。（3つ選択）",
        "choices": {
            "A": "WANサービスを受けるために専用の通信機器が必要である",
            "B": "地理的に離れた拠点のLANを相互接続するネットワークである",
            "C": "WANサービスを受けるために通信事業者のサービスを利用する必要がある",
            "D": "一般的にLANよりも通信速度が高速である",
            "E": "LANと同様に月額の費用負担が必要である",
        },
        "answer": ["A", "B", "C"],
        "selectCount": 3,
    },
    {
        "id": 23,
        "question": "WANで使用されるデータリンク層カプセル化プロトコルは次のどれですか。（4つ選択）",
        "choices": {
            "A": "PAP",
            "B": "HDLC",
            "C": "フレームリレー",
            "D": "ISDN",
            "E": "T1",
            "F": "PPP",
            "G": "ATM",
            "H": "IPsec",
        },
        "answer": ["B", "C", "F", "G"],
        "selectCount": 4,
    },
    {
        "id": 24,
        "question": (
            "WANで使用されるデバイスの説明①～③に当てはまるものをすべて選択してください。\n"
            "①通信回線とDTEを相互接続し、信号の同期や通信速度の制御などを行う回線終端装置\n"
            "②データを送受信するユーザ側のデータ端末装置\n"
            "③通信事業者と加入者宅を結ぶ通信回線"
        ),
        "choices": {
            "A": "DTE",
            "B": "DCE",
            "C": "モデム",
            "D": "ローカルループ",
            "E": "CSU/DSU",
            "F": "ルータ",
        },
        "answer": ["B", "C", "E", "A", "F", "D"],
        "selectCount": 6,
        "type": "ordered",
        "mappingLabels": ["①", "①", "①", "②", "②", "③"],
    },
    {
        "id": 25,
        "question": (
            "本社ネットワークの管理者は、離れた拠点と通信を行うためにポイントツーポイントの"
            "シリアルリンクを設定する必要があります。リモートルータにはシスコ製ではないルータを"
            "使用しています。本社ルータのシリアルインターフェイスの設定として正しいものを"
            "選択してください。"
        ),
        "choices": {
            "A": (
                "(config)#interface serial 0/0\n"
                "(config-if)#ip address 172.16.1.1 255.255.255.252\n"
                "(config-if)#no shutdown"
            ),
            "B": (
                "(config)#interface serial 0/0\n"
                "(config-if)#ip address 172.16.1.1 255.255.255.252\n"
                "(config-if)#encapsulation ietf\n"
                "(config-if)#no shutdown"
            ),
            "C": (
                "(config)#interface serial 0/0\n"
                "(config-if)#ip address 172.16.1.1 255.255.255.252\n"
                "(config-if)#encapsulation ppp\n"
                "(config-if)#no shutdown"
            ),
            "D": (
                "(config)#interface serial 0/0\n"
                "(config-if)#ip address 172.16.1.1 255.255.255.252\n"
                "(config-if)#encapsulation frame-relay\n"
                "(config-if)#authentication chap\n"
                "(config-if)#no shutdown"
            ),
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 26,
        "question": "PPPの認証プロトコルは次のどれですか。（2つ選択）",
        "choices": {
            "A": "SNMP",
            "B": "SLIP",
            "C": "PAP",
            "D": "CHAP",
            "E": "RADIUS",
        },
        "answer": ["C", "D"],
        "selectCount": 2,
    },
    {
        "id": 27,
        "question": "図のようなネットワークでR1とR2間の通信ができません。出力を参照し、誤りを指摘してください。",
        "choices": {
            "A": "IPアドレスの設定に問題がある",
            "B": "usernameコマンドの名前が誤りである",
            "C": "usernameコマンドのパスワードが同じになっている",
            "D": "カプセル化タイプの不一致",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 28,
        "question": "VPNの利点は次のどれですか。（3つ選択）",
        "choices": {
            "A": "可用性",
            "B": "セキュリティ",
            "C": "冗長性",
            "D": "コスト",
            "E": "スケーラビリティ",
        },
        "answer": ["B", "D", "E"],
        "selectCount": 3,
    },
    {
        "id": 29,
        "question": (
            "エンドツーエンドで安全な通信を提供するためにVPNで一般的に使用される"
            "オープン規格のフレームワークは次のどれですか。"
        ),
        "choices": {
            "A": "PPTP",
            "B": "GRE",
            "C": "L2TP",
            "D": "PPPoE",
            "E": "IPsec",
        },
        "answer": ["E"],
        "selectCount": 1,
    },
    {
        "id": 30,
        "question": "サイト間VPNの説明として正しいものは次のどれですか。（2つ選択）",
        "choices": {
            "A": "組織が設置したVPNゲートウェイ間をIPsecでトンネル接続する",
            "B": "利用者が利用したいときにだけ組織のネットワークと接続することができる",
            "C": "一般的にクライアントPCにはVPN Clientソフトウェアをインストールする",
            "D": "インターネットVPNを使用して離れた拠点間を相互接続する",
            "E": "サイト間VPNを構成するにはセキュリティアプライアンスが必要であり、ルータをVPNゲートウェイとして使用することはできない",
        },
        "answer": ["A", "D"],
        "selectCount": 2,
    },
    {
        "id": 31,
        "question": "サイト間VPNで安全にユーザデータを転送するために使われるプロトコルは次のどれですか。",
        "choices": {
            "A": "MD5",
            "B": "802.1X",
            "C": "PPPoE",
            "D": "IPsec",
            "E": "PKI",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 32,
        "question": "DMVPNの説明として正しいものはどれですか。（3つ選択）",
        "choices": {
            "A": "トポロジのタイプはフルメッシュである",
            "B": "シスコ独自のソリューションであり、マルチベンダで使用できない",
            "C": "スポークルータの負荷を軽減することができる",
            "D": "GREによってトンネルの宛先アドレスを解決する",
            "E": "トポロジのタイプはハブ＆スポークである",
            "F": "NHRPによってトンネルの送信元アドレスを解決する",
            "G": "トンネルモードをmGREに設定する必要がある",
        },
        "answer": ["B", "E", "G"],
        "selectCount": 3,
    },
    {
        "id": 33,
        "question": "MPLSについて説明が正しいものは次のどれですか。（2つ選択）",
        "choices": {
            "A": "IPパケットの高速転送を目的に開発された",
            "B": "MPLSタグを付加することでIPパケットを識別する",
            "C": "MPLSはIP-VPNで利用される",
            "D": "顧客にMPLSバックボーンへの接続を提供するルータをCEルータという",
            "E": "レイヤ2フレームをMPLSヘッダでカプセル化して高速転送を行う",
        },
        "answer": ["A", "C"],
        "selectCount": 2,
    },
    {
        "id": 34,
        "question": "IPsecが動作するOSI参照モデルのレイヤは次のどれですか。",
        "choices": {
            "A": "トランスポート層",
            "B": "セッション層",
            "C": "ネットワーク層",
            "D": "データリンク層",
            "E": "アプリケーション層",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 35,
        "question": "IPsecで提供されるセキュリティ機能を選択してください。（4つ選択）",
        "choices": {
            "A": "リプレイ攻撃防止",
            "B": "データ機密性",
            "C": "データ整合性",
            "D": "デジタル証明書の発行",
            "E": "送信元認証",
            "F": "ポートセキュリティ",
        },
        "answer": ["A", "B", "C", "E"],
        "selectCount": 4,
    },
    {
        "id": 36,
        "question": "GREの説明として正しいものを選択してください。（4つ選択）",
        "choices": {
            "A": "GREには暗号化機能がない",
            "B": "データの機密性が必要な場合はGRE over IPsecを使用する",
            "C": "GREはインターネットを経由してIPパケットを転送するためのプロトコルである",
            "D": "GREの設定には、仮想インターフェイスであるループバックインターフェイスが必要である",
            "E": "GREによってトンネル上でのルーティングプロトコルの使用が可能になる",
            "F": "シスコが開発したプロトコルである",
        },
        "answer": ["A", "B", "E", "F"],
        "selectCount": 4,
    },
    {
        "id": 37,
        "question": (
            "2拠点のVPNゲートウェイ間にGREトンネルを設定する際、"
            "GREトンネルの設定で必要なインターフェイスは次のどれですか。"
        ),
        "choices": {
            "A": "トンネルインターフェイス",
            "B": "SVIインターフェイス",
            "C": "ループバックインターフェイス",
            "D": "ポイントツーポイントサブインターフェイス",
            "E": "GREインターフェイス",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 38,
        "question": (
            "図のネットワークでGREトンネルを構成します。RT2のトンネルインターフェイスの設定として"
            "正しいものを選択してください。"
        ),
        "choices": {
            "A": (
                "(config)#interface tunnel 0\n"
                "(config-if)#ip address 172.16.0.2 255.255.255.0\n"
                "(config-if)#tunnel source 172.16.0.2\n"
                "(config-if)#tunnel destination 172.16.0.1\n"
                "(config-if)#tunnel mode gre"
            ),
            "B": (
                "(config)#interface tunnel 0\n"
                "(config-if)#ip address 172.16.0.2 255.255.255.0\n"
                "(config-if)#tunnel source 1.1.1.1\n"
                "(config-if)#tunnel destination 2.2.2.2"
            ),
            "C": (
                "(config)#interface tunnel 0\n"
                "(config-if)#ip address 172.16.0.2 255.255.255.0\n"
                "(config-if)#tunnel source 2.2.2.2\n"
                "(config-if)#tunnel destination 1.1.1.1\n"
                "(config-if)#tunnel mode gre multipoint"
            ),
            "D": (
                "(config)#interface tunnel 0\n"
                "(config-if)#ip address 172.16.0.2 255.255.255.0\n"
                "(config-if)#tunnel source Fa0/1\n"
                "(config-if)#tunnel destination 172.16.0.1\n"
                "(config-if)#tunnel mode gre ip"
            ),
            "E": (
                "(config)#interface tunnel 0\n"
                "(config-if)#ip address 172.16.0.2 255.255.255.0\n"
                "(config-if)#tunnel source 2.2.2.2\n"
                "(config-if)#tunnel destination 1.1.1.1"
            ),
        },
        "answer": ["E"],
        "selectCount": 1,
    },
    {
        "id": 39,
        "question": (
            "GREトンネルインターフェイスの状態がup/downとなる理由として考えられるのは"
            "次のどれですか。（3つ選択）"
        ),
        "choices": {
            "A": "ISPがブロックしている",
            "B": "トンネルインターフェイスで指定したインターフェイスがダウンしている",
            "C": "ACLによって出力トラフィックをブロックしている",
            "D": "トンネルインターフェイスのIPアドレスが間違っている",
            "E": "トンネルの宛先IPアドレスへのルートがトンネルを経由している",
            "F": "トンネルの宛先IPアドレスへのルートがルーティングテーブルに存在しない",
        },
        "answer": ["B", "E", "F"],
        "selectCount": 3,
    },
]

QUESTION_IMAGE_IDS = [2, 15, 19, 20, 27, 38]
ANS_IMAGE_IDS = [2, 11, 15, 19, 20, 38]

# Absolute coords on full 2532x1170 spreads
QUESTION_CROPS = {
    "12-2": {
        "page": "231",
        "box": [525, 345, 1170, 615],
        "file": "images/figures/ch12_q02.png",
        "note": "DHCP client/server blank message exchange ①-④",
        "source": "book_images/231.png",
    },
    "12-15": {
        "page": "233",
        "box": [1365, 120, 1980, 235],
        "file": "images/figures/ch12_q15.png",
        "note": "show ip nat translations static entry (question CLI)",
        "source": "book_images/233.png",
    },
    "12-19": {
        "page": "234",
        "box": [1340, 410, 1980, 525],
        "file": "images/figures/ch12_q19.png",
        "note": "show ip nat translations after PAT (172.18.100.1)",
        "source": "book_images/234.png",
    },
    "12-20": {
        "page": "234",
        "box": [1340, 780, 1980, 905],
        "file": "images/figures/ch12_q20.png",
        "note": "show ip nat translations after PAT (192.18.111.1)",
        "source": "book_images/234.png",
    },
    "12-27": {
        "page": "236",
        "box": [560, 300, 1185, 565],
        "file": "images/figures/ch12_q27.png",
        "note": "R1-R2 PPP topology + both running configs",
        "source": "book_images/236.png",
    },
    "12-38": {
        "page": "238",
        "box": [635, 185, 1195, 400],
        "file": "images/figures/ch12_q38.png",
        "note": "GRE tunnel topology RT1/RT2 + OSPF config",
        "source": "book_images/238.png",
    },
}

ANS_CROPS = {
    "12-2-ans": {
        "page": "239",
        "box": [1345, 190, 1990, 895],
        "file": "images/figures/ch12_q02_ans.png",
        "note": "DHCP message table + 【DHCPの動作】 sequence diagram",
        "source": "book_images/239.png",
    },
    "12-11-ans": {
        "page": "243",
        "box": [1345, 280, 1990, 715],
        "file": "images/figures/ch12_q11_ans.png",
        "note": "Static NAT diagram + NAT table + CLI (A/B/C)",
        "source": "book_images/243.png",
    },
    "12-15-ans": {
        "page": "244",
        "box": [1350, 230, 1975, 370],
        "file": "images/figures/ch12_q15_ans.png",
        "note": "annotated show ip nat translations (内部グローバル/内部ローカル)",
        "source": "book_images/244.png",
    },
    "12-19-ans": {
        "page": "246",
        "box": [450, 240, 1185, 785],
        "file": "images/figures/ch12_q19_ans.png",
        "note": "【PAT変換後の送信元IPアドレス】 NAT flow diagram",
        "source": "book_images/246.png",
    },
    "12-20-ans": {
        "page": "246",
        "box": [1395, 245, 1985, 805],
        "file": "images/figures/ch12_q20_ans.png",
        "note": "【PAT変換後の宛先IPアドレス】 NAT flow diagram",
        "source": "book_images/246.png",
    },
    "12-38-ans": {
        "page": "253",
        "box": [440, 55, 1180, 335],
        "file": "images/figures/ch12_q38_ans.png",
        "note": "【GREトンネルの概要】 encapsulation diagram",
        "source": "book_images/253.png",
    },
}
