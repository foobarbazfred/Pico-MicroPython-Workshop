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
