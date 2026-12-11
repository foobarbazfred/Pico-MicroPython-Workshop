#
# file : 3-6-f-co2-sensor.py
# 機能：I2C接続のCO2センサ(SCD41)から温度・湿度・CO2濃度を定期的に読み取り表示するサンプル
#
import time
from machine import Pin, I2C
from scd41 import * 
from I2C_LCD import I2CLcd
import network
import json
from umqtt.simple import MQTTClient
import os
import sdcard

# Sensor I2C Connection Pin Assign
I2C_SDA = 4
I2C_SCL = 5
LCD_ADDR = 0x27
DEVICE_NAME = "room 03"  # 部屋名
TOPIC_PREFIX = "training/pico2w/monitor"  # MQTT トピック名
BROKER = "broker.emqx.io"
PORT = 1883  # ポート(1883:TCP)
TEMPERATURE_THRESHOLD = 29.0  # 各部屋の閾値

def lcdDispData( lcd, co2, temp ):
    lcd.clear()
    lcd.move_to(0, 0)  
    lcd.putstr("CO2: " + str(co2) + "ppm" )
    lcd.move_to(0, 1)  
    lcd.putstr("T: " + str(temp) + " 'C" )
    return

TOPIC = (TOPIC_PREFIX + "/" + DEVICE_NAME + "/telemetry").encode()
CLIENT_ID = ("pico2w-test-" + DEVICE_NAME).encode()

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

# 温度・気圧取得処理
def get_payload( co2, temp ):
    temperature = round(temp, 1)
    pressure = round(co2, 1)
    return {
        "device": DEVICE_NAME,
        "temperature": temperature,
        "co2": pressure,
        "threshold": TEMPERATURE_THRESHOLD,
    }


def main():

    #
    # setup
    #
    
    # setup i2c bus for sensor
    i2c_0 = I2C(0, scl=Pin(I2C_SCL), sda=Pin(I2C_SDA), freq=20_000)
    i2c_1 = I2C(1, scl=Pin(19), sda=Pin(18), freq=400_000)
    lcd = I2CLcd(i2c_1, LCD_ADDR, 2, 16)         # lines: 2 , colums: 16
    led = Pin(16, Pin.OUT)
    
    # >>> hex(i2c.scan()[0])
    # '0x62'
    
    init_sensor(i2c_0)
    lcd.clear()
    lcd.move_to(0, 0)   # clear関数を実行するとカーソル位置は(0,0)に設定されますが、念のため設定しています
    lcd.putstr("# Hello, World! ")
    
    try:
        client = connect()
    except OSError as e:
        reconnect()
    
    time.sleep(5)        # wait until sensor is ready
    

    #
    # loop
    #
    
    while True:
        temp, hum, co2 = read_measurement(i2c_0)
        if temp is None:
            print(f"temp: --.-- C, hum: --.-- %, CO2: ---- ppm")
            
        else:
            print(f"temp: {temp:.2f}C, hum: {hum:.2f} %, CO2: {co2} ppm")
            #LCD表示
            lcdDispData(lcd, co2, temp)
            # MQQTで送信
            data = get_payload(co2, temp )
            #print(data)  
            # Web上でjson形式で送信するためjsonオブジェクト化
            payload = json.dumps(data).encode()
            client.publish(TOPIC, payload, qos=0, retain=False) # パブリッシャーとしてデータ送信
            print("Sent:", payload.decode()) # shellに表示
            #led
            if TEMPERATURE_THRESHOLD < temp :
                 led.on()   
            else:
                led.off()
        
        time.sleep(10)

if __name__ == '__main__':    
   main()    
    