# file : 3-6-ex-co2-sensor-w-lcd.py
# 機能：I2C接続のCO2センサ(SCD41)から温度・湿度・CO2濃度を定期的に読み取る
# 　　　得られた空気質情報をI2C接続のキャラクタ液晶ディスプレイ(16×2)に表示する
# 備考：キャラクタディスプレイで表示できる桁数が限られるので、温度、湿度は単位を省略しています
#

import time
from machine import Pin
from machine import I2C

from scd41 import *
from I2C_LCD import I2CLcd

LCD_ADDR = 0x27

# I2C Connection Pin Assign for CO2 Sensor 
CO2_I2C_SCL = 5
CO2_I2C_SDA = 4

# I2C Connection for CLD
LCD_I2C_SCL = 19
LCD_I2C_SDA = 18

def main():

    #
    # setup
    #
    # setup I2C bus for LCD
    i2c_lcd = I2C(1, scl=Pin(LCD_I2C_SCL), sda=Pin(LCD_I2C_SDA), freq=40_000)
    lcd = I2CLcd(i2c_lcd, LCD_ADDR, 2, 16)   # 2,16 = 2行、16桁

    lcd.clear()
    lcd.move_to(0, 0)   # clearすると0,0に設定されますが念のため
    lcd.putstr(" Air Quality")

    # setup I2C bus for CO2 sensor
    i2c_co2 = I2C(0, scl=Pin(CO2_I2C_SCL), sda=Pin(CO2_I2C_SDA), freq=20_000)
    init_sensor(i2c_co2)
    time.sleep(5)        # wait until sensor is ready

    #
    # loop
    #
    while True:
        temp, hum, co2 = read_measurement(i2c_co2)
        if temp is None:
            print(f"temp: --.-- C, hum: --.-- %, CO2: ---- ppm")           
        else:
            print(f"temp: {temp:.2f}C, hum: {hum:.2f} %, CO2: {co2} ppm")
            lcd.clear()
            lcd.move_to(0, 0)   # clearすると0,0に設定されますが念のため
            disp_str = f'CO2: {co2} ppm\nT: {temp:.1f}, H: {hum:.1f}'
            lcd.putstr(disp_str)
        time.sleep(20)

main()    