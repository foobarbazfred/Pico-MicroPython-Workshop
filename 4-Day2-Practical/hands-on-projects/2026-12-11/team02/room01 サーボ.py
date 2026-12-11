import network
import time
import random
import json
from umqtt.simple import MQTTClient
from machine import Pin, I2C, PWM

from scd41 import *
from I2C_LCD import I2CLcd

# ---- グローバル変数宣言 ----
WIFI_SSID = "aterm-04e8c5"
WIFI_PASSWORD = "42207083bf30f"
DEVICE_NAME = "room 01"  # 部屋名
TOPIC_PREFIX = "training/pico2w/monitor"  # MQTT トピック名
BROKER = "broker.emqx.io"
PORT = 1883  # ポート(1883:TCP)
PUBLISH_INTERVAL_SEC = 5  # データ送信間隔(秒)
TEMPERATURE_THRESHOLD = 27.0  # 各部屋の閾値
LCD_ADDR = 0x27
# I2C Connection Pin Assign for CO2 Sensor 
CO2_I2C_SCL = 5
CO2_I2C_SDA = 4
# I2C Connection Pin Assign for LCD
LCD_I2C_SCL = 19
LCD_I2C_SDA = 18
# LED Pin Assign & Temperature Threshold
GREEN_LED_PIN = 14      # 正常時（27.0℃未満）に光る緑色LED -> GP14
RED_LED_PIN = 15        # 警告時（27.0℃以上）に光る赤色LED -> GP15

SERVO_PIN = 17

servo = PWM(Pin(17), freq=50)
WINDOW_OPEN = 0
WINDOW_CLOSE = 180

# pulse width (ms)
DEGREE_0 = 0.5
DEGREE_180 = 2.4

PWM_FREQ_SERVO = 50  # 50Hz
MAX_VALUE = 0xffff
MAX_PULSE_WIDTH = 20 # max width : 20 ms in MAX_VALUE

# -----------------------------

TOPIC = (TOPIC_PREFIX + "/" + DEVICE_NAME + "/telemetry").encode()
CLIENT_ID = ("pico2w-test-" + DEVICE_NAME).encode()

# デバイス設定
green_led = Pin(GREEN_LED_PIN, Pin.OUT)
red_led = Pin(RED_LED_PIN, Pin.OUT)
green_led.off()
red_led.off()

# setup I2C bus for LCD
i2c_lcd = I2C(1, scl=Pin(LCD_I2C_SCL), sda=Pin(LCD_I2C_SDA), freq=40_000)
lcd = I2CLcd(i2c_lcd, LCD_ADDR, 2, 16)   # 2,16 = 2行、16桁

lcd.clear()
lcd.move_to(0, 0)
lcd.putstr(" Air Quality")

# setup I2C bus for CO2 sensor
i2c_co2 = I2C(0, scl=Pin(CO2_I2C_SCL), sda=Pin(CO2_I2C_SDA), freq=20_000, timeout=100_000)
init_sensor(i2c_co2)
time.sleep(5)        # wait until sensor is ready

servo = PWM(Pin(SERVO_PIN), freq=PWM_FREQ_SERVO)

# 接続処理
def connect():
    print(f'Connected to MQTT Broker {BROKER}')
    client = MQTTClient(CLIENT_ID, BROKER, PORT)
    client.connect()
    return client

# 接続失敗時の処理
def reconnect():
    print(f'Failed to connect to MQTT broker {BROKER}, Reconnecting...')
    time.sleep(5)
    client.reconnect()

def servo_rotate_horn(servo, degree):
    target_pulse_width = degree / 180 * (DEGREE_180 - DEGREE_0) + DEGREE_0
    servo.freq(PWM_FREQ_SERVO)  
    servo.duty_u16(int(target_pulse_width /MAX_PULSE_WIDTH * MAX_VALUE))

# 温度・気圧取得・LCD表示処理
def get_payload():
    temp, hum, co2 = read_measurement(i2c_co2)
    #temperature = round(24.0 + random.random() * 6.0, 1)
    #pressure = round(1005.0 + random.random() * 15.0, 1)
    
    # 1. LCDへの表示更新
    lcd.clear()
    lcd.move_to(0, 0)
    disp_str = f'CO2: {co2} ppm\nT: {temp:.1f}, H: {hum:.1f}'
    lcd.putstr(disp_str)
    
    if temp >= TEMPERATURE_THRESHOLD:
        red_led.on()
        green_led.off()
        servo_rotate_horn(servo, WINDOW_OPEN)
    else:
        red_led.off()
        green_led.on()
        servo_rotate_horn(servo, WINDOW_CLOSE)
    return {
        "device": DEVICE_NAME,
        "temperature": temp,
        "co2": co2,
        "threshold": TEMPERATURE_THRESHOLD,
    }

def main():
    # セットアップ
    try:
        client = connect()
    except OSError as e:
        reconnect()
    
    # ループ
    while True:
        # データ取得関数より取得
        data = get_payload()
        # Web上でjson形式で送信するためjsonオブジェクト化
        payload = json.dumps(data).encode()
        client.publish(TOPIC, payload, qos=0, retain=False) # パブリッシャーとしてデータ送信
        print("Sent:", payload.decode()) # shellに表示
        time.sleep(PUBLISH_INTERVAL_SEC) # 指定秒待機


main()

