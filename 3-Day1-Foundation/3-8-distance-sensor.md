# 3-8 距離センサ(HC-SR04)の利用

距離を測るセンサはいろいろな種類があります。安価でよく使われる距離センサとしてHC-SR04が挙げられます。HC-SR04は超音波を使って対象物との距離を計測します。

距離センサ(HC-SR04)仕様
- 超音波を使って対象物までの距離を計測
- 音を発射して戻ってくるまでの時間を使って距離を計算する（計算はマイコン側で行う）
- HC-SR04の制御方法
   - 音の発射はTrigger信号を出力
   - HC-SR04は対象物に超音波を出して戻ってくるまでの時間を計測、かかった時間をEcho信号のパルス幅で返却
 
勘違いしやすいのは、Trigger信号からEchoまでの時間がセンサから対象物までの往復時間かと思いがちですが、音波の往復にかかった時間はEcho信号のパルス幅で表現されます。

<img src="assets/HC-SR04_suppliment.png" width=80%><br>(図はHC-SR04 DataSheetより引用)

マイコン側ではパルス幅を計測することで、対象物までの距離を推定します。マイコンのマイクロ秒計測関数(time.ticks_us())でパルス幅を測定します。

### 配線図
<img src="assets/schematics_hc-sr04.png" width=500>


HC-SR04は計測を指示するTrig(Trigger)信号と、センサから対象物までの距離をパルス幅で表現したEchoで制御されます。
HC-SR04の電源電圧は5Vですので、HC-SR04からの信号をマイコンに直結するのは避けて、抵抗で分圧して電圧を3Vまで下げています。超音波を発射して戻るまでの時間で距離を測定する方式を理解したいと思いドライバを試作しました。HC-SR04用のドライバは以下です。下記の式により距離を計算しています。<br>
`distance = SPEED_OF_SOUND * pulse_width * 100  / ( 1000 * 1000) / 2 `

file : [src/lib/hc_sr04.py](src/lib/hc_sr04.py)
```
#
# driver for HC-SR04
#  v0.01 2025/2/11
#  v0.02 2025/4/26 refactor to class
#

from  machine import Pin
import time

TEMPERATURE = 24.0    # default 24.0 
SPEED_OF_SOUND = 331.45 + 0.61 * TEMPERATURE   # m / sec

MAX_TRY_COUNT = 65535

class HC_SR04:

    def __init__(self, trigger, echo):

        self._trigger = trigger
        self._echo = echo
        self._trigger.off()

    def measure(self):

        # generate High Pulse (width:10usec)
        self._trigger.on()
        time.sleep_us(10)
        self._trigger.off()
    

        # wait until ECHO H signal
        echo_on = None
        for _ in range(MAX_TRY_COUNT):
           if self._echo.value():
                echo_on = True
                break
        if not echo_on:
            print('internal error, can not find signal; ECHO H')
            return -1
        else:
            start = time.ticks_us()

        # wait until ECHO L signal
        echo_off = None
        for _ in range(MAX_TRY_COUNT):
            if not self._echo.value():
                echo_off = True
                break

        # measure time of Level H and calculate distance
        if not echo_off:
            print('internal error, can not find signal; ECHO L')
            return -1
        else:
            pulse_width = time.ticks_diff(time.ticks_us(),start)
            distance = SPEED_OF_SOUND * pulse_width * 100  / ( 1000 * 1000) / 2 
            return (distance, pulse_width)

```
Pico2Wがネットワークに接続されていれば、mipを使ってネットワーク経由でドライバをインストールすることもできます。
```
import mip
mip.install('https://raw.githubusercontent.com/foobarbazfred/Pico-MicroPython-Workshop/refs/heads/main/3-Day1-Foundation/src/lib/hc_sr04.py')
```
上記ドライバを使った距離測定プログラムは以下です。距離センサを接続して、正しく測定されるか確認しましょう。

file : [src/3-8-f-distance-sensor.py](src/3-8-f-distance-sensor.py)
```
#
# file : 3-8-f-distance-sensor.py
# 機能：超音波距離センサ(HC-SR04)で対象物までの距離とパルス幅を計測し、シリアルコンソールに表示するサンプル
#
import time
from machine import Pin
from hc_sr04 import HC_SR04

# setup
trig = Pin(14, Pin.OUT)
echo = Pin(15, Pin.IN)
hc_sr04 = HC_SR04(trig,echo)

# loop
while True:
    ret = hc_sr04.measure() 
    if ret == -1:
        print('error')
        continue
    else:
        distance, pulse_width = ret 
  #print(pulse_width)

    report = f"dist: {distance:0.2f} cm\npulse: {pulse_width} usec"
    print("-------------------")
    print(report)
    time.sleep(1)

# end of file
```
### 距離センサ(HC-SR04)の利用上の注意点
距離センサは超音波を使って対象物までの反射時間を計測します。音速なので、一定の時間経過が必要です。このため、非常に短い周期で距離センサを呼び出すと正常に計測できない状況になります。一定のWAITを入れて使う必要があります。仕様書には、誤動作や残留エコーの干渉を防ぐため、次の測定まで 最低でも 60ms の間隔を空けることが推奨されています（要確認）。余裕を見て、100ms以上のWAITを入れるのが良いと考えます。

### 演習：対象物までの距離を計測してLCDに表示する
演習として、対象物までの距離を計測してLCDに表示する回路を作りましょう。回路図は以下です。

<img src="assets/HC-SR04_LCD.png" width=700>

キャラクタディスプレイの使い方は、[キャラクタ液晶ディスプレイの利用](3-20-LCD-display.md)を参照してください。LCDディスプレイへの表示機能付き距離計測装置のプログラムは以下です。

file : [src/3-8-ex-distance-lcd.py](src/3-8-ex-distance-lcd.py)
```
#
# file : 3-8-ex-distance-lcd.py
# 機能：超音波距離センサ(HC-SR04)で計測した距離とパルス幅をI2C接続のLCDディスプレイに表示する演習サンプル
#

import time
from machine import Pin
from hc_sr04 import HC_SR04

from machine import I2C
from I2C_LCD import I2CLcd

# setup distance sensor
trig = Pin(14, Pin.OUT)
echo = Pin(15, Pin.IN)
hc_sr04 = HC_SR04(trig,echo)

# setup LCD    
LCD_ADDR = 0x27
i2c_1 = I2C(1, scl=Pin(19), sda=Pin(18), freq=40_000)
lcd = I2CLcd(i2c_1, LCD_ADDR, 2, 16)
lcd.clear()

# loop
while True:
    ret = hc_sr04.measure()
    if ret == -1:
        print('error')
        continue
    else:
        distance, pulse_width = ret 
    report = f"dist: {distance:0.2f} cm\npulse: {pulse_width} usec"
    report_lcd = f"d: {distance:0.2f} cm\np: {pulse_width} us"

    print("-------------------")
    print(report)
    lcd.clear()
    lcd.putstr(report_lcd)
    time.sleep(1)

# end of file
```


### 参考資料
- HC-SR04 DataSheet (sparkfun)
  - https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf
