# 4-21 MQTTメッセージを発行(publish)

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



## MQTTライブラリを使ったPublish

単純なサンプルとして、一定周期でメッセージを発行する例を示します。メッセージのフォーマットは一般的にJSONが用いられます。

- 接続先ブローカ：broker.emqx.io
- ポート番号：1883
- TOPICS： handson/sensor/volume/<user_ID>     #   <user_id>  := 受講者ID（001-016) (上位0埋め3桁数字)
- message: {"value" : ＜value＞ }               # ＜value＞ := 0 - 100　(上位0埋めなし、任意の桁数)

1秒おきにMQTTブローカにメッセージを送信する例です。メッセージのデータ形式はJSONです
file : [src/4-21-f-MQTT-publish.py](src/4-21-f-MQTT-publish.py)
```
#
# file : 4-21-f-MQTT-publish.py
# MQTT Publish Sample
#   publish random value
# 
import time
import random
import json
from umqtt.simple import MQTTClient

# define MQTT Broker
BROKER = "broker.emqx.io"
PORT = 1883
TOPIC_BASE = "handson/sensor/volume/user"
MEMBER_ID = 1
CLIENT_ID = f'rpi_pico_{MEMBER_ID:03d}'
TOPIC = TOPIC_BASE + f"{MEMBER_ID:03d}"

def connect():
    print(f'Connected to MQTT Broker {BROKER}')
    client = MQTTClient(CLIENT_ID, BROKER, PORT)
    client.connect()
    return client

def reconnect():
    print(f'Failed to connect to MQTT broker {BROKER}, Reconnecting...')
    time.sleep(5)
    client.reconnect()

#
# setup
#
try:
    client = connect()
except OSError as e:
    reconnect()

#
# loop
#
while True:
   value = random.randint(1, 100)  # random number 1-100
   msg = json.dumps({"value": value})
   print('send message %s on topic %s' % (msg, TOPIC))
   client.publish(TOPIC, msg, qos=0)
   time.sleep(1)

#
# client.disconnect()
#  

#
# end of source
#
```
本当に送信できているのか？を確認するためのIoTダッシュボードのサンプルは以下です。PCのブラウザを使ってHTMLファイルをダウンロードしてブラウザで開いてください。

file : [src/mqtt_dashboard/dashboard.html](src/mqtt_dashboard/dashboard.html)<br>

上記HTMLファイルをブラウザで表示すると、JavaScriptが実行され、MQTT Clientとして動作します。トピックとして、handson/sensor/volume/user001  ～　handson/sensor/volume/user016をサブスクライブしています。<img src="assets/mqtt_dashboard.png" width=600><br>
補足：このコードはCopilotに依頼して生成したままです。(JS苦手なので生成AIに丸投げで自分では何も加工していません)<br>改めて読み直すと、Topicsの上位階層でサブスクライブした方が良いのではと思いました。


### 参考資料
- https://github.com/micropython/micropython-lib/tree/master/micropython/umqtt.simple

   
