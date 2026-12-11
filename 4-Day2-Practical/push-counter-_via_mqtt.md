# MQTTを使ったPico2Wボード上のLED制御

###
- BROKER = "broker.emqx.io"
- PORT = 1883
- topic : ptu-seminar/practical/pico-control
- body  : `{'control' : 'led_on' } ,  {'control' : 'led_off' }`


### Rpi subscribe
```
#
# file : 
# MQTT Publish Sample
#   subscribe some value
# 
import time
import json
from umqtt.simple import MQTTClient

# define MQTT Broker
BROKER = "broker.emqx.io"
PORT = 1883
MEMBER_ID = 10
TOPIC = f"ptu-seminar/practical/pico-control/pico{MEMBER_ID:03d}"
CLIENT_ID = f'rpi_pico_{MEMBER_ID:03d}'


from machine import Pin
from rp2 import bootsel_button

# setup for LED Pin
led = Pin('LED', Pin.OUT)
led.off()
# bootsel_button()

# define for call back when received message
def sub_cb(topic, msg):
    topic_str = topic.decode('utf-8', 'replace')   # convert: bytes -> str
    msg_json = json.loads(msg.decode('utf-8', 'replace'))  # convert : bytes- > str -> dic 
    print(topic_str, msg_json)
    if 'control' in msg_json:
        control = msg_json['control']
        if control == 'led_on':
             led.on()
        elif control == 'led_off':
             led.off()
        else:
             print('unk command')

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
ブラウザから、SW On/Offを送信できるClient
作成するプロンプト
```
左はMicroPythonのMQTT Clientソースです。
Publishされた電文でSw On/Offを実施します。
このようなMQTT メッセージをブラウザから送付したいのですが、
HTML/JavaScriptでMQTT Publishするソース書けますか？
```
```
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Pico LED Remote Control (MQTT)</title>
  <!-- MQTT.js (CDN) を読み込み -->
  <script src="https://unpkg.com/mqtt/dist/mqtt.min.js"></script>
  <style>
    body {
      font-family: sans-serif;
      max-width: 420px;
      margin: 40px auto;
      padding: 20px;
      text-align: center;
      border: 1px solid #ddd;
      border-radius: 12px;
    }
    .status {
      margin: 15px 0;
      padding: 8px;
      border-radius: 6px;
      background-color: #f0f0f0;
      font-weight: bold;
    }
    .connected { background-color: #d4edda; color: #155724; }
    .disconnected { background-color: #f8d7da; color: #721c24; }
    .input-group {
      margin: 15px 0;
    }
    button {
      font-size: 1.1rem;
      padding: 12px 28px;
      margin: 8px;
      border: none;
      border-radius: 8px;
      cursor: pointer;
      color: white;
    }
    .btn-on { background-color: #28a745; }
    .btn-on:hover { background-color: #218838; }
    .btn-off { background-color: #dc3545; }
    .btn-off:hover { background-color: #c82333; }
    #log {
      margin-top: 20px;
      font-size: 0.85rem;
      color: #555;
      text-align: left;
      background: #fafafa;
      padding: 10px;
      border-radius: 6px;
      height: 100px;
      overflow-y: auto;
    }
  </style>
</head>
<body>

  <h2>Pico LED リモコン</h2>

  <!-- MEMBER_ID を切り替えられるように入力欄を用意 -->
  <div class="input-group">
    <label for="memberId">MEMBER_ID: </label>
    <input type="number" id="memberId" value="10" min="0" max="999" style="width: 70px; padding: 4px;">
  </div>

  <div id="status" class="status disconnected">ブローカー未接続</div>

  <div>
    <button class="btn-on" onclick="sendControl('led_on')">LED ON</button>
    <button class="btn-off" onclick="sendControl('led_off')">LED OFF</button>
  </div>

  <div id="log"></div>

  <script>
    // EMQX 公開ブローカーの WebSocket エンドポイント
    // ※ HTTPSページ上で開く場合は 'wss://broker.emqx.io:8084/mqtt' に変更してください
    const BROKER_URL = 'ws://broker.emqx.io:8083/mqtt';

    const statusEl = document.getElementById('status');
    const logEl = document.getElementById('log');

    function addLog(text) {
      const time = new Date().toLocaleTimeString();
      logEl.innerHTML = `[${time}] ${text}<br>` + logEl.innerHTML;
    }

    // MQTTブローカーへ接続
    const client = mqtt.connect(BROKER_URL, {
      clientId: 'web_client_' + Math.random().toString(16).substring(2, 8),
      clean: true,
      connectTimeout: 4000
    });

    client.on('connect', () => {
      statusEl.textContent = '接続完了 (broker.emqx.io)';
      statusEl.className = 'status connected';
      addLog('ブローカーに接続しました');
    });

    client.on('error', (err) => {
      statusEl.textContent = '接続エラー';
      statusEl.className = 'status disconnected';
      addLog('エラー: ' + err.message);
    });

    client.on('close', () => {
      statusEl.textContent = '切断されました';
      statusEl.className = 'status disconnected';
    });

    // Picoのコードに合わせたトピックとJSON形式でPublish
    function sendControl(command) {
      if (!client.connected) {
        alert('ブローカーに接続されていません');
        return;
      }

      // MEMBER_ID を 3桁ゼロ埋め (例: 10 -> "010")
      const memberNum = parseInt(document.getElementById('memberId').value, 10) || 0;
      const memberStr = String(memberNum).padStart(3, '0');

      const topic = `ptu-seminar/practical/pico-control/pico${memberStr}`;
      const payload = JSON.stringify({ control: command });

      client.publish(topic, payload, { qos: 0 }, (err) => {
        if (err) {
          addLog('送信失敗: ' + err.message);
        } else {
          addLog(`送信 -> [${topic}] ${payload}`);
        }
      });
    }
  </script>
</body>
</html>
```
ブラウザ表示例

<img src="assets/remote-control-by-mqtt.png" width=300>
