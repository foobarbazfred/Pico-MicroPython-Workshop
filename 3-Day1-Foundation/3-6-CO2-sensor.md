# 3-6 CO2センサ(SCD41)を使う

Sensirion社製のCO2センサ(SCD41)を使ってCO2濃度を測ってみましょう。
SCD41は温度、湿度、CO2濃度が測定できる空気質センサです。I2Cによりセンサを制御します。一般的なセンサはレジスタ用のアドレスが割り振られていて、指定されたアドレスのレジスタにパラメータを書き込んだり、レジスタから値を読み込むことでデバイスとの通信を行います。Sensirionの場合、レジスタの概念がなく、コマンドの送受信でセンサを制御します。

CO2センサの仕様
- センサデバイス：Sensirion SCD41
- 機能：温度、湿度、CO2濃度の測定
- 接続方法：I2C接続
   - デバイスアドレス ： 0x62
   - センサ内のレジスタをアドレス指定でリードライトするのではなく、センサに制御コマンドを送信して制御する

### 配線図
<img src="assets/i2c_SCD41.png" width=700>

まずはセンサが正しく接続できているか、I2Cバスをスキャンして確認しましょう。

デバイス接続テスト
```
from machine import I2C
from machine import Pin
I2C_SDA = 4
I2C_SCL = 5
BUS=0
i2c = I2C(id=BUS, scl=Pin(I2C_SCL), sda=Pin(I2C_SDA), freq=20_000)
```
`i2c.scan()`を実行することにより、Pico2WからI2Cバスに対して接続されているI2Cデバイスのスキャンを行います。
```
i2c.scan()
```
デバイスが見つかると、デバイスのアドレスが表示されます。

実行結果
```
>>> hex(i2c.scan()[0])
'0x62'
```

### SCD41用ドライバソフト

Sensirion公式ドライバは大規模なため、今回は研修用に最小限のコードを書きました。

- Git上のドライバ置き場所 file : [src/lib/scd41.py](src/lib/scd41.py)
- MicroPython側での置き場所： /lib/scd41.py

### ドライバをMicroPython環境(/lib)にインストールする方法
下記２つの方法があります。
1. プログラミングツール、Thonnyを使ってファイル保存することによりインストール
2. mipによりGitHubからインストール

mipを使ってGitHubからインストールする方法(MicroPythonのREPLで実行してください。ネットワークに接続されている必要があります)。libフォルダの下に配置されます。
```
import mip
mip.install('https://raw.githubusercontent.com/foobarbazfred/Pico-MicroPython-Workshop/main/3-Day1-Foundation/src/lib/scd41.py')
```

### CO2測定プログラム
libに配置したscd41用ドライバを使ってCO2を測定するプログラムです。1分おきに空気質の情報をシリアルコンソールに出力します。１分よりも短い周期で測定したい場合は、`time.sleep(60)`の待ち時間の値を短く設定してください。極端に短くするとCO2センサが正常に動作しません。

file : [src/3-6-f-co2-sensor.py](src/3-6-f-co2-sensor.py)
```
#
# file : 3-6-f-co2-sensor.py
# 機能：I2C接続のCO2センサ(SCD41)から温度・湿度・CO2濃度を定期的に読み取り表示するサンプル
#
import time
from machine import I2C
from machine import Pin
from scd41 import *

# Sensor I2C Connection Pin Assign
I2C_SDA = 4
I2C_SCL = 5

def main():

    #
    # setup
    #
    
    # setup i2c bus for sensor
    i2c = I2C(0, scl=Pin(I2C_SCL), sda=Pin(I2C_SDA), freq=20_000, timeout=100_000)
    
    # >>> hex(i2c.scan()[0])
    # '0x62'
    
    init_sensor(i2c)
    time.sleep(5)        # wait until sensor is ready

    #
    # loop
    #
    
    while True:
        temp, hum, co2 = read_measurement(i2c)
        if temp is None:
            print(f"temp: --.-- C, hum: --.-- %, CO2: ---- ppm")           
        else:
            print(f"temp: {temp:.2f}C, hum: {hum:.2f} %, CO2: {co2} ppm")
        time.sleep(60)

if __name__ == '__main__':    
   main()    
    
```
## 演習：LCDを使って空気質を表示
CO2センサで取得できた空気質情報をLCDに表示しましょう。LCDセンサの表示領域は2行12桁ですので、表示のしかたを工夫してください。
LCDの初期化とサンプルコードは以下の通りです。キャラクタディスプレイの使い方は、[キャラクタ液晶ディスプレイの利用](3-20-LCD-display.md)を参照してください。LCDとの接続は、`scl=Pin(19), sda=Pin(18)`を使っています。
```
#
# file : 3-20-f-lcd-display.py
# 機能：I2C接続のキャラクタ液晶ディスプレイ(16×2)を初期化し、文字列を表示するサンプル
#
from machine import Pin
from machine import I2C
from I2C_LCD import I2CLcd
LCD_ADDR = 0x27

# setup LCD
i2c_1 = I2C(1, scl=Pin(19), sda=Pin(18), freq=40_000, timeout=100_000)
lcd = I2CLcd(i2c_1, LCD_ADDR, 2, 16)

# display messages to LCD
lcd.clear()
lcd.move_to(0, 0)   # clearすると0,0に設定されますが念のため
lcd.putstr(" ### Hello and \n  good bye ####")
```

#### 空気質情報をLCDに表示する例
CO2センサで測定した空気質情報をLCDに表示するサンプルコードです。センサやCLDとの接続は以下を使っています。
- 接続Pin
  - CO2センサ：　I2Cクロック(I2C_SCL) : GP5, I2Cデータ(I2C_SDA) : GP4
  - LCD ディスプレイ： I2Cクロック(I2C_SCL) : GP19, I2Cデータ(I2C_SDA) : GP18

- src: [src/3-6-ex-co2-sensor-w-lcd.py](src/3-6-ex-co2-sensor-w-lcd.py)

```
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
    i2c_co2 = I2C(0, scl=Pin(CO2_I2C_SCL), sda=Pin(CO2_I2C_SDA), freq=20_000, timeout=100_000)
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
```    

### ご参考；Thonnyのグラフ描画機能
Thonnyにはグラフ描画機能があります。[Thonnyのグラフ描画機能を使う](sup-3-5-plot-by-Thonny.md)をご参照ください。

### 参考資料
- FreenoveのCO2センサ説明ページ
- Freenove提供のドライバ
- Sensirion SCD41 Products
  - https://sensirion.com/jp/products/catalog/SCD41
- Sensirion SCD4x DataSheet
  - https://sensirion.com/media/documents/48C4B7FB/67FE0194/CD_DS_SCD4x_Datasheet_D1.pdf
- Sensirion Drivier
  - https://github.com/Sensirion/python-i2c-scd/tree/master/sensirion_i2c_scd/scd4x
