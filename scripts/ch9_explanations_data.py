# -*- coding: utf-8 -*-
"""Chapter 9 explanation override bodies (without leading 正解: line) + question defs.

Book pages (scan files): questions 170–181, answers 181–197.
Printed pages approx. 350–372 (Q) / 373–406 (A). 44 questions.
"""

CH9 = {
    "1": "ルーティングプロトコルは、アルゴリズムの違いにより次の2つのタイプに分類できます。アルゴリズムとは、通知する情報（アップデート）やその情報の処理方法、ベストパスの計算方法などの仕組みのことです。\n・ディスタンスベクター型……ディスタンス（距離）とベクター（方向）の2つの値を使用してベストパスを決定します。ディスタンスとは宛先ネットワークまでに経由するルータの数（ホップカウント）、ベクターとはネクストホップを指します。ディスタンスベクター型は仕組みがシンプルでルータ負荷は低い一方、ルーティングループを引き起こしやすい欠点があります。ディスタンスベクター型にはRIPv1、RIPv2、IGRPがあります（A、B、C）。\n・リンクステート型……アップデートにLSAを使用し、接続ネットワーク（Link）とその状態（State）を通知します。各ルータのLSAを集めてトポロジを把握するため、ルーティングループのリスクを抑えられます。ただしLSAは情報量が多くメモリ・CPU負荷が増えます。リンクステート型にはOSPF、IS-ISがあります（D、E）。",
    "2": "OSPFはリンクステート型で最も代表的なルーティングプロトコルです。特徴は次のとおりです。\n・最初にHelloパケットを交換し、ネイバー関係を確立・維持する（G）\n・LSAをフラッディングし、エリア内で同じLSDBを保持する\n・SPF（ダイクストラ）アルゴリズムで最短パスを決定（CのDUALはEIGRPのため誤り）\n・ディスタンスベクターよりも高速コンバージェンスを実現する（A）\n・メトリックにはコストを使用する（F）\n・エリアによる階層型ルーティングで大規模ネットワークに対応できる（I）\n・クラスレスでありVLSMをサポート（Bのクラスフルは誤り）\n・手動ルート集約のみサポート（Dの自動集約も可能は誤り）\n・プレーンテキスト認証とMD5認証をサポート\nルーティングテーブルのルート情報を隣接に送信することはありません（E）。RIPv2より設定が簡単でもありません（H）。以上から、選択肢A、F、G、Iが正解です。",
    "3": "シングルエリアOSPFでは、規模拡大に伴いLSDB肥大、SPF計算頻度の増加、ルーティングテーブル肥大といった問題が発生します。複数エリアの階層構造にすることで解決できます。\nマルチエリアOSPFではLSAフラッディング範囲がエリア内に制限され、不安定なネットワークの影響を単一エリア内に閉じ込められ（E）、コンバージェンスも高速になります（C）。エリア境界でルート集約でき、エリア間のLSA数とLSDBサイズが減り、ルーティングオーバーヘッドも削減されます（D）。\n階層設計で設定が簡単になることはありません（B）。リンクステートはトポロジを正確に把握するため、ルーティングループは基本的に発生しません（A）。以上から、選択肢C、D、Eが正解です。",
    "4": "OSPFのエリアにはバックボーンエリアと標準エリアがあり、マルチエリアOSPFは2層の階層構造で自律システムを構成します。バックボーンエリアはエリア0です（①＝0）。\n・内部ルータ……すべてのインターフェイスが同じエリアに所属（②＝A、B、F、G、H、I）\n・バックボーンルータ……1つ以上のインターフェイスがバックボーンエリアに所属（③＝A、B、C、D、E）\n・ABR……2つ以上のエリアに所属するエリア境界ルータ（④＝C、D、E）\n・ASBR……外部AS（非OSPF）と接続するAS境界ルータ（⑤＝J）\n以上から、①0、②A,B,F,G,H,I、③A,B,C,D,E、④C,D,E、⑤Jです。",
    "5": "LSAタイプ1（ルータLSA）とタイプ2（ネットワークLSA）は発生エリア内のみフラッディングされます。タイプ3（ネットワーク集約LSA）はABRが生成しOSPFドメイン全体にフラッディングされます（E）。タイプ4（ASBR集約LSA）もABRが生成しドメイン全体にフラッディングされます（C）。タイプ5（AS外部LSA）はASBRが生成します（B）。以上から、ABRが生成しドメイン全体へフラッディングするのはタイプ3とタイプ4（C、E）です。",
    "6": "OSPFルータは次の3つのテーブルを保持します。\n・ネイバーテーブル（B）……認識しているOSPFネイバーのリスト\n・トポロジテーブル（D）……LSAを格納するテーブル（LSDB）\n・ルーティングテーブル（C）……パケット転送先を決定するルート情報\nLSAテーブルやリンクステートテーブルという名称のテーブルは持ちません（A、E）。以上から、選択肢B、C、Dが正解です。",
    "7": "OSPFパケットは次の5種類です。\n・Hello（A）……ネイバーの確立・維持\n・DBD（E）……LSDBのLSAリスト提示と同期\n・LSR（F）……LSA要求\n・LSU（G）……要求されたLSAの送信\n・LSAck（B）……DBD/LSUの確認応答\nQuery、Update、ReplyはEIGRPのパケットです（C、D、H）。以上から、選択肢A、B、E、F、Gが正解です。",
    "8": "OSPFのHelloパケットは、224.0.0.5のマルチキャストアドレスでネットワーク上に定期送信されます（C）。224.0.0.6はDR/BDR宛のマルチキャストアドレスです。その他の選択肢のアドレスはHelloの宛先としては使用しません。",
    "9": "ルータIDはOSPFルータを一意に識別する32ビット値です。管理者が任意に設定することも、インターフェイスアドレスから動的に割り当てることもできます（B）。ドメイン全体で一意である必要があり、エリアが異なっても重複しないよう割り当てます（D）。タイプ1のルータLSAで使用されます（F）。\n同じルーティングポリシーのグループIDではありません（A）。ネイバーと一致する必要はありません（C）。Hello交換時に決定するものではありません（E）。16ビット値でもありません（G）。以上から、選択肢B、D、Fが正解です。",
    "10": "CiscoルータのルータID決定優先順位は次のとおりです。\n①router-idコマンドで明示設定\n②ループバック（論理）インターフェイスの中で最大のIPアドレス\n③アクティブな物理インターフェイスの中で最大のIPアドレス\n以上から、選択肢Cが正解です。",
    "11": "router-idコマンド未設定の場合、ループバックインターフェイスの最大IPアドレスがルータIDになります。出力ではLoopback0が172.16.10.1、Loopback1が10.15.15.1なので、大きい方の172.16.10.1がルータIDです（B）。物理インターフェイスのアドレスは、ループバックがある場合はルータID選定に使われません。",
    "12": "マルチアクセスネットワークではDR/BDRを選出し、DROTHERはDR/BDRとだけ隣接します。LSAはDR/BDR宛のマルチキャスト224.0.0.6で送信されます。図ではRT2がDR、RT3がBDRのため、DROTHERのRT1は224.0.0.6へLSAを送信します（E）。224.0.0.5は全OSPFルータ宛、224.0.0.1/2は予約マルチキャスト、ブロードキャストは使用しません。",
    "13": "OSPFでDRおよびBDRが選出されるネットワークタイプは、ブロードキャスト（A）とNBMA（B）です。ポイントツーポイントやポイントツーマルチポイントではDR/BDRを選出しません。Hello/Deadタイマーやネイバー自動検出の有無もネットワークタイプごとに異なります。",
    "14": "OSPFプライオリティがデフォルトの場合、ルータIDが最大のルータがDRになります。RT1〜RT4のマルチアクセスではRT1がDR（A）、RT5とRT6のマルチアクセスではRT6がDR（F）です。ポイントツーポイント区間（ISP—RT1間、RT3—RT5間）ではDR/BDR選出はありません。",
    "15": "DRがダウンするとBDRがDRに昇格します。設問ではRouterA（プライオリティ5）がDR、RouterB（プライオリティ2）がBDRです。RouterC/D/Eはプライオリティ0のためDROTHER固定で新しいBDRにはなれません。したがってRouterAダウン後はDRがRouterB、BDRなし（E）です。",
    "16": "OSPFネイバー確立には、エリアID、Hello/Deadインターバル、認証、スタブエリアフラグ、ネットワークマスクの一致が必要です。Hello/Deadタイマー不一致（D）や異なるエリア設定（F）が原因になり得ます。\nプロセスIDやADの不一致でもネイバーは確立できます（C、E）。DR/BDR選出の有無に関係なく同一LAN上ではネイバーを確立します（A）。シングルエリアのエリアIDは任意です（B）。以上から、選択肢D、Fが正解です。",
    "17": "OSPFのHelloパケットには、ルータID、ネットワークマスク、エリアID、ネイバーリスト、Hello/Deadインターバル、DR/BDRアドレス、認証パスワード、スタブエリアフラグなどが含まれます。プロセスIDはHelloパケットに含まれません（B）。以上から、選択肢Bが正解です。",
    "18": "ネイバー確立で対向と一致させる必要があるのは、Hello/Deadインターバル（C）、認証パスワード（E）、エリアID（F）です。K値はEIGRP用（A）、プロセスIDはローカル（B）、プライオリティはDR選出用（D）、ルータIDはルータごとに固有（G）です。以上から、選択肢C、E、Fが正解です。",
    "19": "OSPFのネイバー／隣接状態は次の順です。\n①DOWN（F）……起動直後でHello未受信\n②INIT（D）……片方のみHello受信\n③2WAY（B）……双方でHello受信し相互認識（マルチアクセスではここでDR/BDR選出）\n④EXSTART（A）……マスター／スレーブ決定\n⑤EXCHANGE（E）……DBDでLSAリスト提示\n⑥LOADING（G）……不足LSAをLSRで要求しLSUで同期\n⑦FULL（C）……LSDB完全同期\n以上から、①F、②D、③B、④A、⑤E、⑥G、⑦Cです。",
    "20": "DRはLSA交換を取りまとめるため、DRとして動作していれば他ルータとLSDBが完全同期、すなわちFULL状態になります（E）。DROTHER同士は単なるネイバー関係となり2WAY状態です（A）。2WAYやFULL以外が表示される場合は、ネイバー未確立またはLSDB未同期です。",
    "21": "OSPFコストは管理者が明示設定できますが、未設定時はインターフェイス帯域幅に基づき自動算出されます（E）。Ciscoルータのデフォルト計算式はコスト＝基準帯域幅÷インターフェイス帯域幅です。帯域幅と遅延、信頼性、MTUの組み合わせはOSPFコスト算出の標準パラメータではありません。",
    "22": "デフォルトコスト＝100÷インターフェイス帯域幅（Mbps）です。したがって100Mbpsインターフェイスのメトリック（コスト）は1です（B）。選択肢Cの10は誤りです。OSPFは宛先までのコスト合計が最小のルートをベストパスとします。帯域幅×遅延やホップ数はEIGRP/RIPの説明です（A、D、E）。",
    "23": "show ip route出力で、OSPFルートの[110/1564]のうちスラッシュ右側の1564がOSPFコストです（A）。110はアドミニストレーティブディスタンスでありプライオリティではありません（B誤り）。Cコードも表示されているためshow ip route ospf単体の出力ではありません（C誤り）。Loopback0の3.3.3.3がルータID候補です（D）。via 172.16.3.1は隣接のIPであり、ネイバーのルータIDとは限りません（E、F誤り）。以上から、選択肢A、Dが正解です。",
    "24": "R1のルーティングテーブルでは10.10.100.64/26宛に[110/2]のOSPFルートが2つあり、Gi1/0経由とGi1/1経由です。等コストのためGi1/0とGi1/1で負荷分散して送信します（D）。片方のインターフェイスのみ、またはスタティックルートでの送信ではありません。",
    "25": "ルーティングテーブルから、10.10.100.200宛パケットは10.10.100.192/27のOSPFルートを使用します。当該ルートの[110/1563]のうちスラッシュ右側の1563がメトリック（コスト）です（E）。3184439は別ルート（EIGRP）のメトリックです。",
    "26": "OSPFが認識しているネットワークタイプを確認するには、show ip ospf interfaceコマンドを使用します（A）。ネットワークタイプは出力の3行目付近に表示されます。show ip ospf neighborはネイバー一覧、show ip ospfはプロセス全般の表示です。選択肢B、Cは不正なコマンドです。",
    "27": "PPPが設定されたシリアルインターフェイスでOSPFを有効にすると、OSPFは回線がポイントツーポイントで動作していると判断し、デフォルトのネットワークタイプをポイントツーポイントに設定します（A）。ポイントツーポイントではDR/BDRを選出せず、Helloをマルチキャストで送信してネイバーを自動検出します。",
    "28": "コマンドからR1はGigabitEthernetインターフェイスでOSPFを動作させています。イーサネットなどのマルチアクセスインターフェイスでOSPFを有効にすると、ネットワークタイプはデフォルトでブロードキャストになります（E）。ネットワークタイプはshow ip ospf interfaceで確認できます。",
    "29": "設問の出力はshow ip ospf interfaceコマンドの一部です。Timer intervals configuredの行からHelloインターバル10秒、Deadインターバル40秒とわかります（B）。\nネットワークタイプ行は省略されていますが、DR/BDRが存在するためポイントツーポイントではありません（A誤り）。Neighbor Count is 3なのでネイバーは3つです（C誤り）。BDRのルータIDは10.10.100.1、インターフェイスアドレスは10.10.1.2であり、Eの「BDRのルータIDは10.10.1.2」は誤りです。インターフェイス自身のアドレスが10.10.100.1であるとも判断できません（D誤り）。以上から、選択肢Bが正解です。",
    "30": "安定したOSPF環境ではルータIDが変わらないことが望ましく、明示設定またはループバックアドレスの使用が推奨されます。設問ではルータID未明示のため、RT2のルータIDはループバックの10.0.0.2になります（B）。ループバックはダウンしにくいためプロセス安定にも寄与します（A）。\nプライオリティ未設定時は最大ルータIDのRT4がDRになります（C誤り）。ループバックから実データ転送はしません（D）。メトリック削減が主目的でもありません（E）。以上から、選択肢A、Bが正解です。",
    "31": "一度決定したルータIDは、router-idコマンドを実行してもすぐには変わりません。反映するにはOSPFプロセスの再起動（clear ip ospf process）またはルータ再起動が必要です。設問は他サービスへの影響を最小限にする要件があるため、OSPFの再起動が適切です（B）。ルータ全体の再起動は影響が大きいです（A）。",
    "32": "OSPFのnetworkコマンドではアドレスとワイルドカードマスクで対象インターフェイスを指定します。選択肢Cはnetwork 172.16.0.0 0.0.255.255 area 0とnetwork 2.2.2.2 0.0.0.0 area 0で、R2の接続ネットワークとLoopbackをエリア0に含めます。選択肢Eもワイルドカード0.0.0.31/0.0.0.3で各サブネットとLoopbackを正しく指定しています。\n選択肢B、Dはワイルドカードがサブネットマスク形式で誤りです。AはFa0/1側のnetworkが不足しています。以上から、選択肢C、Eが正解です。",
    "33": "インターフェイスに直接OSPFを設定するコマンドは(config-if)#ip ospf <process-id> area <area-id>です。必要なパラメータはプロセスID（E）とエリア（D）です。ワイルドカードマスクはnetwork方式で使い、インターフェイス直接設定では不要です。",
    "34": "OSPFでデフォルトルートをアドバタイズするには、自身のルーティングテーブルにデフォルトルートを登録したうえでdefault-information originateを設定します。選択肢Cはip route 0.0.0.0 0.0.0.0 serial 0/0/0とrouter ospf配下のdefault-information originateの組み合わせで正しいです。\nBはip routeがなくデフォルトをアドバタイズできません。D、Eはdefault-information originateやip ospfのモード指定が不適切です。Aのdefault-networkは適切ではありません。以上から、選択肢Cが正解です。",
    "35": "R1にはdefault-information originateがありますが、Gateway of last resortがなく実デフォルトルートがありません。そのためOSPFデフォルトをアドバタイズできず、サイトAからインターネットへ到達できません。ISP側（10.0.0.1）へのip route 0.0.0.0 0.0.0.0 10.0.0.1が必要です（C）。\nBのネクストホップは不適切です。R2側の設定では解決できません（D、E）。ip summary-addressはEIGRP用です（A）。",
    "36": "ロードバランシングとはトラフィックを複数パスに分配する機能です。OSPFコストは帯域幅から自動算出、または手動設定できます。したがってbandwidth（B）とip ospf cost（C）でロードバランシングを制御できます。clock rate、ip ospf priority、distance ospfではコストによる等コスト制御は行いません。",
    "37": "自身のOSPFルータIDを確認できるコマンドは次のとおりです。\n・show ip protocols（A）\n・show ip ospf interface（C）\n・show ip ospf database（F）\n・show ip ospf（G）\nshow ip ospf neighborはネイバーのルータIDのみ表示し自身のIDは出しません（B）。show ip route ospfにルータIDは出ません（D）。show ip ospf router-idは不正なコマンドです（E）。以上から、選択肢A、C、F、Gが正解です。",
    "38": "show ip ospf neighbor出力から、Ethernet0/0とEthernet0/1でDR/BDRが選出済み（FULL/DR・FULL/BDR）なので、Core-Roは複数のマルチアクセスネットワークに接続しています（C）。Serial0/0はFULL/-でDR選出なしです。ネイバー2.2.2.2はFULL/DRで、Priがデフォルト1より大きいためip ospf priorityが設定されていると判断できます（F）。\nDR選出は済んでおり最中ではありません（A）。192.168.1.2はFULL/-でDROTHER表示ではありません（B）。Core-Ro自身はEthernet上でDRになっていません（D）。2.2.2.2ダウン時にCore-RoがDRになるとは限りません（E）。Address列はネイバーのIPであり、Interface列がローカルIFです（G誤り）。以上から、選択肢C、Fが正解です。",
    "39": "パッシブインターフェイスを設定すると、そのインターフェイス上でOSPFパケットの送信が停止し、Helloも送られなくなるためネイバーは確立されません（E）。対向にルータがいないインターフェイスで不要なHelloを抑止できます。仮想リンク、ネイバー指定、エリア、プライオリティではHello抑止はできません。",
    "40": "OSPFはプレーンテキスト認証とMD5認証をサポートしています（C）。プレーンテキストはパスワードを平文で交換するため安全性が低く、MD5はハッシュを交換するためより安全です。認証非サポートやNV認証だけ、という説明は誤りです。",
    "41": "インターフェイスのMTUが異なると、DBDに含まれるMTUが大きい場合にパケットを無視し、EXSTART/EXCHANGEから先へ進めないためネイバーを確立できません。解決策は双方のMTUを揃えること（D）、またはip ospf mtu-ignoreでMTU不一致検出を停止すること（E）です。\nコスト変更やエリア0変更では解決しません（A、B）。サブネットマスクは既に一致しており原因ではありません（C）。以上から、選択肢D、Eが正解です。",
    "42": "IPv6ネットワークで使用されるリンクステートルーティングプロトコルはOSPFv3です（A）。OSPFv2はIPv4向け、RIPngはディスタンスベクターです。OSPF for IPv6やOSPFv6という名称のプロトコルは存在しません（B、E）。",
    "43": "OSPFv3はIPv6対応のOSPFv2改訂版（RFC5340）です。ルータIDは32ビットでIPv6アドレスは使えません（F誤り）。DR/BDR選出あり（D誤り）、階層型エリアも必要（E誤り）。\nOSPFv2と異なる点として、認証にIPsec（A）、IPv6ネクストヘッダ89（C）、新しいLSAを2つ定義（G）があります。宛先はIPv6マルチキャスト、送信元にリンクローカルを使います（Bは宛先をリンクローカルとしているため誤り）。以上から、選択肢A、C、Gが正解です。",
    "44": "OSPFv3基本設定では次を使用します。\n・(config)#ipv6 router ospf <process-id>（F）\n・(config-rtr)#router-id <router-id>（D）\n・(config-if)#ipv6 ospf <process-id> area <area-id>（C）\nnetworkコマンドは使用しません（B、E誤り）。router ipv6 ospf構文も誤りです（A）。以上から、選択肢C、D、Fが正解です。"
}

QUESTIONS = [
    {
        "id": 1,
        "question": "ディスタンスベクター型のルーティングプロトコルは次のどれですか。（3つ選択）",
        "choices": {
            "A": "RIPv1",
            "B": "RIPv2",
            "C": "IGRP",
            "D": "OSPF",
            "E": "IS-IS"
        },
        "answer": [
            "A",
            "B",
            "C"
        ],
        "selectCount": 3
    },
    {
        "id": 2,
        "question": "OSPFの特徴として正しいものを選択してください。（4つ選択）",
        "choices": {
            "A": "コンバージェンスが高速である",
            "B": "クラスフルルーティングプロトコルである",
            "C": "最適ルートを決定するためにDUALアルゴリズムを使用している",
            "D": "自動ルート集約と手動ルート集約が可能である",
            "E": "隣接ルータにルーティングテーブルのルート情報を送信する",
            "F": "最適ルートを決定するためにコストを使用している",
            "G": "ルート情報を交換するよりも前にネイバーを検出する",
            "H": "RIPv2よりも設定が簡単である",
            "I": "階層型ルーティングを行う"
        },
        "answer": [
            "A",
            "F",
            "G",
            "I"
        ],
        "selectCount": 4
    },
    {
        "id": 3,
        "question": "大規模なOSPFネットワークにおいて階層型構造を使用するメリットを選択してください。（3つ選択）",
        "choices": {
            "A": "ルーティングループを回避することができる",
            "B": "ルータの設定の複雑さを低減することができる",
            "C": "コンバージェンス（収束）が速くなる",
            "D": "ルーティングのオーバーヘッドを削減することができる",
            "E": "不安定なネットワークによる影響を単一のエリア内に閉じ込めることができる"
        },
        "answer": [
            "C",
            "D",
            "E"
        ],
        "selectCount": 3
    },
    {
        "id": 4,
        "question": "図のように階層化されたOSPFネットワークがあります。次の①～⑤の設問に答えてください。",
        "choices": {
            "A": "ルータA",
            "B": "ルータB",
            "C": "ルータC",
            "D": "ルータD",
            "E": "ルータE",
            "F": "ルータF",
            "G": "ルータG",
            "H": "ルータH",
            "I": "ルータI",
            "J": "ルータJ",
            "K": "ルータK",
            "0": "エリア0"
        },
        "answer": [
            "0",
            "A,B,F,G,H,I",
            "A,B,C,D,E",
            "C,D,E",
            "J"
        ],
        "selectCount": 5,
        "type": "mapping",
        "mappingLabels": [
            "① バックボーンエリアはどれですか。",
            "② 内部ルータはどれですか。",
            "③ バックボーンルータはどれですか。",
            "④ ABRはどのルータですか。",
            "⑤ ASBRはどのルータですか。"
        ]
    },
    {
        "id": 5,
        "question": "ABRが生成し、OSPFドメイン全体にフラッディングされるLSAは次のどれですか。（2つ選択）",
        "choices": {
            "A": "タイプ2: ネットワークLSA",
            "B": "タイプ5: AS外部LSA",
            "C": "タイプ4: ASBR集約LSA",
            "D": "タイプ1: ルータLSA",
            "E": "タイプ3: ネットワーク集約LSA"
        },
        "answer": [
            "C",
            "E"
        ],
        "selectCount": 2
    },
    {
        "id": 6,
        "question": "OSPFルータが持つテーブルを選択してください。（3つ選択）",
        "choices": {
            "A": "LSAテーブル",
            "B": "ネイバーテーブル",
            "C": "ルーティングテーブル",
            "D": "トポロジテーブル",
            "E": "リンクステートテーブル"
        },
        "answer": [
            "B",
            "C",
            "D"
        ],
        "selectCount": 3
    },
    {
        "id": 7,
        "question": "OSPFで使用されるパケットを選択してください。（5つ選択）",
        "choices": {
            "A": "Hello",
            "B": "LSAck",
            "C": "Query",
            "D": "Update",
            "E": "DBD",
            "F": "LSR",
            "G": "LSU",
            "H": "Reply"
        },
        "answer": [
            "A",
            "B",
            "E",
            "F",
            "G"
        ],
        "selectCount": 5
    },
    {
        "id": 8,
        "question": "OSPF Helloパケットがネットワーク上に送信されるときの宛先IPアドレスは次のどれですか。",
        "choices": {
            "A": "254.0.0.5",
            "B": "223.0.0.6",
            "C": "224.0.0.5",
            "D": "192.168.0.6",
            "E": "254.0.0.6"
        },
        "answer": [
            "C"
        ],
        "selectCount": 1
    },
    {
        "id": 9,
        "question": "OSPFのルータIDの説明として正しいものを選択してください。（3つ選択）",
        "choices": {
            "A": "同じルーティングポリシーを持つルータのグループIDである",
            "B": "管理者が任意に設定することも、インターフェイスのアドレスを使って動的に割り当てることもできる",
            "C": "ルータIDはOSPFネイバーと一致する必要がある",
            "D": "エリアが異なる場合でも重複しないように割り当てる必要がある",
            "E": "Helloパケットを交換してネイバー関係を確立する際に決定する",
            "F": "タイプ1のルータLSAで使用される",
            "G": "ルータIDは16ビット値である"
        },
        "answer": [
            "B",
            "D",
            "F"
        ],
        "selectCount": 3
    },
    {
        "id": 10,
        "question": "OSPFのルータIDを決定するときの優先順位として正しいものは次のどれですか。",
        "choices": {
            "A": "アクティブな物理インターフェイスの最大IPアドレス → router-idコマンド → 論理インターフェイスの最大IPアドレス",
            "B": "router-idコマンド → アクティブな物理インターフェイスの最小IPアドレス → 論理インターフェイスの最小IPアドレス",
            "C": "router-idコマンド → 論理インターフェイスの最大IPアドレス → アクティブな物理インターフェイスの最大IPアドレス",
            "D": "論理インターフェイスの最小IPアドレス → アクティブな物理インターフェイスの最小IPアドレス → router-idコマンド",
            "E": "アクティブな物理インターフェイスの最大IPアドレス → 論理インターフェイスの最大IPアドレス → router-idコマンド"
        },
        "answer": [
            "C"
        ],
        "selectCount": 1
    },
    {
        "id": 11,
        "question": "RT1はOSPFプロセスでrouter-idコマンドを設定していません。次の出力を参照し、RT1のルータIDを選択してください。",
        "choices": {
            "A": "10.15.15.1",
            "B": "172.16.10.1",
            "C": "192.168.1.1",
            "D": "192.168.2.1",
            "E": "192.168.3.1"
        },
        "answer": [
            "B"
        ],
        "selectCount": 1
    },
    {
        "id": 12,
        "question": "図のようなマルチアクセスネットワークでOSPFを構成しています。RT1がインターフェイスからLSAを送信するときの宛先アドレスは次のどれですか。",
        "choices": {
            "A": "224.0.0.1",
            "B": "224.0.0.2",
            "C": "255.255.255.255",
            "D": "224.0.0.5",
            "E": "224.0.0.6"
        },
        "answer": [
            "E"
        ],
        "selectCount": 1
    },
    {
        "id": 13,
        "question": "OSPFでDRおよびBDRが選出されるネットワークタイプは次のどれですか。（2つ選択）",
        "choices": {
            "A": "ブロードキャスト",
            "B": "NBMA",
            "C": "ポイントツーポイント",
            "D": "ポイントツーマルチポイント",
            "E": "ポイントツーマルチポイントノンブロードキャスト"
        },
        "answer": [
            "A",
            "B"
        ],
        "selectCount": 2
    },
    {
        "id": 14,
        "question": "図のようなネットワークで6台のルータをOSPFのエリア0で構成しています。各インターフェイスのOSPFプライオリティ値はデフォルトのままで、図中のアドレスはルータIDを示しています。このとき、DRに選出される可能性が高いのはどのルータですか。（2つ選択）",
        "choices": {
            "A": "RT1",
            "B": "RT2",
            "C": "RT3",
            "D": "RT4",
            "E": "RT5",
            "F": "RT6"
        },
        "answer": [
            "A",
            "F"
        ],
        "selectCount": 2
    },
    {
        "id": 15,
        "question": "図のようなネットワークでOSPFを設定しています。RouterAがダウンした場合、次に選ばれるDRとBDRの組み合わせとして正しいものは次のどれですか。",
        "choices": {
            "A": "DR：RouterB、BDR：RouterE",
            "B": "DR：RouterB、BDR：RouterC",
            "C": "DR：RouterE、BDR：RouterB",
            "D": "DR：RouterB、BDR：RouterCとRouterDとRouterE",
            "E": "DR：RouterB、BDR：なし"
        },
        "answer": [
            "E"
        ],
        "selectCount": 1
    },
    {
        "id": 16,
        "question": "図を参照し、RT1とRT3間でOSPFのネイバー関係が確立できない原因と考えられるものを選択してください。（2つ選択）",
        "choices": {
            "A": "RT1とRT2をDRとBDRに選出しているため、RT3とはネイバー関係を確立していない",
            "B": "シングルエリアOSPFであるため、エリア0（バックボーンエリア）以外のエリアIDに設定する必要がある",
            "C": "OSPFのプロセスIDが同じ値に設定されていない",
            "D": "HelloおよびDeadタイマーが同じ値に設定されていない",
            "E": "アドミニストレーティブディスタンスが同じ値に設定されていない",
            "F": "RT1とRT3は異なるエリアに設定されている"
        },
        "answer": [
            "D",
            "F"
        ],
        "selectCount": 2
    },
    {
        "id": 17,
        "question": "OSPF Helloパケットに含まれない情報は次のどれですか。",
        "choices": {
            "A": "ルータID",
            "B": "プロセスID",
            "C": "サブネットマスク",
            "D": "エリアID",
            "E": "DRとBDRのIPアドレス",
            "F": "Hello/Deadインターバル"
        },
        "answer": [
            "B"
        ],
        "selectCount": 1
    },
    {
        "id": 18,
        "question": "OSPFネイバーを確立するためにネイバーと一致させる必要がある値は次のどれですか。（3つ選択）",
        "choices": {
            "A": "K値",
            "B": "プロセスID",
            "C": "Hello/Deadインターバル",
            "D": "OSPFプライオリティ",
            "E": "認証パスワード",
            "F": "エリアID",
            "G": "ルータID"
        },
        "answer": [
            "C",
            "E",
            "F"
        ],
        "selectCount": 3
    },
    {
        "id": 19,
        "question": "①～⑦の説明に該当するOSPFの状態を、次の選択肢から選択してください。",
        "choices": {
            "A": "EXSTART状態",
            "B": "2WAY状態",
            "C": "FULL状態",
            "D": "INIT状態",
            "E": "EXCHANGE状態",
            "F": "DOWN状態",
            "G": "LOADING状態"
        },
        "answer": [
            "F",
            "D",
            "B",
            "A",
            "E",
            "G",
            "C"
        ],
        "selectCount": 7,
        "type": "ordered",
        "mappingLabels": [
            "① OSPFプロセスが起動した直後で、Helloパケットは受信していない",
            "② 片方でのみHelloパケットを受信している",
            "③ 双方でHelloパケットを受信し、お互いに存在を認識している",
            "④ マスターとスレーブを決定している",
            "⑤ DBDパケットを送信し自身が保持するLSAのリストを提示している",
            "⑥ 自身のLSDBを比較して必要なLSAを要求している",
            "⑦ 必要なLSAを受信し、LSDBが完全に同期された"
        ]
    },
    {
        "id": 20,
        "question": "あるルータにOSPFの設定をしています。このルータはDRとして動作させる予定です。show ip ospf neighborコマンドを実行した際に、ネイバーとの間でどのような状態になっていれば、DRとして動作していると判断できますか。",
        "choices": {
            "A": "2WAY",
            "B": "EXSTART",
            "C": "EXCHANGE",
            "D": "LOADING",
            "E": "FULL"
        },
        "answer": [
            "E"
        ],
        "selectCount": 1
    },
    {
        "id": 21,
        "question": "CiscoルータでOSPFルーティングプロトコルを使用するとき、OSPFコストを求めるために使用するパラメータは次のどれですか。",
        "choices": {
            "A": "帯域幅と遅延",
            "B": "インターフェイスの信頼性と遅延",
            "C": "インターフェイスの信頼性",
            "D": "帯域幅とMTU",
            "E": "帯域幅"
        },
        "answer": [
            "E"
        ],
        "selectCount": 1
    },
    {
        "id": 22,
        "question": "OSPFのメトリックの説明として正しいものを選択してください。",
        "choices": {
            "A": "帯域幅、遅延の積に256を掛けた値を使用する",
            "B": "デフォルトでは、100Mbpsのインターフェイスのメトリックは1である",
            "C": "デフォルトでは、100Mbpsのインターフェイスのメトリックは10である",
            "D": "ローカルルータから宛先ネットワークの間の最小帯域幅を使用する",
            "E": "ローカルルータから宛先ネットワークまでに経由するルータの数を使用する"
        },
        "answer": [
            "B",
            "C"
        ],
        "selectCount": 2
    },
    {
        "id": 23,
        "question": "次の出力を参照し、説明が正しいものを選択してください。（2つ選択）",
        "choices": {
            "A": "172.16.1.0の「1564」はOSPFコストを示している",
            "B": "172.16.1.0の「110」はOSPFプライオリティを示している",
            "C": "show ip route ospfコマンドの出力である",
            "D": "ルータIDは手動設定していない場合3.3.3.3になる",
            "E": "Serial0/0インターフェイスのIPアドレスは172.16.3.1である",
            "F": "OSPFネイバーのルータIDは172.16.3.1である"
        },
        "answer": [
            "A",
            "D"
        ],
        "selectCount": 2
    },
    {
        "id": 24,
        "question": "図のネットワークにおいて、R1とR2ではOSPFが動作しています。このとき、R1で受信した10.10.100.64/26宛のパケットは、どのように処理されますか。R1のルーティングテーブルの出力を参照し、正しいものを選択してください。",
        "choices": {
            "A": "インターフェイスGi1/2からのみ送信する",
            "B": "インターフェイスGi1/0からのみ送信する",
            "C": "インターフェイスGi1/1からのみ送信する",
            "D": "インターフェイスGi1/1とGi1/0で負荷分散して送信する",
            "E": "スタティックルートを使用して送信する"
        },
        "answer": [
            "D"
        ],
        "selectCount": 1
    },
    {
        "id": 25,
        "question": "次の出力はR1のルーティングテーブルを表示しています。R1が10.10.100.200宛のパケットを受信した場合、使用するルートのメトリックは次のどれですか。",
        "choices": {
            "A": "1",
            "B": "90",
            "C": "110",
            "D": "3104439",
            "E": "1563"
        },
        "answer": [
            "E"
        ],
        "selectCount": 1
    },
    {
        "id": 26,
        "question": "OSPFネットワークタイプを確認することができるコマンドは次のどれですか。",
        "choices": {
            "A": "show ip ospf interface",
            "B": "show ospf network",
            "C": "show ip ospf interface type",
            "D": "show ip ospf neighbor",
            "E": "show ip ospf"
        },
        "answer": [
            "A"
        ],
        "selectCount": 1
    },
    {
        "id": 27,
        "question": "PPPが設定されたシリアルインターフェイスでOSPFを有効にしました。このOSPFのネットワークタイプは次のどれですか。",
        "choices": {
            "A": "ポイントツーポイント",
            "B": "ブロードキャスト",
            "C": "NBMA",
            "D": "ポイントツーマルチポイント",
            "E": "ポイントツーマルチポイントノンブロードキャスト"
        },
        "answer": [
            "A"
        ],
        "selectCount": 1
    },
    {
        "id": 28,
        "question": "あるルータでOSPFを次のように設定しました。このOSPFのネットワークタイプは次のどれですか。",
        "choices": {
            "A": "ポイントツーポイント",
            "B": "NBMA",
            "C": "ポイントツーマルチポイント",
            "D": "ポイントツーマルチポイントノンブロードキャスト",
            "E": "ブロードキャスト"
        },
        "answer": [
            "E"
        ],
        "selectCount": 1
    },
    {
        "id": 29,
        "question": "次の出力を参照して、説明が正しいものを選択してください。",
        "choices": {
            "A": "OSPFのネットワークタイプはポイントツーポイントである",
            "B": "Helloインターバルは10秒、Deadインターバルは40秒である",
            "C": "ネイバー関係のルータは5つである",
            "D": "このインターフェイスのアドレスは10.10.100.1である",
            "E": "BDRのルータIDは10.10.1.2である"
        },
        "answer": [
            "B"
        ],
        "selectCount": 1
    },
    {
        "id": 30,
        "question": "RT2に設定したループバックインターフェイスの説明として適切なものを選択してください。（2つ選択）",
        "choices": {
            "A": "RT2のOSPFルーティングプロセスが安定する",
            "B": "RT2のルータIDが10.0.0.2になる",
            "C": "RT2はDRに選出される",
            "D": "RT2は実際にLo0インターフェイスからデータを転送する",
            "E": "RT2からアドバタイズするルートのメトリックを減らすことができる"
        },
        "answer": [
            "A",
            "B"
        ],
        "selectCount": 2
    },
    {
        "id": 31,
        "question": "あるルータでOSPFが動作しています。ルータIDを変更する必要があるため、router-idコマンドを実行しましたが、ルータIDは物理インターフェイスのアドレスのままでした。ルータIDを変更する方法として適切なものは次のどれですか。ただし、ルータが提供している他のサービスへの影響を最小限にする必要があります。",
        "choices": {
            "A": "ルータを再起動する",
            "B": "OSPFを再起動する",
            "C": "OSPFが動作しているインターフェイスをいったんshutdownし、その後no shutdownを実行する",
            "D": "ループバックインターフェイスを新規に作成し、IPアドレスを割り当てる",
            "E": "ルータIDは一度決定すると変更できない"
        },
        "answer": [
            "B"
        ],
        "selectCount": 1
    },
    {
        "id": 32,
        "question": "図の構成でOSPFを設定する必要があります。このとき、R2の設定として正しいものを選択してください。（2つ選択）",
        "choices": {
            "A": "router ospf 1\n network 172.16.2.32 0.0.0.31 area 0\n network 172.16.2.160 0.0.0.3 area 0\n network 2.2.2.2 0.0.0.0 area 0",
            "B": "router ospf 1\n network 172.16.0.0 255.255.0.0 area 0\n network 2.2.2.2 255.0.0.0 area 0",
            "C": "router ospf 1\n network 172.16.0.0 0.0.255.255 area 0\n network 2.2.2.2 0.0.0.0 area 0",
            "D": "router ospf 1\n network 172.16.2.32 255.255.255.224 area 0\n network 172.16.2.34 255.255.255.224 area 0\n network 172.16.2.160 255.255.255.224 area 0\n network 2.2.2.2 255.255.255.255 area 0",
            "E": "router ospf 1\n network 172.16.2.32 0.0.0.31 area 0\n network 172.16.2.64 0.0.0.31 area 0\n network 172.16.2.160 0.0.0.3 area 0\n network 2.2.2.2 0.0.0.0 area 0"
        },
        "answer": [
            "C",
            "E"
        ],
        "selectCount": 2
    },
    {
        "id": 33,
        "question": "ルータのインターフェイスに直接OSPFを設定しようとしています。このとき必要なパラメータは次のどれですか。（2つ選択）",
        "choices": {
            "A": "ワイルドカードマスク",
            "B": "ルータID",
            "C": "プライオリティ",
            "D": "エリアID",
            "E": "プロセスID"
        },
        "answer": [
            "D",
            "E"
        ],
        "selectCount": 2
    },
    {
        "id": 34,
        "question": "図を参照し、RT1がOSPFでデフォルトルートをアドバタイズするためのコマンドを選択してください。",
        "choices": {
            "A": "RT1(config)#router ospf 1\nRT1(config-router)#network 100.0.0.0 0.0.0.3 area 10\nRT1(config-router)#default-network 100.0.0.0",
            "B": "RT1(config)#router ospf 1\nRT1(config-router)#default-information originate",
            "C": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#router ospf 1\nRT1(config-router)#default-information originate",
            "D": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#interface serial 0/0/0\nRT1(config-if)#default-information originate",
            "E": "RT1(config)#ip route 0.0.0.0 0.0.0.0 serial 0/0/0\nRT1(config)#interface serial 0/0/0\nRT1(config-if)#ip ospf 1 area 10"
        },
        "answer": [
            "C"
        ],
        "selectCount": 1
    },
    {
        "id": 35,
        "question": "図のようなネットワークがあります。クライアントがインターネットにアクセスできるように、R1でデフォルトルートをOSPFルートとして通知するよう設定しました。しかし、サイトAのクライアントはインターネットにアクセスできません。出力を参照し、問題の解決方法として正しいものを選択してください。",
        "choices": {
            "A": "R1のGi1/0インターフェイスでip summary-addressコマンドを実行する",
            "B": "R1でip route 0.0.0.0 0.0.0.0 10.10.1.2コマンドを実行する",
            "C": "R1でip route 0.0.0.0 0.0.0.0 10.0.0.1コマンドを実行する",
            "D": "R2でdefault-information originateコマンドを実行する",
            "E": "R2でip route 0.0.0.0 0.0.0.0 10.10.1.1コマンドを実行する"
        },
        "answer": [
            "C"
        ],
        "selectCount": 1
    },
    {
        "id": 36,
        "question": "OSPFルーティングプロトコルで、宛先ネットワークに対するロードバランシングを制御することができるコマンドは次のどれですか。（2つ選択）",
        "choices": {
            "A": "(config-if)#clock rate",
            "B": "(config-if)#bandwidth",
            "C": "(config-if)#ip ospf cost",
            "D": "(config-if)#ip ospf priority",
            "E": "(config-router)#distance ospf"
        },
        "answer": [
            "B",
            "C"
        ],
        "selectCount": 2
    },
    {
        "id": 37,
        "question": "ルータ自身のOSPFルータIDを確認することができるコマンドは次のどれですか。（4つ選択）",
        "choices": {
            "A": "show ip protocols",
            "B": "show ip ospf neighbor",
            "C": "show ip ospf interface",
            "D": "show ip route ospf",
            "E": "show ip ospf router-id",
            "F": "show ip ospf database",
            "G": "show ip ospf"
        },
        "answer": [
            "A",
            "C",
            "F",
            "G"
        ],
        "selectCount": 4
    },
    {
        "id": 38,
        "question": "次の出力を参照し、説明が正しいものを選択してください。（2つ選択）",
        "choices": {
            "A": "2つのEthernetインターフェイスではDR選出が行われている最中である",
            "B": "ネイバー192.168.1.2はDROTHERである",
            "C": "Core-Roは複数のマルチアクセスネットワークに接続している",
            "D": "Core-RoはDRに選出されている",
            "E": "ネイバー2.2.2.2がダウンした場合、Core-RoがDRになる",
            "F": "ネイバー2.2.2.2にip ospf priorityコマンドが設定され、DRに選出されている",
            "G": "ネイバー3.3.3.3のEthernet0/1インターフェイスにはIPアドレス172.16.1.34が割り当てられている"
        },
        "answer": [
            "C",
            "F"
        ],
        "selectCount": 2
    },
    {
        "id": 39,
        "question": "OSPFルータのインターフェイスからHelloメッセージが送信されるのを防ぐことができる機能は次のどれですか。",
        "choices": {
            "A": "仮想リンク",
            "B": "ネイバー指定",
            "C": "OSPFエリア",
            "D": "OSPFプライオリティ",
            "E": "パッシブインターフェイス"
        },
        "answer": [
            "E"
        ],
        "selectCount": 1
    },
    {
        "id": 40,
        "question": "OSPFでサポートしている認証タイプとして適切な選択肢は次のどれですか。",
        "choices": {
            "A": "プレーンテキスト認証",
            "B": "MD5認証",
            "C": "プレーンテキスト認証とMD5認証",
            "D": "Null認証",
            "E": "認証はサポートしていない"
        },
        "answer": [
            "C"
        ],
        "selectCount": 1
    },
    {
        "id": 41,
        "question": "図のようなネットワークにおいて、RT1とRT2間で適切なネイバー関係を形成できません。この問題を解決するための方法として正しいものは次のどれですか。（2つ選択）",
        "choices": {
            "A": "RT1のOSPFコストを1522に設定する",
            "B": "OSPFエリアを0に変更する",
            "C": "サブネットマスクを255.255.255.252に変更する",
            "D": "RT1のMTUサイズを1500に設定する",
            "E": "RT1でip ospf mtu-ignoreコマンドを設定する"
        },
        "answer": [
            "D",
            "E"
        ],
        "selectCount": 2
    },
    {
        "id": 42,
        "question": "IPv6ネットワークで使用されるリンクステートルーティングプロトコルは次のどれですか。",
        "choices": {
            "A": "OSPFv3",
            "B": "OSPF for IPv6",
            "C": "RIPng",
            "D": "OSPFv2",
            "E": "OSPFv6"
        },
        "answer": [
            "A"
        ],
        "selectCount": 1
    },
    {
        "id": 43,
        "question": "OSPFv3の特徴として正しいものを選択してください。（3つ選択）",
        "choices": {
            "A": "OSPFパケットの認証にはIPsecを使用する",
            "B": "OSPFv3パケットの宛先IPアドレスには、リンクローカルアドレスを使用する",
            "C": "IPv6ヘッダのネクストヘッダには89を使用する",
            "D": "マルチアクセスネットワークでDR/BDRの選出を必要としない",
            "E": "大規模ネットワークにおいてもエリアによる階層型ネットワークを必要としない",
            "F": "OSPFv3のルータIDは、IPv6リンクローカルアドレスを使用する",
            "G": "新しく2つのLSAを定義している"
        },
        "answer": [
            "A",
            "C",
            "G"
        ],
        "selectCount": 3
    },
    {
        "id": 44,
        "question": "OSPFv3の基本設定で使用されるコマンドは次のどれですか。（3つ選択）",
        "choices": {
            "A": "(config)#router ipv6 ospf <process-id>\n(config-router)#network <address> <wildcard> area <area-id>",
            "B": "(config-if)#ipv6 ospf <process-id> area <area-id>",
            "C": "(config-router)#router-id <router-id>",
            "D": "(config-router)#ipv6 ospf interface <interface> area <area-id>",
            "E": "(config)#ipv6 router ospf <process-id>",
            "F": "(config-if)#ipv6 address ..."
        },
        "answer": [
            "C",
            "D",
            "F"
        ],
        "selectCount": 3
    }
]

ANS_IMAGE_IDS = [1, 5, 10, 13, 14, 19, 22, 29, 35, 38]
QUESTION_IMAGE_IDS = [4, 11, 12, 14, 15, 16, 23, 24, 25, 29, 30, 32, 34, 35, 38, 41]

ANS_IMAGE_IDS = set(ANS_IMAGE_IDS)
QUESTION_IMAGE_IDS = set(QUESTION_IMAGE_IDS)

ANS_CROPS = {
    "9-14-ans": {
        "page": "186",
        "box": [
            1395,
            290,
            1995,
            710
        ],
        "file": "images/figures/ch09_q14_ans.png",
        "note": "DR/BDR election annotated topology with multi-access legend"
    },
    "9-35-ans": {
        "page": "194",
        "box": [
            610,
            280,
            1205,
            895
        ],
        "file": "images/figures/ch09_q35_ans.png",
        "note": "default-information originate with/without default route"
    },
    "9-1-ans": {
        "page": "181",
        "box": [
            1320,
            640,
            2000,
            1020
        ],
        "file": "images/figures/ch09_q01_ans.png",
        "note": "Distance-vector path selection diagram"
    },
    "9-5-ans": {
        "page": "184",
        "box": [
            545,
            820,
            1185,
            1100
        ],
        "file": "images/figures/ch09_q05_ans.png",
        "note": "OSPF LSA type flooding scope diagram"
    },
    "9-10-ans": {
        "page": "185",
        "box": [
            560,
            560,
            1170,
            810
        ],
        "file": "images/figures/ch09_q10_ans.png",
        "note": "Router-ID selection priority diagram"
    },
    "9-13-ans": {
        "page": "186",
        "box": [
            545,
            200,
            1185,
            700
        ],
        "file": "images/figures/ch09_q13_ans.png",
        "note": "OSPF network type comparison table"
    },
    "9-19-ans": {
        "page": "188",
        "box": [
            545,
            120,
            1185,
            1050
        ],
        "file": "images/figures/ch09_q19_ans.png",
        "note": "OSPF neighbor state sequence DOWN to FULL"
    },
    "9-22-ans": {
        "page": "189",
        "box": [
            1320,
            220,
            2000,
            560
        ],
        "file": "images/figures/ch09_q22_ans.png",
        "note": "OSPF cost calculation topology"
    },
    "9-29-ans": {
        "page": "191",
        "box": [
            545,
            180,
            1185,
            1050
        ],
        "file": "images/figures/ch09_q29_ans.png",
        "note": "Annotated show ip ospf interface output"
    },
    "9-38-ans": {
        "page": "196",
        "box": [
            545,
            80,
            1185,
            700
        ],
        "file": "images/figures/ch09_q38_ans.png",
        "note": "Annotated show ip ospf neighbor fields"
    }
}

QUESTION_CROPS = {
    "9-4": {
        "page": "170",
        "box": [
            1400,
            125,
            1995,
            405
        ],
        "file": "images/figures/ch09_q04.png",
        "note": "hierarchical OSPF AS areas 0-3 + external AS topology",
        "source": "book_images/170.png"
    },
    "9-11": {
        "page": "171",
        "box": [
            1380,
            515,
            1965,
            720
        ],
        "file": "images/figures/ch09_q11.png",
        "note": "RT1 show ip interface brief CLI",
        "source": "book_images/171.png"
    },
    "9-12": {
        "page": "172",
        "box": [
            610,
            148,
            1120,
            405
        ],
        "file": "images/figures/ch09_q12.png",
        "note": "multi-access switch with RT1-RT5, DR/BDR labels",
        "source": "book_images/172.png"
    },
    "9-14": {
        "page": "172",
        "box": [
            1385,
            45,
            1995,
            365
        ],
        "file": "images/figures/ch09_q14.png",
        "note": "OSPF Area 0 topology RT1-RT6 + ISP (question diagram)",
        "source": "book_images/172.png"
    },
    "9-15": {
        "page": "172",
        "box": [
            1410,
            630,
            1995,
            875
        ],
        "file": "images/figures/ch09_q15.png",
        "note": "RouterA-E multi-access segment with priority and DR/BDR",
        "source": "book_images/172.png"
    },
    "9-16": {
        "page": "173",
        "box": [
            630,
            125,
            1140,
            345
        ],
        "file": "images/figures/ch09_q16.png",
        "note": "OSPF Area 0 RT1/RT2/RT3 on shared switch",
        "source": "book_images/173.png"
    },
    "9-23": {
        "page": "174",
        "box": [
            1415,
            435,
            1965,
            690
        ],
        "file": "images/figures/ch09_q23.png",
        "note": "show ip route OSPF cost excerpt",
        "source": "book_images/174.png"
    },
    "9-24": {
        "page": "175",
        "box": [
            535,
            165,
            1195,
            640
        ],
        "file": "images/figures/ch09_q24.png",
        "note": "R1-R2 dual-link topology + show ip route ECMP",
        "source": "book_images/175.png"
    },
    "9-25": {
        "page": "175",
        "box": [
            1355,
            155,
            1985,
            525
        ],
        "file": "images/figures/ch09_q25.png",
        "note": "R1 show ip route with O/D routes for metric lookup",
        "source": "book_images/175.png"
    },
    "9-29": {
        "page": "176",
        "box": [
            1390,
            105,
            1985,
            500
        ],
        "file": "images/figures/ch09_q29.png",
        "note": "partial show ip ospf interface output (DR/BDR/timers)",
        "source": "book_images/176.png"
    },
    "9-30": {
        "page": "177",
        "box": [
            555,
            155,
            1185,
            400
        ],
        "file": "images/figures/ch09_q30.png",
        "note": "OSPF Area 0 RT1-RT4 with loopbacks (diagram only)",
        "source": "book_images/177.png"
    },
    "9-32": {
        "page": "177",
        "box": [
            1380,
            120,
            1990,
            400
        ],
        "file": "images/figures/ch09_q32.png",
        "note": "OSPF Area 0 R1-R4 topology with subnets",
        "source": "book_images/177.png"
    },
    "9-34": {
        "page": "178",
        "box": [
            560,
            400,
            1175,
            795
        ],
        "file": "images/figures/ch09_q34.png",
        "note": "ISP-RT1-RT2 Area10 topology + RT1/RT2 OSPF configs",
        "source": "book_images/178.png"
    },
    "9-35": {
        "page": "179",
        "box": [
            535,
            190,
            1195,
            815
        ],
        "file": "images/figures/ch09_q35.png",
        "note": "topology+R1 CLI stitched above R2 CLI",
        "source": "book_images/179.png"
    },
    "9-38": {
        "page": "180",
        "box": [
            615,
            435,
            1195,
            615
        ],
        "file": "images/figures/ch09_q38.png",
        "note": "Core-Ro show ip ospf neighbor table (4 neighbors)",
        "source": "book_images/180.png"
    },
    "9-41": {
        "page": "180",
        "box": [
            1395,
            715,
            1985,
            915
        ],
        "file": "images/figures/ch09_q41.png",
        "note": "RT1-RT2 Area1 cost/MTU mismatch topology",
        "source": "book_images/180.png"
    }
}
