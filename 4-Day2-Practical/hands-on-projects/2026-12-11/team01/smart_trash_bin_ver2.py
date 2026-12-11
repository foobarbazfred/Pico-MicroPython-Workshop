#
# file : smart_trash_bin.py
# 機能：超音波センサでゴミの量を計測し、SCD41の温度に応じて最大許容量を決定する。
#       バーLEDとI2C LCDで割合・状態を表示し、50%/90%/100%で警告音を鳴らす。
#
import time
from machine import Pin, PWM, I2C
from scd41 import *
from hc_sr04 import HC_SR04
from I2C_LCD import I2CLcd

# ==========================================
# Pin Assign & Constants (回路図・実機に合わせて調整)
# ==========================================
# CO2 Sensor (SCD41) - I2C0
I2C_SDA = 4
I2C_SCL = 5

# LCD (16x2) - I2C1 (空きピンの GP2, GP3 を割り当て)
LCD_I2C_SDA = 2
LCD_I2C_SCL = 3
LCD_ADDR = 0x27

# Ultrasonic Distance Sensor (HC-SR04)
TRIG_PIN = 14
ECHO_PIN = 15

# Piezo Sounder (PWM)
PWM_OUT_PIN = 9

# Bar LED (10 segments)
BAR_LED_PINS = [28, 27, 26, 22, 21, 20, 19, 18, 17, 16]

# ゴミ箱の高さと最大許容量の基準 (cm)
BIN_HEIGHT_CM = 50.0            # ゴミ箱の底からセンサまでの高さ
DEFAULT_MAX_CAPACITY_CM = 40.0  # 通常時の最大許容量（高さ換算）
SUMMER_MAX_CAPACITY_CM = 30.0   # 夏期（高温時）の最大許容量（腐敗防止のため制限）
TEMP_THRESHOLD_C = 25.0         # 時期判定の温度閾値（25℃以上で夏期モード）


def beep(freq, duration):
    """指定した周波数と秒数で圧電サウンダを鳴らす"""
    pwm0 = PWM(Pin(PWM_OUT_PIN), freq=freq, duty_u16=int(0xffff / 2))
    time.sleep(duration)
    pwm0.deinit()


def notify_alert(level):
    """閾値（50%, 90%, 100%）に応じた警告音を鳴らす"""
    if level == 50:
        beep(1000, 0.15)
    elif level == 90:
        for _ in range(2):
            beep(1500, 0.15)
            time.sleep(0.1)
    elif level == 100:
        for _ in range(3):
            beep(2000, 0.3)
            time.sleep(0.1)


def update_bar_led(leds, percentage):
    """割合（0〜100%）に応じてバーLEDを点灯/消灯する"""
    lit_count = int(min(max(percentage, 0), 100) // 10)
    for i, led in enumerate(leds):
        if i < lit_count:
            led.on()
        else:
            led.off()


def update_lcd(lcd, temp, season_mode, percentage):
    """テンプレートの記述作法に合わせてLCDに温度・状態と割合を表示する"""
    line1 = f"{temp:4.1f}C [{season_mode}]"
    line1 = f"{line1:<16}"[:16]

    line2 = f"Trash: {percentage:5.1f}%"
    line2 = f"{line2:<16}"[:16]

    lcd.move_to(0, 0)
    lcd.putstr(f"{line1}")
    lcd.move_to(0, 1)
    lcd.putstr(f"{line2}")

def main():
    #
    # setup
    #
    # setup i2c bus for SCD41
    i2c = I2C(0, scl=Pin(I2C_SCL), sda=Pin(I2C_SDA), freq=20_000)
    init_sensor(i2c)

    # setup i2c bus for LCD (テンプレートを参考に追記)
    i2c_1 = I2C(1, scl=Pin(LCD_I2C_SCL), sda=Pin(LCD_I2C_SDA), freq=40_000)
    lcd = I2CLcd(i2c_1, LCD_ADDR, 2, 16)
    lcd.clear()
    lcd.move_to(0, 0)
    lcd.putstr("System Starting\nPlease wait...")
    

    time.sleep(5)  # wait until sensor is ready
    lcd.clear()

    # setup HC-SR04
    trig = Pin(TRIG_PIN, Pin.OUT)
    echo = Pin(ECHO_PIN, Pin.IN)
    hc_sr04 = HC_SR04(trig, echo)

    # setup Bar LEDs
    bar_leds = [Pin(p, Pin.OUT) for p in BAR_LED_PINS]
    update_bar_led(bar_leds, 0)

    # 状態管理用変数
    current_temp = 20.0
    alerted_50 = False
    alerted_90 = False
    alerted_100 = False

    #
    # loop
    #
    while True:
        # 1. CO2センサ(SCD41)から温度を取得（データ未準備のときは前回の値を維持）
        temp, hum, co2 = read_measurement(i2c)
        if temp is not None:
            current_temp = temp

        # 2. 温度から時期を判定し、最大許容量を決定
        if current_temp >= TEMP_THRESHOLD_C:
            max_capacity_cm = SUMMER_MAX_CAPACITY_CM
            season_mode = "Summer"
        else:
            max_capacity_cm = DEFAULT_MAX_CAPACITY_CM
            season_mode = "Normal"

        # 3. 超音波センサ(HC-SR04)で距離を計測（エラー時はスキップ）
        res = hc_sr04.measure()
        if not isinstance(res, tuple):
            print("HC-SR04 計測エラー（再試行します）")
            time.sleep(1)
            continue

        distance, pulse_width = res

        # 堆積割合(%)を算出
        trash_height = max(0.0, BIN_HEIGHT_CM - distance)
        percentage = (trash_height / max_capacity_cm) * 100.0
        percentage = min(100.0, max(0.0, percentage))

        # シリアルコンソールへ結果を表示
        print("-------------------")
        print(f"temp: {current_temp:.2f} C ({season_mode}), max: {max_capacity_cm:.1f} cm")
        print(f"dist: {distance:0.2f} cm, pulse: {pulse_width} usec")
        print(f"rate: {percentage:0.1f} %")

        # 4. バーLEDとLCDの表示を更新
        update_bar_led(bar_leds, percentage)
        update_lcd(lcd, current_temp, season_mode, percentage)

        # 5. 50%, 90%, 100% 到達時の警告音通知
        if percentage >= 100.0 and not alerted_100:
            notify_alert(100)
            alerted_100 = True
        elif percentage >= 90.0 and not alerted_90:
            notify_alert(90)
            alerted_90 = True
        elif percentage >= 50.0 and not alerted_50:
            notify_alert(50)
            alerted_50 = True

        # ゴミが捨てられて割合が下がったら警告フラグをリセット
        if percentage < 45.0:
            alerted_50 = False
            alerted_90 = False
            alerted_100 = False
        elif percentage < 85.0:
            alerted_90 = False
            alerted_100 = False
        elif percentage < 95.0:
            alerted_100 = False

        time.sleep(1)


if __name__ == '__main__':
    main()

# end of file
