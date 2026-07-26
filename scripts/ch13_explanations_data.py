# -*- coding: utf-8 -*-
"""Chapter 13 explanation override bodies (without leading 正解: line) + question defs.

Book pages (scan files): questions 255–258L, answers 258R–270.
Printed pages approx. P520–P550. 25 questions. Ch12 Q39 ends 254L; Ch13 title 254R.
"""

CH13 = {
    "1": "無線LAN（Wireless LAN／WLAN）は、伝送媒体に電波を使用する通信方式です（A）。ケーブルが不要なため設置は有線LANより手軽です。基本構成は無線LANアクセスポイント（AP）と無線LANクライアントです。\n有線LANはUTP／STPに電気信号、光ファイバに光信号を流して通信します（B、C、D）。同軸ケーブルは初期イーサネットで使われていました（E）。無線LANは空中に電波を出すため傍受リスクがあり、サイトサーベイなど設計・調査も重要です。",
    "2": "異なるベンダの無線LAN機器が相互通信できるよう、無線LANでは標準規格IEEE 802.11シリーズが定められています（B）。802.11はOSIの物理層とデータリンク層の動作を規定し、周波数帯域・セキュリティ・最大通信速度などを規格ごとに定めます。\n主な規格例は802.11a（5GHz／54Mbps）、802.11b（2.4GHz／11Mbps）、802.11g（2.4GHz／54Mbps）、802.11n（2.4／5GHz／最大600Mbps）、802.11ac（5GHz／最大約6.9Gbps）、802.11ax（2.4／5GHz／最大約9.6Gbps）などです。\nIEEE 802.3はイーサネット（A）、IEEE 802.1はLANセキュリティ関連（C）、802.1Xはホスト認証（D）、802.3adはリンクアグリゲーション（E）です。",
    "3": "無線LANの通信方式には次の2種類があります。アドホックモードはクライアント同士が直接通信する方式です（A）。インフラストラクチャモードはAPを設置し、AP経由でクライアントを接続する方式です（D）。企業では一般的にインフラストラクチャを使います。リング／バス／ハブアンドスポークは本設問の無線LAN方式名ではありません。",
    "4": "無線LANの特徴として次が挙げられます。クライアントは同時に複数APへ接続できません（A誤り）。無線LANは送受信に同じ周波数を使うため半二重通信であり、全二重と半二重の両方をサポートするわけではありません（B誤り）。APはビーコンを定期送信します（C）。ビーコンにはSSIDや使用周波数（チャネル）などが含まれます。電波は傍受されやすいため、有線よりセキュリティ配慮が必要です（D誤り）。",
    "5": "IEEE 802.11フレームは大別して次の3種類です。管理（management）フレームはクライアント管理用で、ビーコン、アソシエーション要求、アソシエーション応答などが含まれます（A）。制御（control）フレームは送受信制御用でACKなどです（B）。データ（data）フレームはユーザデータを格納します（C）。アクション／アクティブというフレームタイプはありません（D、E）。",
    "6": "無線LANでは電波の衝突を避けるため、媒体アクセス制御にCSMA/CA（Carrier Sense Multiple Access with Collision Avoidance）を使います（B）。送信前にキャリアセンスし、空いていればランダム待機後に送信し、APからのACKで到達を確認します。衝突を検出できないため待機で回避します。\nCSMA/CDは初期イーサネット向け（A）。FlexConnectはAPの動作モード（C）、Mobility Expressはシスコの展開方式（D）、CAPWAPはWLCとAP間プロトコル（E）です。",
    "7": "1台のAPとその接続クライアントで構成されるのがBSS（Basic Service Set）です（A）。AP識別子はBSSID（通常APのMAC）です（B）。SSIDは無線ネットワーク識別文字列です（C）。複数APを置き複数BSSで構成した広域ネットワークがESS（Extended Service Set）です（D）。ESS内のAPに共通文字列ESSIDを割り当てることもできます（E）。3台のAPと複数クライアントの構成はESSと呼ばれます。",
    "8": "WPA2はWPAを強化したセキュリティ規格で、IEEE 802.11iに準じた内容です。認証モードはWPAと同様にパーソナルとエンタープライズを指定できるためAとBが正解です。\nエンタープライズはIEEE 802.1X／RADIUSによる一元認証、パーソナルはパスフレーズからPSKを作る方式です。暗号化はRC4／TKIPより強固なAES（CCMP）を使います。リレーション／Web／コーポレイトはWPA2の標準モード名ではありません。",
    "9": "暗号化アルゴリズムのうち強度が一番高いのはAESです（C）。AESは現時点で第三者による解読は不可能とされます。TKIPはWPAの暗号化方式（A）、RC4はWPAで使われAESより弱いアルゴリズム（B）、WEPはWPA以前の方式で脆弱性が指摘されています（D）。",
    "10": "WPA2-PSKは小規模向けの認証方式で、APとクライアントに共通パスフレーズを設定しPSKと暗号化キーを生成します。採用アルゴリズムはAESで、キー長は128／192／256ビットをサポートし、ビット数が大きいほど強度が高まります。したがって最も強度が高いのはAES-256です（B）。",
    "11": "IEEE 802.1X認証のコンポーネントは次のとおりです。\n①オーセンティケータ……802.1X対応スイッチや無線APなど。認証要求をサーバへ中継し、可否に応じて通信を制御する（B）\n②サプリカント……認証を要求するソフトウェア。主要OSに標準実装（A）\n③認証サーバ……可否を判断するサーバ。通常はRADIUS（C）\nこれら間の認証プロトコルがEAPです。",
    "12": "APにアソシエーションしていたクライアントが移動して別のAPへアソシエーションし直すことをローミングといいます（D）。受信電波が弱くなると別APへつなぎ直して強度を上げます。ローミングには共通SSID（ESSID）と、隣接APのカバレッジを少し重ねる設計が必要です。チーミング／グルーピング／スタッキングは本用語ではありません。",
    "13": "シスコの無線LANには分散管理型と集中管理型があります。分散管理型では各APが独立し、使うAPはAutonomous APです。集中管理型はWLCとLightweight APで構成され、1台のWLCで複数Lightweight APを一括管理します（A）。大規模では集中管理型が一般的です。Standalone／Bridge／Managementは本設問の管理用AP種別としては正しくありません。",
    "14": "WLCは集中管理型で無線LANを構成する装置です。複数APをWLCで一括管理するため、個別にAPを設定する必要がなくなります（D）。管理対象APはLightweight APです。構成が複雑になる（A）は誤りで、導入コストはかかる（Eは利点ではない）。管理下APに同じSSID必須でもなく（B）、LightweightとAutonomousの同時管理もできません（C）。",
    "15": "WLC導入メリットの対応は次のとおりです。\n①動的チャネル（周波数）の設定の自動化……RRMによりチャネル割当・調整や出力管理を行い、干渉時はチャネル変更などで回避（A）\n②無線LANの展開プロセスの簡略化……クライアントデータをCAPWAPでWLCへ集約し、SSIDごとにVLANを一括付与（B）\n③クライアントのパフォーマンス向上……接続集中時に別Lightweight APへ切り替え負荷分散（C）",
    "16": "WLCの推奨設定は次のとおりです。PSKよりIEEE 802.1Xを使う（Aは逆で非推奨）、トランクでは必要VLANのみ許可（Bの全VLAN許可は非推奨）、内蔵DHCPは無効化（Cは常時有効とするため非推奨）、隣接APには異なるチャネルを割り当てる（E）。同じチャネル割当（D）は干渉の原因です。",
    "17": "WLCのポート／インターフェイス対応は次のとおりです。\n①動的（dynamic）インターフェイス……無線クライアントのトラフィックを扱い、VLANを割り当てる（C）\n②サービスポート……out-of-band管理用の管理専用ポート（A）\n③仮想（virtual）インターフェイス……モビリティ機能で使用（B）\nほかにディストリビューションシステムポート、管理／APマネージャインターフェイスなどがあります。",
    "18": "WLCはブラウザGUIでの設定・管理をサポートします。SSIDなどをLightweight APへ割り当てるにはGUIで新規WLANを作成し、次の2つを指定する必要があります。プロファイル名（C）とSSID（D）。デフォルトではSSIDにプロファイル名と同じ文字列が表示されます。管理IFやIP、QoS単体指定が必須というわけではありません。",
    "19": "Lightweight APは起動後に自身のIP取得を試み（デフォルトでDHCPクライアント）、取得後にWLCのIPを検出してjoinします。検出方法にはDHCPオプション43による学習（E）、DNSでのcisco-capwap-controller名前解決、サブネットへのブロードキャスト、静的指定があります。CDP／マルチキャスト／ルータ通知／プローブ要求はWLC検出手段として挙げられません。",
    "20": "WLCとLightweight APの間でクライアントデータや制御情報の送受信に使うのはCAPWAPです（C）。Lightweight APは受信フレームをCAPWAPでカプセル化してWLCへ転送し、集中管理します。この接続をCAPWAPトンネルと呼びます。LDAP、LLDP、PPP、CDPは本用途ではありません。",
    "21": "通常、Lightweight APはWLC切断時にクライアントへサービス提供できません。FlexConnectモードでは、WLC切断後も認証やスイッチング処理をAP側で行い、引き続きサービス提供が可能です（A）。ローカルはデフォルトモードで認証／スイッチングをWLC側で行います。シングル／ダブルは存在せず、Mobility Expressは別の展開方式です。",
    "22": "WPA2-PSKでパスワード（事前共有キー）を指定するフォーマットはHEX（16進数）（B）とASCII（D）です。HEXは0〜9とA〜Fで最大64桁、ASCIIは半角英数字8〜63文字です。binary／base64／decimalはGUIの指定フォーマットとして挙げられません。",
    "23": "WLCのセキュリティはLayer2とLayer3を個別設定できます。\n①レイヤ2……WPA＋WPA2（B）、802.1X（C）など（静的WEPやなしも含む）\n②レイヤ3……Web Policy（A）、パススルー（D）など\nWeb Policy有効時はWeb認証が可能で、AuthenticationやPassthrough（ユーザ／パスワードなしで許可）などのオプションがあります。",
    "24": "WLCへのアクセス制御にはCPU ACLを設定します（D）。SNMP／HTTPS／SSH／Telnetなどの管理プロトコルや、RADIUS／DHCPなどのサービスプロトコルを制御できます。設定はGUIで行い、ルータACLと同様の考え方です。TACACS／RADIUS／FlexConnect自体が「アクセス制御機能名」として本設問の正解ではありません。",
    "25": "リンクアグリゲーションは複数物理ポートを1論理ポートに集約し、冗長化や帯域増加に使います。WLCとスイッチ間で設定可能です。特徴として、集約メンバの物理ポートが1つでもUPしていればユーザトラフィックを転送できます（A）。最低2つ必須とするBは誤りです。WLCはLACP／PAgPをサポートしないため対向はmode onとし、mode active（C）は不適切です。帯域が500Mbpsに制限される（D）こともなく、未サポートとするEも誤りです。",
}

QUESTIONS = [
    {
        "id": 1,
        "question": "無線LANに使用される伝送媒体は次のどれですか。",
        "choices": {
            "A": "電波",
            "B": "UTP",
            "C": "STP",
            "D": "光ファイバケーブル",
            "E": "同軸ケーブル",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 2,
        "question": "無線LANの標準規格は次のどれですか。",
        "choices": {
            "A": "IEEE 802.3",
            "B": "IEEE 802.11",
            "C": "IEEE 802.1",
            "D": "IEEE 802.1X",
            "E": "IEEE 802.3ad",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 3,
        "question": "無線LANにおいてAPを設置する通信方式は次のどれですか。",
        "choices": {
            "A": "アドホック",
            "B": "リング",
            "C": "バス",
            "D": "インフラストラクチャ",
            "E": "ハブアンドスポーク",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 4,
        "question": "無線LANの説明として正しいものを選択してください。",
        "choices": {
            "A": "無線LANクライアントは同時に複数のAPに接続できる",
            "B": "無線LANは全二重通信と半二重通信をサポートしている",
            "C": "APは定期的にビーコンを送信している",
            "D": "無線LANは有線LANに比べセキュリティはあまり考慮しなくてよい",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 5,
        "question": "アソシエーション応答は次のどの802.11フレームタイプに分類されますか。",
        "choices": {
            "A": "管理",
            "B": "制御",
            "C": "データ",
            "D": "アクション",
            "E": "アクティブ",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 6,
        "question": "無線LAN通信の衝突を最小限に抑える仕組みは次のどれですか。",
        "choices": {
            "A": "CSMA/CD",
            "B": "CSMA/CA",
            "C": "FlexConnect",
            "D": "Mobility Express",
            "E": "CAPWAP",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 7,
        "question": (
            "ある管理者は、3台のAPと10台のクライアントが接続する無線LANのネットワークを構築しました。"
            "このネットワークは何と呼ばれますか。"
        ),
        "choices": {
            "A": "BSS",
            "B": "BSSID",
            "C": "SSID",
            "D": "ESS",
            "E": "ESSID",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 8,
        "question": "WPA2がサポートするセキュリティモードを選択してください。（2つ選択）",
        "choices": {
            "A": "パーソナル",
            "B": "エンタープライズ",
            "C": "リレーション",
            "D": "Web",
            "E": "コーポレイト",
        },
        "answer": ["A", "B"],
        "selectCount": 2,
    },
    {
        "id": 9,
        "question": "暗号化強度が一番高いアルゴリズムは次のどれですか。",
        "choices": {
            "A": "TKIP",
            "B": "RC4",
            "C": "AES",
            "D": "WEP",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 10,
        "question": "WPA2-PSKの中で暗号化強度が一番高いアルゴリズムは次のどれですか。",
        "choices": {
            "A": "AES-128",
            "B": "AES-256",
            "C": "TKIP",
            "D": "RC4",
            "E": "WEP",
        },
        "answer": ["B"],
        "selectCount": 1,
    },
    {
        "id": 11,
        "question": (
            "①〜③の説明に該当する802.1X認証のコンポーネントをそれぞれ選択してください。\n"
            "①認証情報を中継し、認証の可否を受けて通信制御を行う機器\n"
            "②認証を要求するソフトウェア\n"
            "③認証の可否を判断するサーバ"
        ),
        "choices": {
            "A": "サプリカント",
            "B": "オーセンティケータ",
            "C": "認証サーバ",
        },
        "answer": ["B", "A", "C"],
        "selectCount": 3,
        "type": "ordered",
        "mappingLabels": ["①", "②", "③"],
    },
    {
        "id": 12,
        "question": "無線LANクライアントが接続中のAPから別のAPに接続し直すことを何といいますか。",
        "choices": {
            "A": "チーミング",
            "B": "グルーピング",
            "C": "スタッキング",
            "D": "ローミング",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 13,
        "question": (
            "Cisco無線LANコントローラでAPを管理するには、どの種類のAPを導入する必要がありますか。"
        ),
        "choices": {
            "A": "Lightweight",
            "B": "Autonomous",
            "C": "Standalone",
            "D": "Bridge",
            "E": "Management",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 14,
        "question": "Cisco無線LANコントローラの特徴として正しいものを選択してください。",
        "choices": {
            "A": "複数のAPを一元管理できるが、無線ネットワークの構成は複雑になる",
            "B": "無線LANコントローラで管理するAPには、同じSSIDを割り当てる必要がある",
            "C": "Lightweight APとAutonomous APを同時に管理できる",
            "D": "複数のAPを個別に設定する必要がなくなる",
            "E": "導入コストを抑えることができる",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 15,
        "question": (
            "①〜③の説明に該当するCisco無線LANコントローラの導入メリットをそれぞれ選択してください。\n"
            "①WAPの使用周波数および出力電波を管理できる\n"
            "②ユーザからのトラフィックをVLANトラフィックとして一元的に管理する\n"
            "③クライアントのスループットを最大化するためにAPの負荷分散を自動的に行う"
        ),
        "choices": {
            "A": "動的チャネル（周波数）の設定の自動化",
            "B": "無線LANの展開プロセスの簡略化",
            "C": "クライアントのパフォーマンス向上",
        },
        "answer": ["A", "B", "C"],
        "selectCount": 3,
        "type": "ordered",
        "mappingLabels": ["①", "②", "③"],
    },
    {
        "id": 16,
        "question": "Cisco無線LANコントローラの推奨設定を選択してください。",
        "choices": {
            "A": "セキュリティ強化のためにPSK認証を選択する",
            "B": "WLCが接続しているスイッチのトランクポートでは、すべてのVLANを許可する設定にする",
            "C": "コントローラの内蔵DHCPサーバ機能を常に有効にする",
            "D": "隣接しているアクセスポイントには同じチャネルを割り当てる",
            "E": "隣接しているアクセスポイントには異なるチャネルを割り当てる",
        },
        "answer": ["E"],
        "selectCount": 1,
    },
    {
        "id": 17,
        "question": (
            "①〜③の説明に該当するCisco無線LANコントローラのポート、またはインターフェイスを"
            "それぞれ選択してください。\n"
            "①無線LANクライアントのトラフィックを扱うために使用される\n"
            "②out-of-bandの管理に使用される\n"
            "③モビリティ機能で使用される"
        ),
        "choices": {
            "A": "サービスポート",
            "B": "仮想(virtual)インターフェイス",
            "C": "動的(dynamic)インターフェイス",
        },
        "answer": ["C", "A", "B"],
        "selectCount": 3,
        "type": "ordered",
        "mappingLabels": ["①", "②", "③"],
    },
    {
        "id": 18,
        "question": (
            "Cisco無線LANコントローラのGUI画面からWLANを作成する場合、"
            "次のどの値を指定する必要がありますか。（2つ選択）"
        ),
        "choices": {
            "A": "管理インターフェイス",
            "B": "IPアドレス",
            "C": "プロファイル名",
            "D": "SSID",
            "E": "QoSの設定",
        },
        "answer": ["C", "D"],
        "selectCount": 2,
    },
    {
        "id": 19,
        "question": "Lightweight APは起動時に、どのようにWLCのIPアドレスを学習しますか。",
        "choices": {
            "A": "CDPを使用して学習",
            "B": "マルチキャストによりWLCを検出",
            "C": "ルータからの通知メッセージにより検出",
            "D": "プローブ要求を送信して検出",
            "E": "DHCPのオプション43により学習",
        },
        "answer": ["E"],
        "selectCount": 1,
    },
    {
        "id": 20,
        "question": (
            "Cisco無線LANコントローラとLightweight APの間で、データトラフィックや制御情報の"
            "送受信に使用されるプロトコルは次のどれですか。"
        ),
        "choices": {
            "A": "LDAP",
            "B": "LLDP",
            "C": "CAPWAP",
            "D": "PPP",
            "E": "CDP",
        },
        "answer": ["C"],
        "selectCount": 1,
    },
    {
        "id": 21,
        "question": (
            "Cisco無線LANコントローラとの接続が切れても、無線クライアントに引き続きサービスを"
            "提供できるLightweight APのモードは次のどれですか。"
        ),
        "choices": {
            "A": "FlexConnect",
            "B": "シングル",
            "C": "ダブル",
            "D": "ローカル",
            "E": "Mobility Express",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
    {
        "id": 22,
        "question": (
            "Cisco無線LANコントローラのGUI画面で選択できるWPA2-PSKのフォーマットは"
            "次のどれですか。（2つ選択）"
        ),
        "choices": {
            "A": "binary",
            "B": "HEX(16進数)",
            "C": "base64",
            "D": "ASCII",
            "E": "decimal(小数点)",
        },
        "answer": ["B", "D"],
        "selectCount": 2,
    },
    {
        "id": 23,
        "question": (
            "①〜②の説明に該当するCisco無線LANコントローラのセキュリティ項目を選択してください。"
            "（2つずつ選択）\n"
            "①レイヤー2セキュリティメカニズム\n"
            "②レイヤー3セキュリティメカニズム"
        ),
        "choices": {
            "A": "Web Policy",
            "B": "WPA＋WPA2",
            "C": "802.1X",
            "D": "パススルー",
        },
        "answer": ["B", "C", "A", "D"],
        "selectCount": 4,
        "type": "ordered",
        "mappingLabels": ["①", "①", "②", "②"],
    },
    {
        "id": 24,
        "question": "Cisco無線LANコントローラへのアクセスを制御するには、次のどの機能を使用しますか。",
        "choices": {
            "A": "TACACS",
            "B": "RADIUS",
            "C": "FlexConnect",
            "D": "CPU ACL",
        },
        "answer": ["D"],
        "selectCount": 1,
    },
    {
        "id": 25,
        "question": (
            "Cisco無線LANコントローラにおけるリンクアグリゲーションの説明として正しいものを"
            "選択してください。"
        ),
        "choices": {
            "A": "ユーザトラフィックを転送するには、最低1つ以上の物理ポートがUPしている必要がある",
            "B": "ユーザトラフィックを転送するには、最低2つ以上の物理ポートがUPしている必要がある",
            "C": "対向のスイッチはmode activeで設定する",
            "D": "リンクアグリゲーションを設定すると、WLCの帯域が500Mbpsに制限される",
            "E": "Cisco無線LANコントローラはリンクアグリゲーションをサポートしていない",
        },
        "answer": ["A"],
        "selectCount": 1,
    },
]

QUESTION_IMAGE_IDS: list[int] = []
ANS_IMAGE_IDS = [6, 11, 20, 23]

# Absolute coords on full 2532x1170 spreads — refined after visual QA
QUESTION_CROPS: dict = {}

ANS_CROPS = {
    "13-6-ans": {
        "page": "262",
        "box": [520, 195, 1200, 485],
        "file": "images/figures/ch13_q06_ans.png",
        "note": "【CSMA/CAによる衝突回避】 sequence diagram",
        "source": "book_images/262.png",
    },
    "13-11-ans": {
        "page": "264",
        "box": [520, 590, 1180, 790],
        "file": "images/figures/ch13_q11_ans.png",
        "note": "【IEEE 802.1X認証】 supplicant/authenticator/RADIUS",
        "source": "book_images/264.png",
    },
    "13-20-ans": {
        "page": "268",
        "box": [530, 820, 1185, 1060],
        "file": "images/figures/ch13_q20_ans.png",
        "note": "【CAPWAPトンネル】 WLC-AP encapsulation diagram",
        "source": "book_images/268.png",
    },
    "13-23-ans": {
        "page": "269",
        "box": [1345, 70, 1985, 470],
        "file": "images/figures/ch13_q23_ans.png",
        "note": "【セキュリティの設定画面（Layer2/Layer3）】 WLC GUI",
        "source": "book_images/269.png",
        "box2": [1345, 530, 1985, 780],
    },
}
