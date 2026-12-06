# 4-21 MQTTメッセージを購読(subscribe)

## デザインパターン

|パターン名|構成図|特徴|
|--|--|--|
|パターン２：MQTT ブローカを介した情報発信と受信|<img src="assets/archi_type_03.png" width=500><br>(図の矢印はデータ(情報)が流れる方向を示しています)|・MQTT ブローカを介することで、遠隔地のメンバが参照可能<br>・MQTT Clientによるデータ表示<br>・JSによるデータビューア(手作り)<br>・マイコン側がMQTT Subscribeすることで遠隔からのメッセージを受信し、遠隔からマイコン配下のデバイスを制御可能|


|パターン名|構成図|特徴|
|--|--|--|
|パターン１：スタンドアロン型<br>マイコンとセンサ、表示装置のみ|<img src="assets/design_ptn_01.png" width=500><br>(図の矢印はデータ(情報)が流れる方向を示しています)|・ネットワーク接続なし、スタンドアロン動作<br>・出力結果を得るためマイコン装置まで行く<br>・表示が必要な場合キャラクタディスプレイやグラフィックディスプレイを接続<br>・測定データを長期保存したい場合、SDカードを外付けする|
|パターン２：マイコン・センサとPCが常時接続|<img src="assets/design_ptn_02.png" width=500><br>(図の矢印はデータ(情報)が流れる方向を示しています)|・PC上のターミナルコンソールやIDE、描画ツールを使ってマイコン内の情報を表示<br>・USB-Serial経由で測定データをPCで受信して保存<br>・PC上の分析ツール学習ツールを使ってデータを分析、学習|
|パターン３：MQTT ブローカを介した情報発信(Publish)|<img src="assets/design_ptn_03_pub.png" width=500><br>(図の矢印はデータ(情報)が流れる方向を示しています)|・MQTT ブローカを介することで、遠隔地のクライアントとメッセージ送受信可能<br>・MQTT Clientによるデータ表示<br>・JSによるデータビューア(手作り)|
|パターン３：MQTT ブローカを介した情報受信(Subscribe)|<img src="assets/design_ptn_03_sub.png" width=500><br>(図の矢印はデータ(情報)が流れる方向を示しています)|・MQTT ブローカを介することで、遠隔地のメンバとメッセージ送受信可能<br>・マイコン側がMQTT Subscribeすることで遠隔からのメッセージを受信し、遠隔からマイコン配下のデバイスを制御可能|
|パターン４：IoT プラットフォームによるデータ蓄積、演算、判断|<img src="assets/archi_type_04.png" width=500><br>(図の矢印はデータ(情報)が流れる方向を示しています)|・IoT プラットフォームを契約してデータ蓄積、一覧化、演算、判断が可能<br>・IoT プラットフォームによりアカウント管理可能|
|パターン５：インターネット上のWebService(WebAPI)と連携、サービスを利用して情報を取得する(HTTP GET)|<img src="assets/design_ptn_05_get.png" width=500>|・マイコン側がWebClientとなりインターネット上のWebAPIと接続<br>・WebAPIから情報を取得<br>・WebAPIを活用することでマイコンの機能を補完できる|
|パターン５：インターネット上のWebService(WebAPI)と連携、サービスを利用して情報を提供する(HTTP POST)|<img src="assets/design_ptn_05_post.png" width=500>|・マイコン側がWebClientとなりインターネット上のWebAPIと接続<br>・マイコン側からWebAPIに情報を送信<br>・WebAPIを活用することでマイコンの機能を補完できる|
|パターン６：Webサーバ機能を持つマイコン|<img src="assets/design_ptn_06.png" width=500><br>注：この図の矢印はネットワークの接続方向を示しています|・Webサーバによりブラウザから閲覧可能<br>・同一LAN内から複数メンバが出力結果参照可<br>・努力次第でグラフ化可能(手作り)<br>・努力次第でブラウザからマイコン配下の機器制御可能(手作り)|

## MQTTライブラリを使ったSubscribe

単純なサンプルとして、メッセージを購読する例を示します。メッセージのフォーマットは一般的にJSONが用いられます。

- 接続先ブローカ：broker.emqx.io
- ポート番号：1883
- TOPICS： handson/sensor/volume     #  
- message: {"value" : ＜value＞ }    # ＜value＞ := 0 - 100　(上位0埋めなし、任意の桁数)

MQTTブローカから不定期に送られてくるメッセージを受信する例です。メッセージのデータ形式はJSONです

file : [src/4-22-f-MQTT-subscribe.py](src/4-22-f-MQTT-subscribe.py)
```
#
# file : 4-22-f-MQTT-subscribe.py
# MQTT Publish Sample
#   subscribe some value
# 
import time
import json
from umqtt.simple import MQTTClient

# define MQTT Broker
BROKER = "broker.emqx.io"
PORT = 1883
TOPIC = "handson/sensor/volume/001"
MEMBER_ID = 1
CLIENT_ID = f'rpi_pico_{MEMBER_ID:03d}'

# define for call back when received message
def sub_cb(topic, msg):
    topic_str = topic.decode('utf-8', 'replace')   # convert: bytes -> str
    msg_json = json.loads(msg.decode('utf-8', 'replace'))  # convert : bytes- > str -> dic 
    print(topic_str, msg_json)

def connect():
    print(f'Connected to MQTT Broker {BROKER}')
    client = MQTTClient(CLIENT_ID, BROKER, PORT)
    client.set_callback(sub_cb)
    client.connect()
    client.subscribe(TOPIC)
    return client

def reconnect():
    print(f'Failed to connect to MQTT broker {BROKER}, Reconnecting...')
    time.sleep(5)
    client.reconnect()

# setup
try:
    client = connect()
except OSError as e:
    reconnect()

# loop
while True:
    client.check_msg()
    print('.',end='')
    time.sleep(1)

#
# clinet.disconnect()
#
   
#
# end of source
#
```
#### 補足説明
1. ワイルドカードを指定したトピック名
  - 上記のサンプルでは、Toipcsとして、`handson/sensor/volue/001` と設定していますので、ユーザ：００１が発行したメッセージしか受信できません。受講者全員のメッセージを購読したい場合は、以下のようなワイルドカードを指定することで、メンバ全員のメッセージが受信できます。#は、マルチレベルワイルドカードと呼ばれ、配下の階層をまとめて購読する場合に使用します。一階層だけのワイルドカード、+ もあります。 これはシングルレベルワイルドカードと呼ばれます。
```
TOPIC = "handson/sensor/volume/#"
```
2. メッセージ受信関数の使い分け
   - 上記サンプルでは、メッセージ受信したかを`check_msg()`関数により定期的に確認しています。`check_msg()`は定期的に呼び出す手間がかかりますが、関数はブロックされません。メッセージを確実に処理するのであれば、`wait_msg()`関数を使うこともできます。この関数はメッセージが届くまで処理がブロックされます。定期的に問い合わせする必要がありません。

### 参考資料
- https://github.com/micropython/micropython-lib/tree/master/micropython/umqtt.simple

