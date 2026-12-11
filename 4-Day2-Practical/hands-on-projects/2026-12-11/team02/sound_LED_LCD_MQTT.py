import network
import time
import json
from machine import Pin, I2C, PWM
from umqtt.simple import MQTTClient
from scd41 import *
from I2C_LCD import I2CLcd

#
# file : 3-6-ex-co2-sensor-w-lcd-led.py
# 機能：CO2センサ(SCD41)から読み取った値をLCDに表示・MQTT送信し、温度27.0℃以上で赤LED点灯＋アラート音、未満で緑LEDを点灯する
#

LCD_ADDR = 0x27

# I2C Connection Pin Assign for CO2 Sensor 
CO2_I2C_SCL = 5
CO2_I2C_SDA = 4

# I2C Connection Pin Assign for LCD
LCD_I2C_SCL = 19
LCD_I2C_SDA = 18

# LED & Buzzer Pin Assign & Temperature Threshold
GREEN_LED_PIN = 14      # 正常時（27.0℃未満）に光る緑色LED -> GP14
RED_LED_PIN = 15        # 警告時（27.0℃以上）に光る赤色LED -> GP15
PWM_OUT_PIN = 16        # 圧電サウンダ（ブザー） -> GP16
TEMP_THRESHOLD = 35.0   # 温度の閾値（℃）

# ---- グローバル変数宣言 ----
WIFI_SSID = "aterm-04e8c5"
WIFI_PASSWORD = "42207083bf30f"
DEVICE_NAME = "room 02"  # 部屋名
TOPIC_PREFIX = "training/pico2w/monitor"  # MQTT トピック名
BROKER = "broker.emqx.io"
PORT = 1883  # ポート(1883:TCP)
PUBLISH_INTERVAL_SEC = 5  # データ送信間隔(秒)
# -----------------------------

TOPIC = (TOPIC_PREFIX + "/" + DEVICE_NAME + "/telemetry").encode()
CLIENT_ID = ("pico2w-test-" + DEVICE_NAME).encode()

# アラート音を鳴らす関数（サイレン音：「ウ〜ウ〜！」）
def play_alert():
    pwm0 = PWM(Pin(PWM_OUT_PIN), freq=800, duty_u16=int(0xffff / 2))
    
    # 「ウ〜ウ〜！」と2回繰り返す
    for _ in range(2):
        # 周波数を上げていく（800Hz -> 2000Hz）
        for freq in range(800, 2000, 40):
            pwm0.freq(freq)
            time.sleep(0.01)
            
        # 周波数を下げていく（2000Hz -> 800Hz）
        for freq in range(2000, 800, -40):
            pwm0.freq(freq)
            time.sleep(0.01)
            
    pwm0.deinit()  # 鳴らし終わったらPWMを無効化して音を止める
# 接続処理
def connect():
    print(f'Connecting to MQTT Broker {BROKER}...')
    client = MQTTClient(CLIENT_ID, BROKER, PORT)
    client.connect()
    print('Connected!')
    return client

# 接続失敗時の処理
def reconnect(client):
    print(f'Failed to connect to MQTT broker {BROKER}, Reconnecting...')
    time.sleep(5)
    client.reconnect()

# 温度・CO2データのJSON用辞書作成処理
def create_payload(temperature, co2):
    return {
        "device": DEVICE_NAME,
        "temperature": round(temperature, 1),
        "co2": co2,
        "threshold": TEMP_THRESHOLD,
    }

def main():
    # --- ハードウェアのセットアップ ---
    # setup LEDs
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

    # --- MQTTのセットアップ ---
    client = None
    try:
        client = connect()
    except OSError as e:
        print("Initial connection failed:", e)

    # --- メインループ ---
    while True:
        # センサから値を読み取り
        temp, hum, co2 = read_measurement(i2c_co2)
        
        if temp is None:
            print("temp: --.-- C, hum: --.-- %, CO2: ---- ppm")
        else:
            print(f"temp: {temp:.2f}C, hum: {hum:.2f} %, CO2: {co2} ppm")
            
            # 1. LCDへの表示更新
            lcd.clear()
            lcd.move_to(0, 0)
            disp_str = f'CO2: {co2} ppm\nT: {temp:.1f}, H: {hum:.1f}'
            lcd.putstr(disp_str)

            # 2. 温度の閾値判定と2色LED・アラート音の制御
            if temp >= TEMP_THRESHOLD:
                red_led.on()
                green_led.off()
                play_alert()  # 閾値を超えたらアラートを鳴らす
            else:
                red_led.off()
                green_led.on()

            # 3. MQTTでCO2と温度のデータを送信
            data = create_payload(temp, co2)
            payload = json.dumps(data).encode()
            try:
                if client is None:
                    client = connect()
                client.publish(TOPIC, payload, qos=0, retain=False)
                print("Sent:", payload.decode())
            except OSError as e:
                print("Publish failed:", e)
                if client is not None:
                    reconnect(client)

        time.sleep(PUBLISH_INTERVAL_SEC) # 指定秒待機（5秒）

if __name__ == '__main__':
    main()
