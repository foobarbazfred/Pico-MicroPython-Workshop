# 4-21 MQTTメッセージを購読(subscribe)

## デザインパターン

|パターン名|構成図|特徴|
|--|--|--|
|パターン２：MQTT ブローカを介した情報発信と受信|<img src="assets/archi_type_03.png" width=500><br>(図の矢印はデータ(情報)が流れる方向を示しています)|・MQTT ブローカを介することで、遠隔地のメンバが参照可能<br>・MQTT Clientによるデータ表示<br>・JSによるデータビューア(手作り)<br>・マイコン側がMQTT Subscribeすることで遠隔からのメッセージを受信し、遠隔からマイコン配下のデバイスを制御可能|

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
from umqtt.simple import MQTTClient

# define MQTT Broker
BROKER = "broker.emqx.io"
PORT = 1883
TOPIC = "handson/sensor/volume/001"
MEMBER_ID = 1
CLIENT_ID = f'rpi_pico_{MEMBER_ID:03d}'

# define for call back when received message
def sub_cb(topic, msg):
    print(topic, msg)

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
# end of source
#
```

### 参考資料
- https://github.com/micropython/micropython-lib/tree/master/micropython/umqtt.simple

