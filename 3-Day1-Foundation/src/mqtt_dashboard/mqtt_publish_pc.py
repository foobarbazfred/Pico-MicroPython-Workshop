#!/usr/bin/python3

import paho.mqtt.client as mqtt
import time
import pdb
import logging
import random

MQTT_HOST = 'broker.emqx.io'
MQTT_PORT = 1883
MQTT_KEEPALIVE = 60
MQTT_BASE = "handson/sensor/volume"


def on_log(client, userdata, paho_log_level, messages):
    print(now(), '---- on_log -----')
    print(messages)


def on_connect(client, userdata, flags, reason_code, properties):
  print(f"Connected with reason_code {reason_code}")

def on_message(client, userdata, msg):
    print(f"?? Received `{msg.payload.decode()}` from `{msg.topic}`")

def on_disconnect(client, userdata, flags, reason_code, properties):
  if rc != 0:
     print("Unexpected disconnection.")


posting = set()
posted = set()


def on_publish(client, userdata, mid, reason_code, properties):
    global NON_PUB
    global posting
    global posted
    print('--begin-- on_publish() ---')
    print(f"Published message ID: {mid}, reason: {reason_code}")
    #NON_PUB=True
    #pdb.set_trace()   
    if mid in posting:
       posting.remove(mid)
    else:
       posted.add(mid)
    print('--end-- on_publish() ---')


logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


import json
NON_PUB = False
def main():
  global posting
  global posted

  client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2) 
  client.enable_logger(logger)
  client.on_connect = on_connect
  client.on_disconnect = on_disconnect
  client.on_publish = on_publish
  client.on_log = on_log

  client.connect(MQTT_HOST, MQTT_PORT, MQTT_KEEPALIVE)
  client.loop_start()

  count = 0
  while True:
      if not NON_PUB:
         count += 1
         uid = int(100 * random.random())      #  generate 0 - 99 by random
         mqtt_topic = f'{MQTT_BASE}/{uid:03d}'    
         print(f'--begin-- publish({count}) ---')
         print(mqtt_topic)
         msg = {'value' : int(100 * random.random())}
         payload = json.dumps(msg)
         ans = client.publish(mqtt_topic,payload,qos=0)
         mid = ans.mid
         print(f'mid:{mid}, rc:{ans.rc.value}, pub:{ans.is_published()}')
         print('queue', len(client._out_messages))
         #pdb.set_trace()

         if mid in posted:
             posted.remove(mid)
         else:
             posting.add(mid)
         print(f'--end-- publish({count}) ---')
         print(posting)
         print(posted)
         time.sleep(1)

main()
