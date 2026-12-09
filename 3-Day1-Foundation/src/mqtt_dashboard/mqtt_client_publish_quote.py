#!/usr/bin/python3

# file: mqtt_client_publish_quote.py
# MQTT Publish Sample　　Quote（クォート）やあるあるを一行で発行するサンプル
# TOPIC:  "handson/learnmqtt/samples01"
# MESSAGE: 

import paho.mqtt.client as mqtt
import json
import random
import time


MESSAGE_LIST = [
{
 'en' : 'It works on my machine. ',
 'jpn' : '私の環境では動いています',
 'by' : 'gemini',
},
{
 'en' : "It's not a bug, it's an undocumented feature.",
 'jp' : 'バグではありません！仕様書にない機能です',
 'by' : 'gemini'
},
{
  'en' : 'Why do programmers prefer dark mode? Because light attracts bugs.',
  'jp' : 'なぜプログラマーはダークモードを好む？光には虫（バグ）が寄ってくるから',
  'by' : 'gemini',
},
{
  'en' : 'Copy-pasting from samples is a valid design pattern. ',
  'jp' : 'サンプルからのコピペは立派なデザインパターンです',
 'by' : 'gemini'
},
{
  'en' : 'Too many publishers, not enough subscribers! ',
  'jp' : '送信者が多すぎて、受信者が足りません！',
 'by' : 'gemini'
},
{
  'en' : "It worked yesterday, and today it doesn't.",
  'jp' : '昨日うごいていたのに今日はうごかない',
  'by' : 'foobarbazfred'
},
{
  'en' : 'Works in theory. Theories are great. ',
  'jp' : '理論上は動く。理論って素晴らしいよね！',
 'by' : 'gemini'
},
{
  'en' : 'Everything is fine until you touch the cable. ',
  'jp' : 'ケーブルに触れるまでは、すべて正常でした',
  'by' : 'gemini'
},
{
  'en' : 'Talk is cheap. Show me the code. ',
  'jp' : '能書きはいいからコードを見せて',
  'by' : 'by Linus Torvalds',
},
{
  'en' : 'First, solve the problem. Then, write the code. ',
  'jp' : 'まず問題を解決せよ。コードを書くのはそれからだ。',
  'by' : 'gemini'
},
{
  'en' : 'Premature optimization is the root of all evil. ',
  'jp' : '早すぎる最適化は諸悪の根源である。',
  'by' : ' Donald Knuth',
}
]


# MQTT Broker設定（EMQX/TCP接続(MQTT)）
BROKER = "broker.emqx.io"
PORT = 1883
TOPIC = "handson/learnmqtt/samples01"

# MQTTクライアント初期化
client = mqtt.Client()

# 接続時のコールバック
def on_connect(client, userdata, flags, rc):
    print("Connected with result code", rc)

client.on_connect = on_connect
client.connect(BROKER, PORT, 60)

length = len(MESSAGE_LIST)

# メインループ：メッセージからランダムに取り出してPublish
try:
    while True:
        idx = random.randint(0, length - 1)  # value: 0 - length-1の乱数
        message = MESSAGE_LIST[idx]
        topic = TOPIC
        payload = json.dumps(message, ensure_ascii=False)
        client.publish(topic, payload)
        print(f"Published to {topic}: {payload}")
        time.sleep(3)  # 3秒ごとに送信
except KeyboardInterrupt:
    print("Stopped by user")
    client.disconnect()