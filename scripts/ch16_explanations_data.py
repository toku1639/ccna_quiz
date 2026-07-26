# -*- coding: utf-8 -*-
"""Generate chapter 16 curated questions + explanations from book pages.

Questions 312–319 / answers 320–334L. 37 items. Title page 311R.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Verified answer headers from book pages 320–334L
BOOK_ANSWERS = {
    1: ["D"],
    2: ["A"],
    3: ["B", "E"],
    4: ["E"],
    5: ["B"],
    6: ["D"],
    7: ["E"],
    8: ["A", "E"],
    9: ["C"],
    10: ["C"],
    11: ["B", "C"],
    12: ["D"],
    13: ["C"],
    14: ["D"],
    15: ["D", "E"],
    16: ["B"],
    17: ["D"],
    18: ["C", "E"],
    19: ["B"],
    20: ["B"],
    21: ["C"],
    22: ["D"],
    23: ["A", "D", "F"],
    24: ["B"],
    25: ["D", "E"],
    26: ["C"],
    27: ["B", "C"],
    28: ["B"],
    29: ["B", "C"],
    30: ["E"],
    31: ["E"],
    32: ["C", "E"],
    33: ["D"],
    34: ["B", "D"],
    35: ["A", "B", "E"],
    36: ["C"],
    37: ["A"],
}

CH16 = {
    "1": "コンソールパスワード（コンソールポートに対するパスワード）を設定すると、コンソールポートから管理アクセスを試みたときにパスワード入力を要求するプロンプト「Password:」が表示され、正しいパスワードが入力されるまでルータにログインできません。\nコンソールパスワードは次のコマンドで設定します。\n(config)#line console 0\n(config-line)#password <password>\n(config-line)#login\nコンソールポートは1つしかないためライン番号は常に0を指定します。loginコマンドは、ログイン時のパスワードによる認証機能を有効化するための設定です。以上から選択肢Dが正解です。AとCはライン番号が1になっています。またAとBはコマンドが間違っています。",
    "2": "コンソールパスワードの設定は line console 0 に対して行います（解答1を参照）。出力の「line con 0」には login コマンドの設定がありません。loginコマンドなし（no login）の場合、たとえ password コマンドを設定していても、コンソール接続の際にパスワードは要求されません（A）。password cisco コマンド自体は正しい設定です（C）。パスワードを反映するためにルータの再起動は不要です（B）。特権EXECモードパスワードが不足していてもコンソールパスワードの設定に影響はありません（D）。コンソールポートのパスワードはデフォルトでは暗号化されません（E）。",
    "3": "VTY（仮想端末）パスワードを設定すると、TCP/IPネットワーク経由でルータやスイッチにリモートからTelnet接続できます。CiscoルータやCatalystスイッチは複数のVTY回線（VTYポート）を持っており、0から始まる連番でライン番号が付けられています。\n同時に5つのリモート管理接続を許可する場合、5個のVTYポートに対する設定が必要です。line vty 0 4 コマンドでは、合計5個（0〜4）のVTYポートを設定するためのラインコンフィギュレーションモードに移行できます（B）。no login コマンドを設定すると認証機能は無効になり（password cisco の設定は使用されない）、Telnet接続する際にパスワード要求なしでログインできます（E）。同時4接続（A）は誤りです。no login でもTelnet自体は可能です（C誤り）。平文だからTelnet不可というのも誤りです（D）。",
    "4": "Ciscoルータではデフォルトで5つのVTYポート（0〜4）に login コマンドが設定されていますが、パスワードは設定されていません。そのため、Telnetサーバ側（RT1）であらかじめVTYパスワードを設定しておく必要があります。パスワード未設定のままTelnet接続すると「Password required, but none set」と表示され接続が切断されます。したがって選択肢Eが正解です。Telnet要求がRT1まで届いていることから、SW1の管理用インターフェイスは設定済みでRT1のFa0ともIP通信できています（B誤り）。デフォルトゲートウェイ設定（A）やRT1のFa0設定（C、D）は、この症状の解決にはなりません。",
    "5": "ユーザEXECモードから enable コマンドで特権EXECモードへ移るときに必要なパスワードを特権モードパスワードといいます。設定コマンドは次の2種類です。\n・イネーブルパスワード（暗号化なし）: (config)#enable password <password>\n・イネーブルシークレットパスワード（暗号化あり）: (config)#enable secret <password>\nenable secret で設定したパスワードは show running-config で暗号化されて表示され、enable password は平文で表示されます。両方設定されている場合は enable secret が優先されます。設問ではシークレット側が「ccna」のため、必要なパスワードは ccna（B）です。cisco（A）は使えません。",
    "6": "イネーブルシークレットパスワード以外のパスワードは、デフォルトでは暗号化されません。show running-config や show startup-config を実行すると平文で表示されます。コンフィギュレーションファイルに表示される平文パスワードをすべて暗号化するには、グローバルコンフィギュレーションモードで service password-encryption コマンドを使います（D）。Bは設定モードが誤り、CとEは不正なコマンドです。Aの enable secret は特権モードパスワード自体を暗号化するだけで、その他の平文パスワード全般を暗号化するコマンドではありません。",
    "7": "service password-encryption コマンドは、すでに設定されている平文パスワードと、これから設定するすべてのパスワードを暗号化します（E）。enable password のほか、VTYやコンソールに設定したパスワードも対象です（A、Bは「のみ」なので誤り）。no service password-encryption を実行すると、すでに暗号化済みのパスワードはそのまま残り、新規パスワードは暗号化されません。デフォルトは no service password-encryption です。実行後の新規のみ（C）や enable secret 削除（D）ではありません。なお service password-encryption はヴィジュネル暗号、enable secret はMD5（一方向）です。",
    "8": "Cisco IOSスイッチでSSHを動作させる前提条件は次のとおりです。\n・k9（crypto）IOSイメージが動作していること。SSHによる暗号化を使うにはSSH対応IOSが必要で、ファイル名に「k9」が含まれます（E）。例: C3750E-UNIVERSALK9-M\n・ホスト名とドメイン名が設定されていること。SSHの暗号鍵はホスト名とドメイン名をもとに生成され、hostname と ip domain-name で設定します（A）。\nその他の選択肢はSSHの動作要件ではありません。",
    "9": "SSH通信では暗号鍵としてRSA（Rivest-Shamir-Adleman暗号方式）が使われます。RSA鍵はCiscoデバイスに設定されたホスト名とドメイン名をもとに生成されるため、ドメイン名の設定が必要です（C）。その他の選択肢はRSA鍵生成に必須ではありません。",
    "10": "transport input ssh コマンドを設定すると、VTY（仮想端末）へ管理接続するときのプロトコルにSSHだけを許可します（C）。このときTelnetを使った管理接続はできなくなります（B誤り）。TelnetとSSHを許可する場合は transport input telnet ssh のように設定します。デフォルトでは transport input all が設定されており、TelnetやSSHなどすべてが許可されます。設問では transport input ssh を設定したRT1への管理接続をSSHのみに制限しています（D誤り）。line vty 0 4 は同時に最大5つのリモート管理接続を可能にします（A誤り）。",
    "11": "コンソールやVTYから管理アクセスする際、ユーザ名とパスワードによる認証を設定できます。ユーザアカウントをコンフィギュレーションファイルに保存し、ルータ自身が認証する方式をローカル認証といいます。\nユーザアカウント作成: (config)#username <username> password <password> または secret\nローカル認証有効化: (config-line)#login local\nusername password コマンドは running-config に平文で表示されるため脆弱です（B）。login local が有効なときはラインの password コマンド（cisco）は使用されません（C）。login local のためユーザ名は要求されます（E誤り）。特権EXECパスワードは enable password で設定されており、service password-encryption がないため暗号化されていません（D誤り）。line vty 0 4 により同時接続は最大5つ可能なので、「最大4つ」とするAは誤りです。",
    "12": "CiscoルータをSSHサーバとして設定するには、次が必要です。ドメイン名（ip domain-name）、RSA鍵生成（crypto key generate rsa）、SSHバージョン（ip ssh version 2）、ユーザアカウント、login local、transport input ssh などです。要件を満たす正しい設定はDです。Aは transport input ssh が欠如、BはTelnetとSSHを許可、Cはローカル認証が有効になっていません。",
    "13": "設問の設定コマンドの1行目から6行目までは、AAA機能を有効にし、VTYにリモートログインする際の認証方法とパスワードを指定しています（AAAについては解答27を参照）。設問では特権モードに移るときのパスワードが問われています。特権モード用にはイネーブルパスワードとイネーブルシークレットがあり、両方設定されている場合はイネーブルシークレットが優先されます。設問ではイネーブルシークレットとして「test1234!」が設定されているため、選択肢Cが正解です。",
    "14": "Ciscoデバイスは特権レベルを使って、ログインする管理者に対して使用可能なコマンドを制限できます。特権レベルは0から15までの16段階で、数値が大きいほど強い権限です。デフォルトではレベル0（disable/enable/exit/help/logoutなど、プロンプトRouter>）、レベル1（ユーザレベル、Router>）、レベル15（管理者レベルすべて、Router#）があります。通常はレベル1のユーザEXECから始まり、enable でレベル15へ移ります。コンソールやVTYのラインコンフィギュレーションモードで privilege level コマンドを使うと、ログイン時の特権レベルをあらかじめ設定できます。Telnet接続時に特権レベル15でログインするには line vty 0 4 で privilege level 15 を設定します（D）。選択肢Bはレベルを指定しながらイネーブルシークレットを設定するときのコマンドで、ほかは不正なコマンドです。",
    "15": "VTYアクセス制御は、ACLステートメントを使ってVTYにアクセスできるホストを制限するセキュリティ機能です。拡張ACLによるパケットフィルタリングでもTelnetやSSHを制御できますが、その場合はすべての物理インターフェイスにACLを適用しなければなりません。Telnet/SSHクライアントはVTYに接続されるため、VTYに対してだけACLを適用すれば負荷を抑えて簡単に管理アクセスホストを制限できます（E）。手順は①標準ACLの作成、②VTYに対してACLを適用です。条件文に送信元IPを指定すれば足りるため、ラインコンフィギュレーションモードで access-class を使い標準ACLを適用します（D）。access-class の最後には in または out を指定します。in はルータのVTYへのTelnet/SSHを制限し、out はルータから他機器へのセッションを制限します。インターフェイスモードで access-class（B）やアウトバウンドのみ（C）は誤りです。",
    "16": "IOSは、セッションが一定時間アイドルのままだと自動的に切断します。特権EXECのまま離席した場合の不正アクセス防止のためです。デフォルトのタイムアウトは10分です（B）。変更には exec-timeout コマンドを使います。(config-line)#exec-timeout <minutes> [<seconds>]。exec-timeout 0 でタイムアウトなしになります。デフォルト値のときは show running-config にコマンドが表示されません。設問の出力では line con 0 に exec-timeout がないため、デフォルトの10分です。",
    "17": "ルータに管理接続する際にターミナル画面に表示されるテキストをバナーメッセージといいます。ログイン時に表示することでセキュリティポリシーや利用ポリシーを強化できます。Cisco IOSがサポートする代表例が motd バナー（Message of The Day）です。設定は (config)#banner motd <delimiter> <message> <delimiter> です。区切り文字でメッセージの始まりと終わりを示します（D）。選択肢Aはラインコンフィギュレーションモードのため誤り、B・C・Eは不正なコマンドです。バナー作成時に使った区切り文字は、コンフィギュレーションファイルでは自動的に「^C」に置き換えられて格納されます。",
    "18": "スイッチのポートはデフォルトですべて有効です。未使用ポートが有効のままだと不正侵入のおそれがあるため、次の設定が推奨されます。\n・ポートの無効化: 未使用ポートに shutdown を設定する（E）\n・使われていないVLANへ追加: 社内で使われていないVLANを用意し、未使用ポートをそのVLANに割り当て明示的にアクセスポートにする。設問ではVLAN99が使われていないVLANという想定です（C）\nCDP（A）は隣接Ciscoデバイス検出用、EtherChannel（D）は複数ポートの論理チャネル化で、未使用ポート保護の推奨設定ではありません。トランク化（B）も適切ではありません。",
    "19": "ポートセキュリティはスイッチでサポートするレイヤ2のセキュリティ機能です。あらかじめ許可しているMACアドレスからのフレームを転送し、それ以外のMACアドレスからのフレームをブロックすることで、アクセス権限のない不正なホストがLANに接続するのを防ぎます（B）。不正Telnet防止や管理IF不正アクセス防止、L2ブロードキャスト制限そのものが主目的ではありません。",
    "20": "ポートセキュリティによって、スイッチポートFa0/1にサーバのMACアドレスをセキュアMACアドレスとして登録します。これによってFa0/1に接続できるのは特定のサーバだけに制限できます（B）。IPのみ許可や専用コネクタ、スイッチMACとサーバIPの関連付けでは、この目的を果たせません。",
    "21": "ポートセキュリティを有効にしたポート（セキュアポート）で許可されたMACアドレスをセキュアMACアドレスといいます。タイプは次のとおりです。\n・スタティック: 手動登録し、MACアドレステーブルとrunning-configに保存\n・ダイナミック: フレーム受信で動的にMACアドレステーブルのみへ保存（再起動で消去）\n・スティッキー: フレーム受信で動的にMACアドレステーブルとrunning-configへ保存\nスティッキーラーニングにより、動的に学習したMACをスティッキーセキュアMACへ変換してrunning-configに保存できます（C）。",
    "22": "ポートセキュリティは、許可されていない送信元MACアドレスのフレームを違反フレームとして扱います。許可した最大数を超えて未登録の送信元MACを持つフレームを受信するとセキュリティ違反と判断します。違反モードは次のとおりです。\n・protect: 違反フレーム破棄のみ\n・restrict: 破棄＋SNMPトラップ/Syslog＋違反カウンタ増加\n・shutdown: 破棄＋SNMPトラップ/Syslog＋カウンタ増加＋ポートシャットダウン（err-disabled）\nデフォルトはshutdownです。違反時にerr-disable・SNMPトラップ・カウンタ増加をすべて行うのはshutdown（D）です。",
    "23": "ポートセキュリティ設定の作業は次のとおりです。①アクセスポートに設定（F）②ポートセキュリティの有効化（D）③許可するMACアドレスの最大数の設定（オプション）④許可するMACアドレスの設定（A）⑤違反時のアクションの設定（オプション）。ポートセキュリティは静的アクセスポートで有効化できるため、固定のアクセスポート設定が必要です（F）。動的登録はしばらく未使用だと消去され、その間に不正ホストのMACが登録されるおそれがあります（B誤り）。有効化時のデフォルト最大MAC数は1で、サーバ1台のみ許可なら最大数の明示設定は不要です（Cは必須ではない）。トランク（E）は設問の推奨手順ではありません。",
    "24": "設問では次のようにポートセキュリティを設定しています。\n(config)#interface fastethernet 0/5\n(config-if)#switchport mode access\n(config-if)#switchport port-security\n(config-if)#switchport port-security mac-address sticky\nswitchport port-security mac-address sticky は、動的に学習したMACアドレスをスティッキーセキュアMACアドレスに変換しrunning-configへ保存します（B）。startup-configやVLANデータベースには保存されません（A、C誤り）。再起動後も保持するには copy running-config startup-config が必要です。静的に手動保存するには switchport port-security mac-address <mac-address> が必要で、D・Eは誤りです。",
    "25": "ポートセキュリティの設定を確認できるコマンドは次のとおりです。\n・show port-security\n・show port-security interface [<interface-id>]（D）\n・show port-security address\n・show running-config（E）\nshow port-security はセキュアポートの状態を表示し、interface を付けると詳細を表示します。show running-config でも適用設定を確認できます。その他の選択肢は不正なコマンドです。",
    "26": "多要素認証とは、PCやサーバ、ネットワーク機器などへログインする際に2つ以上の要素を組み合わせる認証です。単一要素よりセキュリティ強度が高まります。要素は次の3種類です。\n・知識要素: ユーザのみが知る情報（ID、パスワード、PIN、秘密の質問など）\n・所持要素: ユーザのみが持つ物（ICカード、ワンタイムパスワード、ハードウェアトークン、デジタル署名など）\n・生体要素: 身体的特徴（顔、指紋、網膜、声など）\n選択肢Cはユーザ名／パスワード（知識）とモバイル認証アプリ（所持）の組み合わせで多要素です。Aはいずれも知識要素、Bは所持要素のみ、DのPINと電話番号も知識要素に分類されるため多要素ではありません。",
    "27": "AAA（トリプルエー）とは Authentication（認証）、Authorization（認可）、Accounting（アカウンティング）の頭文字をつなげたもので、これら3つのセキュリティ機能を提供する仕組みです。\n・認証: ユーザの識別。ユーザIDに対するパスワードやデジタル証明書などを確認する（Dの説明に相当し、Aの「権限測定」は誤り）\n・認可: 認証済みユーザに提供するネットワークサービスの制限（Aの説明に相当し、Dの「ユーザID確認」は認証側）\n・アカウンティング: 課金、監査、監視。コマンド入力や接続時間などをタイムスタンプ付きで記録（B）\nAAAによりユーザ認証データベースを一元管理でき、各機器への分散設定は必須ではありません（E誤り）。通常TACACS+、RADIUS、Kerberosなどのセキュリティプロトコルでサーバ経由の問い合わせを行います（C）。",
    "28": "シスコ機器に対してAAAを実装する場合、次のコマンドを使用して最初にAAAを有効にする必要があります。\n構文（AAAの有効化）: (config)#aaa new-model\nしたがって選択肢Bが正解です。aaa enable やその他の類似コマンドは不正なコマンドであり、AAAの有効化には使えません。AAAを有効化したあとに認証・認可・アカウンティングの各設定を進めます。",
    "29": "RADIUSとTACACS+は、AAA（認証・認可・アカウンティング）のセキュリティ機能を提供するプロトコルです。主な違いは次のとおりです。\n・規格: RADIUSはIETF標準、TACACS+はシスコ独自（B）\n・プロトコル: RADIUSはUDP、TACACS+はTCP（C）\n・暗号化: RADIUSはパスワードのみ、TACACS+はパケット全体\n・AAA: RADIUSは認証と認可を統合、TACACS+は各機能を独立\nRADIUSもアカウンティング（利用状況の記録）をサポートするためDは誤りです。RADIUSが全体暗号化というEも誤りです。",
    "30": "SPAN（Switched Port Analyzer）は、ネットワークトラフィックをコピーして1つ以上の監視ポートに転送するミラーリング機能です。CatalystスイッチのSPANは、スイッチポートやVLANで送受信されるトラフィックを宛先SPANポートへコピーして転送します（E）。トポロジを変えずにスニファ（監視端末）接続ポートへ転送して監視できます。ネットワーク監視やトラブルシューティングに使われます。IP機器の一元監視（SNMP）、アクティブモニタ（IP SLA）、L2ループ回避（STP）、NTP同期はSPANの説明ではありません。",
    "31": "スイッチのポート数が足りなくなると追加を考えますが、機器ごとの設定や冗長化設定が必要で導入・管理に手間がかかります。スイッチスタックは、複数台のスイッチを仮想的に1台として扱う技術です。個々のスイッチはインテリジェントに結合され、論理的に1つのスイッチングユニットを構成します。スタックのパフォーマンスに影響を与えることなく稼働中のスタックへスイッチを追加・取り外しできるため、追加が容易で高いポート密度を提供します（E）。その他の選択肢はスイッチスタックのメリットとしては適切ではありません。",
    "32": "スイッチのスタック構成をシスコではStackWiseと呼びます。Cisco StackWiseの特徴は次のとおりです。\n・複数の物理スイッチを1つの論理スイッチユニットに追加する方法を提供\n・スイッチは特殊なスタックケーブルで接続する（E。イーサネットケーブルではないためA誤り）\n・マスタースイッチが1つ選択される（セカンダリマスター各1というDは誤り）\n・スタックに対して管理IPアドレスを1つだけ割り当てる\n・スタックへ追加するスイッチの事前設定は不要（C）\nスタックケーブル内で破損が検出されると、トラフィックは残りのパスへ移され通信を継続できます（Bの「通信不可」は誤り）。",
    "33": "DHCPメッセージを検証するレイヤ2のセキュリティ機能はDHCPスヌーピングです（D）。スイッチでDHCPスヌーピングを有効にすると、DHCPスヌーピングバインディングデータベースを構築し、信頼できないポートに関する情報を格納します（Bは機能名ではなくデータベース側の概念）。信頼できないポートで着信したパケットの送信元MACとデータベース内のMACを比較し、転送／破棄を決定します。DHCPスプーフィングは不正端末がDHCPサーバやクライアントになりすます攻撃です（C）。DAIはネットワーク上のARPパケットを検査してman-in-the-middle攻撃から保護する機能です（A）。",
    "34": "DHCPスヌーピングはDHCPメッセージを検出するレイヤ2のセキュリティ機能です。スイッチで着信するDHCP要求と応答をトラックすることで、DHCPサーバへのDoS攻撃やDHCPサーバのなりすましを防ぎます（B。要求のみ／応答のみのA・Cは誤り）。有効なスイッチでは、サーバルーム側など正規DHCPサーバからの応答を受け付けるポートを「信頼できるポート（trusted）」、クライアント側を「信頼できないポート（untrusted）」と定義します。信頼できないポートではDHCP要求のレートを制限し、DHCPサーバへのDoS攻撃を防ぎます（D）。また信頼できないポートではDHCP応答を破棄することで不正DHCPサーバのなりすましを防ぎます。Eの「DHCP要求を受信しないことで防ぐ」という説明は正しくありません。",
    "35": "DAI（Dynamic ARP Inspection）はネットワーク上のARPパケットを検査するセキュリティ機能です。正当でないIPアドレスとMACアドレスの組み合わせを持つARPパケットを傍受して破棄し、man-in-the-middle攻撃からネットワークを保護します（A）。DHCPトランザクションによるIP／MACのバインディングを検証し、DHCPスヌーピングと同様に信頼できる／できないポートを定義し、DHCPスヌーピングバインディングデータベースを使用します（B）。信頼できないポートで受信したARPはデータベースと照合し、正当なARP応答だけを転送します。クライアントポートからのARP要求のレート制限も可能です（E）。DHCPパケットから直接IPとポート番号のバインディングを使う（C）、信頼できないIFで偽装ARP応答を転送する（D）、不一致ARPをフラッディングする（F）は誤りです。",
    "36": "DAIの有効化は (config)#ip arp inspection vlan <vlan-id> です。指定VLANに所属するポートはデフォルトで「信頼できないポート」になります。信頼できるポートにするには (config-if)#ip arp inspection trust を明示的に実行する必要があります。DAIでは事前にDHCPスヌーピングの設定が必要です。設問では1行目でVLAN10に対してDAIを有効にし、FastEthernet0/1をVLAN10に所属させていますが、明示的に信頼できるポートへ設定していないため、デフォルトで信頼できないポートとして動作します（C）。administratively down（A）やshutdown（E）にはなりません。ARP ACL未設定でもDAIは有効にできるためBは誤りです。信頼できる状態（D）でもありません。",
    "37": "設問では設定の1行目でVLAN10からVLAN20に対してDAIを有効にし、4行目でFastEthernet0/1をVLAN10に所属させています。FastEthernet0/1は明示的に信頼できるポートに設定されていないため、デフォルトで信頼できないポートとして動作します。信頼できないポートでは、受信したARPパケットに含まれるIPアドレスとMACアドレスの組み合わせが正しいかを検査し、正しくない場合はARPパケットを破棄します（A）。判断にはDHCPスヌーピングバインディングデータベースを参照します。DHCPパケットのみを転送したり、すべてのパケットを破棄したりすることはありません（C、D）。すべてのARPを無条件破棄するわけでもありません（B）。",
}

CHAPTER_TITLE = "ネットワークデバイスのセキュリティ機能"
CHAPTER_TOPICS = [
    "パスワードとリモートアクセス",
    "SSHとVTY",
    "ポートセキュリティ",
    "AAA/DAI/DHCPスヌーピング",
]

# Figures: answer-side diagrams/tables/CLI that aid explanation
QUESTION_IMAGE_IDS = [2, 4]
ANS_IMAGE_IDS = [15, 17, 20, 22, 23, 25, 26, 29, 30, 32, 34, 35]

QUESTION_CROPS = {
    "16-2": {
        "page": "312",
        "box": [520, 780, 1240, 1120],
        "box2": [1320, 40, 2020, 260],
        "file": "images/figures/ch16_q02.png",
        "note": "Q2 show running-config stitch: L bottom + R top (line con 0 without login)",
        "source": "book_images/312.png",
    },
    "16-4": {
        "page": "313",
        "box": [620, 250, 1150, 520],
        "file": "images/figures/ch16_q04.png",
        "note": "Q4 topology SW1-RT1 + Password required but none set",
        "source": "book_images/313.png",
    },
}

ANS_CROPS = {
    "16-15-ans": {
        "page": "324",
        "box": [1320, 390, 2000, 680],
        "file": "images/figures/ch16_q15_ans.png",
        "note": "【ACLによるVTYアクセス制御】 all-IF vs VTY-only",
        "source": "book_images/324.png",
    },
    "16-17-ans": {
        "page": "325",
        "box": [1320, 220, 2000, 920],
        "file": "images/figures/ch16_q17_ans.png",
        "note": "【バナーメッセージの設定と確認例】 motd CLI",
        "source": "book_images/325.png",
    },
    "16-20-ans": {
        "page": "326",
        "box": [1320, 230, 2000, 460],
        "file": "images/figures/ch16_q20_ans.png",
        "note": "【ポートセキュリティ】 authorized vs rogue host",
        "source": "book_images/326.png",
    },
    "16-22-ans": {
        "page": "327",
        "box": [520, 250, 1240, 500],
        "file": "images/figures/ch16_q22_ans.png",
        "note": "【違反モードの種類と対処法】 protect/restrict/shutdown",
        "source": "book_images/327.png",
    },
    "16-23-ans": {
        "page": "327",
        "box": [1320, 130, 2000, 570],
        "file": "images/figures/ch16_q23_ans.png",
        "note": "【ポートセキュリティの設定手順】 Catalyst + steps",
        "source": "book_images/327.png",
    },
    "16-25-ans": {
        "page": "328",
        "box": [1310, 90, 2020, 1010],
        "file": "images/figures/ch16_q25_ans.png",
        "note": "show port-security / interface output examples",
        "source": "book_images/328.png",
    },
    "16-26-ans": {
        "page": "329",
        "box": [1320, 415, 2000, 675],
        "file": "images/figures/ch16_q26_ans.png",
        "note": "【多要素認証】 knowledge/possession/biometric",
        "source": "book_images/329.png",
    },
    "16-29-ans": {
        "page": "330",
        "box": [1320, 400, 2000, 600],
        "file": "images/figures/ch16_q29_ans.png",
        "note": "【RADIUSとTACACS+の違い】 comparison table",
        "source": "book_images/330.png",
    },
    "16-30-ans": {
        "page": "331",
        "box": [520, 60, 1240, 340],
        "file": "images/figures/ch16_q30_ans.png",
        "note": "【SPAN】 source/destination ports + sniffer",
        "source": "book_images/331.png",
    },
    "16-32-ans": {
        "page": "331",
        "box": [1320, 400, 2000, 720],
        "file": "images/figures/ch16_q32_ans.png",
        "note": "【Cisco StackWiseテクノロジーのスタック構成】",
        "source": "book_images/331.png",
    },
    "16-34-ans": {
        "page": "332",
        "box": [1320, 410, 2000, 800],
        "file": "images/figures/ch16_q34_ans.png",
        "note": "【DHCPスヌーピング】 trusted/untrusted + rogue offer drop",
        "source": "book_images/332.png",
    },
    "16-35-ans": {
        "page": "333",
        "box": [520, 740, 1240, 1095],
        "file": "images/figures/ch16_q35_ans.png",
        "note": "【DAI】 spoofed ARP discard on untrusted",
        "source": "book_images/333.png",
    },
}


def _base_questions() -> list[dict]:
    """Build curated question list from existing JSON + book fixes."""
    ch = json.loads((ROOT / "data" / "chapter16.json").read_text(encoding="utf-8"))
    fixes = {
        1: {
            "question": "ルータのコンソールポートにPCを接続してログインする際に、パスワード「cisco」の入力が必要になるよう設定したい。正しいコマンドは次のどれですか。",
            "choices": {
                "A": "(config)#line console 1\n(config-line)#login password cisco",
                "B": "(config)#console 0\n(config-line)#password cisco\n(config-line)#login",
                "C": "(config)#line console 1\n(config-line)#password cisco\n(config-line)#login",
                "D": "(config)#line console 0\n(config-line)#password cisco\n(config-line)#login",
            },
        },
        2: {
            "question": "ある管理者はルータにコンソールパスワードを設定し、いったんログアウトしました。しかし、再びコンソールポートから管理アクセスを試みてもパスワード要求はありません。次の出力を参照し、原因と考えられるものを選択してください。",
            "choices": {
                "A": "loginコマンドが不足している",
                "B": "設定したパスワードを反映するためにルータの再起動が必要",
                "C": "passwordコマンドの設定が誤っている",
                "D": "特権EXECモードのパスワードが不足している",
                "E": "パスワードが暗号化されていない",
            },
        },
        3: {
            "question": "RT1に対して次のコマンドを実行しました。このときの動作の説明として正しいものを選択してください。（2つ選択）\nRT1(config)#line vty 0 4\nRT1(config-line)#password cisco\nRT1(config-line)#no login",
            "choices": {
                "A": "同時に4つのリモート管理接続が可能になる",
                "B": "同時に5つのリモート管理接続が可能になる",
                "C": "no loginコマンドを設定しているため、RT1へのTelnet接続はできない",
                "D": "パスワードが暗号化されていないため、RT1へのTelnet接続はできない",
                "E": "RT1へのTelnet接続時にパスワードは要求されない",
            },
        },
        4: {
            "question": "図のようなネットワークにおいて、管理者AはSW1のコンソールポートから管理アクセスしています。このとき、RT1にリモートから管理アクセスするために telnet 172.16.1.254 コマンドを実行しましたが、図に示したようなメッセージが表示されてログインできませんでした。この問題を解決するための設定は次のどれですか。",
            "choices": {
                "A": "SW1(config)#ip default-gateway 172.16.1.254",
                "B": "SW1(config)#interface vlan 1\nSW1(config-if)#ip address 172.16.1.1 255.255.255.0\nSW1(config-if)#no shutdown",
                "C": "RT1(config)#interface fastethernet 0\nRT1(config-if)#no shutdown",
                "D": "RT1(config)#interface fastethernet 0\nRT1(config-if)#ip address 172.16.1.254 255.255.255.0",
                "E": "RT1(config)#line vty 0 4\nRT1(config-line)#password cisco",
            },
        },
        5: {
            "question": "あるルータに次のコマンドを実行したとき、次回から特権EXECモードに移行するために必要となるパスワードを選択してください。\nRouter(config)#enable password cisco\nRouter(config)#enable secret ccna",
            "choices": {
                "A": "cisco",
                "B": "ccna",
                "C": "ciscoまたはccnaのどちらか",
                "D": "ciscoとccnaの両方",
            },
        },
        6: {
            "question": "show running-configコマンドで表示されるプレーンテキストのパスワードを暗号化するコマンドは次のどれですか。",
            "choices": {
                "A": "(config)#enable secret",
                "B": "(config)#line console 0\n(config-line)#service password-encryption",
                "C": "(config)#line console 0\n(config-line)#password encryption",
                "D": "(config)#service password-encryption",
                "E": "(config)#plane password-encryption",
            },
        },
        7: {
            "question": "service password-encryptionを設定したときの効果として正しいものを選択してください。",
            "choices": {
                "A": "enable passwordで設定したパスワードのみが暗号化される",
                "B": "enable secretで設定したパスワードのみが暗号化される",
                "C": "コマンド実行後に新規設定したパスワードのみが暗号化される",
                "D": "enable secretで設定したパスワードが削除される",
                "E": "すでに設定されているパスワードと今後設定するパスワードが暗号化される",
            },
        },
        8: {
            "question": "Cisco IOSスイッチでSSHを動作させる前提条件は次のどれですか。（2つ選択）",
            "choices": {
                "A": "ip domain-nameが設定されている",
                "B": "ip routingが有効である",
                "C": "コンソールパスワードが設定されている",
                "D": "Telnetが無効になっている",
                "E": "k9（crypto）IOSイメージが動作している",
            },
        },
        9: {
            "question": "SSH用のRSAキーを生成するために必要な設定は次のどれですか。",
            "choices": {
                "A": "ユーザアカウント",
                "B": "SSHバージョン",
                "C": "ドメイン名",
                "D": "enable secret",
            },
        },
        10: {
            "question": "あるルータのVTY（仮想端末）に以下のコマンドを追加設定しました。この設定の説明として正しいものを選択してください。\nRT1(config)#line vty 0 4\nRT1(config-line)#transport input ssh",
            "choices": {
                "A": "同時に最大4つのリモート管理接続が可能である",
                "B": "VTY回線を介してリモートから管理接続するためにTelnetとSSHが許可される",
                "C": "VTY回線を介してリモートから管理接続するためにSSHのみが許可される",
                "D": "RT1から発信する管理接続はSSHのみが許可される",
            },
        },
        11: {
            "question": "RouterAに対して次のコマンドを設定したときの動作として正しいものを選択してください。（2つ選択）\nRouterA(config)#enable password icnd1\nRouterA(config)#username admin1 password ccna\nRouterA(config)#line vty 0 4\nRouterA(config-line)#password cisco\nRouterA(config-line)#login local",
            "choices": {
                "A": "RouterAに対して同時に最大4つのリモート管理接続が可能である",
                "B": "ユーザ名とパスワードが脆弱である",
                "C": "RouterAへのTelnet接続時にパスワードciscoは使用されない",
                "D": "特権EXECモードのパスワードは暗号化されている",
                "E": "RouterAへのTelnet接続時にユーザ名は要求されない",
            },
        },
        12: {
            "question": "あるルータに対してSSHでリモートアクセスする必要があります。次の要件を満たす、適切なSSHの設定を選択してください。\n・ホスト名: RT1\n・ドメイン名: example.com\n・SSHバージョン: 2\n・SSH接続のみ許可する\n・認証方式: ローカル認証（ユーザ名: test、パスワード: cisco）",
            "choices": {
                "A": "Router(config)#hostname RT1\nRT1(config)#ip domain-name example.com\nRT1(config)#crypto key generate rsa\nRT1(config)#ip ssh version 2\nRT1(config)#username test password cisco\nRT1(config)#line vty 0 4\nRT1(config-line)#login local",
                "B": "Router(config)#hostname RT1\nRT1(config)#ip domain-name example.com\nRT1(config)#crypto key generate rsa\nRT1(config)#ip ssh version 2\nRT1(config)#username test secret cisco\nRT1(config)#line vty 0 4\nRT1(config-line)#transport input telnet ssh\nRT1(config-line)#login local",
                "C": "Router(config)#hostname RT1\nRT1(config)#ip domain-name example.com\nRT1(config)#crypto key generate rsa\nRT1(config)#ip ssh version 2\nRT1(config)#username test password cisco\nRT1(config)#line vty 0 4\nRT1(config-line)#transport input ssh\nRT1(config-line)#login",
                "D": "Router(config)#hostname RT1\nRT1(config)#ip domain-name example.com\nRT1(config)#crypto key generate rsa\nRT1(config)#ip ssh version 2\nRT1(config)#username test password cisco\nRT1(config)#line vty 0 4\nRT1(config-line)#transport input ssh\nRT1(config-line)#login local",
            },
        },
        13: {
            "question": "Ciscoルータが次のように設定されているとき、特権モード（イネーブル）に移行するためのパスワードは次のどれですか。\nRouter(config)#aaa new-model\nRouter(config)#aaa authentication login default local\nRouter(config)#line vty 0 4\nRouter(config-line)#login authentication default\nRouter(config-line)#exit\nRouter(config)#username cisco password admin123\nRouter(config)#enable password ccna123\nRouter(config)#enable secret test1234!",
            "choices": {
                "A": "admin123",
                "B": "ccna123",
                "C": "test1234!",
                "D": "パスワードは必要ない",
            },
        },
        14: {
            "question": "ルータにTelnet接続したとき、特権レベル15でログインできるようにするためのコマンドは次のどれですか。",
            "choices": {
                "A": "(config)#line vty 0 4\n(config-line)#privilege 15",
                "B": "(config)#enable secret level 15",
                "C": "(config)#line vty 0 4\n(config-line)#enable level 15",
                "D": "(config)#line vty 0 4\n(config-line)#privilege level 15",
                "E": "(config)#line vty 0 4\n(config-line)#exec privilege 15",
            },
        },
        15: {
            "question": "VTYアクセス制御の説明として正しいものは次のどれですか。（2つ選択）",
            "choices": {
                "A": "拡張アクセスリストを使用してVTY回線に対するTelnetアクセスを制御する",
                "B": "インターフェイスコンフィギュレーションモードでaccess-classコマンドを使用する",
                "C": "ルータ自身のVTY回線に対するアクセスを制御するには、アウトバウンドで適用する",
                "D": "ラインコンフィギュレーションモードで標準アクセスリストを適用する",
                "E": "この機能によってルータの負荷を軽減することができる",
            },
        },
        16: {
            "question": "次の出力を参照し、RT1へのコンソールポートの管理アクセスに対するタイムアウトの時間を選択してください。\nRT1#show running-config\n<output omitted>\nline con 0\n password 7 105D202A2538\n login\nline aux 0\nline vty 0 7\n password 7 096D6D2C3731\n login\n transport input all",
            "choices": {
                "A": "7分",
                "B": "10分",
                "C": "30分",
                "D": "60分",
                "E": "タイムアウトしない",
            },
        },
        17: {
            "question": "ルータへTelnet接続をする際、ログインプロンプトの前にメッセージを表示するコマンドは次のどれですか。",
            "choices": {
                "A": "(config-line)#banner motd 区切り文字 メッセージ 区切り文字",
                "B": "(config)#banner message \"メッセージ\"",
                "C": "(config-line)#login message メッセージ",
                "D": "(config)#banner motd 区切り文字 メッセージ 区切り文字",
                "E": "(config)#exec-message メッセージ",
            },
        },
        18: {
            "question": "スイッチのデフォルトVLANの未使用ポートを保護するためには、どのような設定をすればよいですか。適切な設定を選択してください。（2つ選択）",
            "choices": {
                "A": "CDP（Cisco Discovery Protocol）を有効にする",
                "B": "ポートをトランクポートにする",
                "C": "ポートをアクセスポートにして、VLAN99に所属させる",
                "D": "ポートにEtherChannelを設定する",
                "E": "ポートを管理的にシャットダウンする",
            },
        },
        19: {
            "question": "ネットワーク管理者がスイッチにポートセキュリティを設定する理由は次のどれですか。",
            "choices": {
                "A": "スイッチポートへの不正なTelnetアクセスを防ぐため",
                "B": "アクセス権限のないホストがLANに接続されるのを防ぐため",
                "C": "特定のスイッチポート上でレイヤ2のブロードキャスト数を制限するため",
                "D": "スイッチの管理インターフェイスへの不正アクセスをブロックするため",
            },
        },
        20: {
            "question": "スイッチポートFa0/1に特定のサーバだけを接続できるように制限したい。適切な方法は次のどれですか。",
            "choices": {
                "A": "サーバのIPアドレスのみを許可する",
                "B": "サーバのMACアドレスをセキュアMACアドレスとして設定する",
                "C": "専用のコネクタを使用する",
                "D": "スイッチのMACアドレスとサーバのIPアドレスを関連付ける",
            },
        },
        21: {
            "question": "ポートセキュリティで学習したMACアドレスをrunning-configに動的に保存する方法は次のどれですか。",
            "choices": {
                "A": "ポートをトランク化する",
                "B": "MACアドレッシングのエージングを無効にする",
                "C": "スティッキーラーニングを有効にする",
                "D": "ダイナミックアクセスポートにする",
            },
        },
        22: {
            "question": "セキュリティ違反発生時に、ポートをerr-disable状態にし、SNMPトラップを送信し、違反カウンタを増加させる違反モードは次のどれですか。",
            "choices": {
                "A": "protect",
                "B": "ignore",
                "C": "restrict",
                "D": "shutdown",
                "E": "disable",
            },
        },
        23: {
            "question": "サーバが接続されているスイッチポートへの不正なホストの接続を防ぐために必要な作業は次のどれですか。（3つ選択）",
            "choices": {
                "A": "許可するMACアドレスを静的に登録する",
                "B": "許可するMACアドレスを動的に登録する",
                "C": "許可するMACアドレスの最大数を設定する",
                "D": "ポートセキュリティを有効にする",
                "E": "ポートをトランクポートにする",
                "F": "ポートをアクセスポートにする",
            },
        },
        24: {
            "question": "スイッチに次のようにポートセキュリティを設定しています。動的に学習したMACアドレスの保存先として正しいものは次のどれですか。\n(config)#interface fastethernet 0/5\n(config-if)#switchport mode access\n(config-if)#switchport port-security\n(config-if)#switchport port-security mac-address sticky",
            "choices": {
                "A": "startup-config",
                "B": "running-config",
                "C": "VLANデータベース",
                "D": "静的MACアドレスはstartup-configに保存される",
                "E": "静的MACアドレスはrunning-configに保存される",
            },
        },
        25: {
            "question": "Fa0/3ポートのポートセキュリティ設定を確認できるコマンドは次のどれですか。（2つ選択）",
            "choices": {
                "A": "show switchport port-security interface fa0/3",
                "B": "show startup-config",
                "C": "show switchport interface fa0/3",
                "D": "show port-security interface fa0/3",
                "E": "show running-config",
            },
        },
        26: {
            "question": "多要素認証の説明として正しいものは次のどれですか。",
            "choices": {
                "A": "ユーザ名とパスワードの入力後に、資格情報を再入力する",
                "B": "キーフォブとメールリンクを使用する",
                "C": "ユーザ名とパスワードに加えて、モバイル認証アプリを使用する",
                "D": "PINコードと電話番号を使用する",
            },
        },
        27: {
            "question": "AAAの説明として正しいものはどれですか。（2つ選択）",
            "choices": {
                "A": "認証とはユーザに対する権限を測定することである",
                "B": "アカウンティングとは課金、監査、監視することである",
                "C": "TACACS+やRADIUSなどのセキュリティプロトコルが使用される",
                "D": "認可とはユーザIDを確認することである",
                "E": "各ネットワーク機器でユーザ認証情報を分散管理する必要がある",
            },
        },
        28: {
            "question": "AAAを有効にするコマンドは次のどれですか。",
            "choices": {
                "A": "(config)#aaa enable",
                "B": "(config)#aaa new-model",
                "C": "(config-if)#aaa enable",
                "D": "(config-if)#aaa new-model",
            },
        },
        29: {
            "question": "RADIUSとTACACS+の説明として正しいものはどれですか。（2つ選択）",
            "choices": {
                "A": "TACACS+は認証と認可を統合している",
                "B": "TACACS+はシスコ独自のプロトコルである",
                "C": "TACACS+はTCP、RADIUSはUDPを使用する",
                "D": "RADIUSは利用状況を記録できない",
                "E": "RADIUSはパケット全体を暗号化する",
            },
        },
        30: {
            "question": "SPANの説明として適切なものは次のどれですか。",
            "choices": {
                "A": "IPネットワーク上の機器を一元的に監視する",
                "B": "シスコ機器間でアクティブなモニタリングを行う",
                "C": "レイヤ2ループを回避する",
                "D": "時刻情報を同期する",
                "E": "ポートやVLANのトラフィックをモニタポートへコピーする",
            },
        },
        31: {
            "question": "スイッチスタックのメリットとして正しいものは次のどれですか。",
            "choices": {
                "A": "セキュリティが強化され、ポート密度が向上する",
                "B": "高パフォーマンスなアプリケーションに適している",
                "C": "ホストの追加が簡素化される",
                "D": "リソースに影響を与えずに冗長化できる",
                "E": "スイッチの追加が容易で、高いポート密度を提供できる",
            },
        },
        32: {
            "question": "StackWiseの特徴として適切なものはどれですか。（2つ選択）",
            "choices": {
                "A": "スタックされるスイッチはイーサネットケーブルで接続する",
                "B": "スタックケーブルが破損すると、通信を継続することができない",
                "C": "スタックへ追加するスイッチに対して設定は不要である",
                "D": "マスタースイッチとセカンダリマスタースイッチがそれぞれ1つ選定される",
                "E": "スタックされるスイッチはスタックケーブルで接続する",
            },
        },
        33: {
            "question": "DHCPメッセージを検証するレイヤ2のセキュリティ機能を選択しなさい。",
            "choices": {
                "A": "DAI",
                "B": "DHCPバインディング",
                "C": "DHCPスプーフィング",
                "D": "DHCPスヌーピング",
            },
        },
        34: {
            "question": "DHCPスヌーピングの説明として正しいものはどれですか。（2つ選択）",
            "choices": {
                "A": "スイッチで着信するDHCP要求のみをトラックする",
                "B": "スイッチで着信するDHCP要求と応答をトラックする",
                "C": "スイッチで着信するDHCP応答のみをトラックする",
                "D": "信頼できないポートでは、DHCP要求のレートを制限し、DHCPサーバへのDoS攻撃を防ぐ",
                "E": "信頼できないポートでは、DHCP要求を受信しないことで、不正なDHCPサーバのなりすましを防ぐ",
            },
        },
        35: {
            "question": "DAIの説明として正しいものはどれですか。（3つ選択）",
            "choices": {
                "A": "man-in-the-middle攻撃からネットワークを保護する",
                "B": "DHCPスヌーピングバインディングデータベースを使用する",
                "C": "DHCPパケットから直接IPとポート番号のバインディングを利用する",
                "D": "信頼できないインターフェイスでは偽装ARP応答を転送する",
                "E": "クライアントポートからのARP要求のレートを制限する",
                "F": "バインディングデータベースのエントリに一致しないARPパケットはフラッディングする",
            },
        },
        36: {
            "question": "スイッチに次の設定をした場合、スイッチはどのような状態になりますか。正しいものを選択してください。\nip arp inspection vlan 10\ninterface fastethernet 0/1\n switchport mode access\n switchport access vlan 10",
            "choices": {
                "A": "ポートがほかのスイッチと接続されるまで、administratively down状態になる",
                "B": "ARP ACLが設定されていないので、DAIは無効になる",
                "C": "ポートは信頼できない状態になる",
                "D": "ポートは信頼できる状態になる",
                "E": "ポートはshutdown状態になる",
            },
        },
        37: {
            "question": "スイッチに次の設定をしました。FastEthernet 0/1ポートでパケットを受信した場合、スイッチが行う処理として正しいものを選択してください。\nip arp inspection vlan 10-20\ninterface fastethernet 0/1\n switchport mode access\n switchport access vlan 10",
            "choices": {
                "A": "MACアドレスとIPアドレスの組み合わせが正しくないARPパケットを破棄する",
                "B": "すべてのARPパケットを破棄する",
                "C": "DHCPパケットのみを転送する",
                "D": "パケットを受信したポートが信頼できないポートなので、すべてのパケットを破棄する",
            },
        },
    }

    questions = []
    for q in ch["questions"]:
        qid = q["id"]
        item = {
            k: v
            for k, v in q.items()
            if k not in ("explanation", "explanationImage", "image", "imageNote")
        }
        if qid in fixes:
            item.update(fixes[qid])
        item["answer"] = list(BOOK_ANSWERS[qid])
        item["selectCount"] = len(item["answer"])
        # preserve multi-select count from question text if higher
        if "（2つ選択）" in item["question"] or "(2つ選択)" in item["question"]:
            item["selectCount"] = 2
        if "（3つ選択）" in item["question"] or "(3つ選択)" in item["question"]:
            item["selectCount"] = 3
        questions.append(item)
    return questions


QUESTIONS: list[dict] = _base_questions()
