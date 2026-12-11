# 4-22 MQTTメッセージを購読(subscribe)

## デザインパターン：３

|パターン名|構成図|特徴|
|--|--|--|
|パターン３：MQTT ブローカを介した情報受信(Subscribe)|<img src="assets/design_ptn_03_sub.png" width=500><br>(図の矢印はデータ(情報)が流れる方向を示しています)|・MQTT ブローカを介することで、遠隔地のメンバとメッセージ送受信可能<br>・マイコン側がMQTT Subscribeすることで遠隔からのメッセージを受信し、遠隔からマイコン配下のデバイスを制御可能|

[パターン一覧](4-1-design-pattern.md#%EF%BC%96%E7%A8%AE%E9%A1%9E%E3%81%AE%E3%83%87%E3%82%B6%E3%82%A4%E3%83%B3%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A8%E7%89%B9%E5%BE%B4)

## MQTTライブラリを使ったSubscribe

単純なサンプルとして、メッセージを購読する例を示します。メッセージのフォーマットは一般的にJSONが用いられます。

- 接続先ブローカ：broker.emqx.io
- ポート番号：1883
- TOPICS： handson/sensor/volume/user<user_id>     #  <user_id> := 1-10  
- messageフォーマット： {"value" : ＜value＞ }    # ＜value＞ := 0 - 99　(上位0埋めなし、任意の桁数)

MQTTブローカから不定期に送られてくるメッセージを受信する例です。メッセージのデータ形式はJSONです。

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
TOPIC_BASE = "handson/sensor/volume/user"
MEMBER_ID = 1
CLIENT_ID = f'rpi_pico_{MEMBER_ID:03d}'
TOPIC = TOPIC_BASE + f"{MEMBER_ID:03d}"

#
# setup LED
#


# define for call back when received message
def sub_cb(topic, msg):
    topic_str = topic.decode('utf-8', 'replace')   # convert: bytes -> str
    msg_json = json.loads(msg.decode('utf-8', 'replace'))  # convert : bytes- > str -> dic 
    print(topic_str, msg_json)
    if 'congrol' in msg_json:
         control = msg_json['control']
         if control == 'on':
              led.on()
         elif control == 'off':
              led.off()
         else:
              print('unkown control')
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
メッセージの発行者は、「4-20 MQTTメッセージを発行(Publish)」のプログラムを想定しています。
Pythonが実行できるPCからDummyでメッセージを発行することも可能です。
- 疑似クライアントソフト： [src/mqtt_dashboard/client_sample_pc.py](src/mqtt_dashboard/client_sample_pc.py)

### その他のTopics
MQTT研修時間中、以下のTopicsでメッセージ配信しています。こちらもSubscribeしてみてください
```
# MQTT Publish Sample　　Quote（クォート）や、あるあるをMQTTで発行するサンプル
# BROKER = "broker.emqx.io"
# TOPIC:  "handson/learnmqtt/samples01"
```
ご参考：上記メッセージをPublishするコード

#### 補足説明
1. ワイルドカードを用いたトピック名指定
  - 上記のサンプルでは、Toipcsとして、`handson/sensor/volue/user001` と指定していますので、ユーザ：００１が発行したメッセージしか受信できません。受講者全員のメッセージを購読したい場合は、以下のようなワイルドカードを指定することで、メンバ全員のメッセージが受信できます。#は、マルチレベルワイルドカードと呼ばれ、配下の階層をまとめて購読する場合に使用します。一階層だけのワイルドカード、+ もあります。 これはシングルレベルワイルドカードと呼ばれます。
```
TOPIC = "handson/sensor/volume/#"
```
2. メッセージ受信関数の使い分け
   - 上記サンプルでは、メッセージ受信したかを`check_msg()`関数により定期的に確認しています。`check_msg()`は定期的に呼び出す手間がかかりますが、関数はブロックされません。メッセージを確実に処理するのであれば、`wait_msg()`関数を使うこともできます。この関数はメッセージが届くまで処理がブロックされます。定期的に問い合わせする必要がありません。

### 参考資料
- https://github.com/micropython/micropython-lib/tree/master/micropython/umqtt.simple

