# 3-7 モーションセンサを使う

モーションセンサを使うことで、加速度や回転（ヨー・ロール・ピッチ）を取得することができます。キットのモーションセンサ（MPU6050）の仕様は以下です。

- IMU (イナーシャル・メジャーメント・ユニット)
- 6-Axis MEMS MotionTracking™ Device
- I2Cで接続、3.3V電源

MPU6050との接続はI2Cを使用します。回路図は以下です。電源が供給されるとモーションセンサが搭載されたボード上の赤いLEDが点灯します。

<img src="assets/MPU6050.png" width="600">

まずは正しく接続できているか、I2Cのscan()関数を使ってデバイスを確認します
```
from machine import Pin
from machine import I2C

I2C_CH = 0
I2C_SCL = 5
I2C_SDA = 4

i2c = I2C(I2C_CH, scl=Pin(I2C_SCL), sda=Pin(I2C_SDA), freq=20_000)
```
関数`scan()`を実行してみます。実行する関数
```
i2c.scan()
```
実行結果
```
>>> i2c.scan()
[104]
```
I2Cデバイスが１種類だけ接続されていることが分かります。16進表示させます。実行する関数
```
hex(i2c.scan()[0])
```
実行結果
```
>>> hex(i2c.scan()[0])
'0x68'
```
モーションセンサ（MPU6050）を制御するには、MPU-6050内のレジスタを操作する必要があります。制御プログラムを１から作るのは大変ですが、MPU-6050用のドライバが提供されています。今回は提供されているドライバを使用します。
- 公開場所 ： https://github.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/blob/master/Python/Python_Libraries/mpu6050.py
- mip等で取得する場合 ： https://raw.githubusercontent.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/master/Python/Python_Libraries/mpu6050.py

多くのドライバは呼び出し側でI2Cバスを初期化して、初期化したI2Cの値を引数として渡しますが、mpu6050用ドライバ(mpu6050)ではドライバ側でI2Cを初期化します。ですので、ドライバの引数としてI2Cのチャンネル番号とGPIO番号を指定します。

一般的なI2Cバス初期化例：
```
 sensor_i2c = I2C(id=bus, scl=Pin(sclpin), sda=Pin(sdapin), freq=20_000)
```

file : [src/3-7-f-motion-sensor.py](src/3-7-f-motion-sensor.py)
```
#
# file : 3-7-f-motion-sensor.py
# 機能：6軸モーションセンサ(MPU6050)から加速度と角速度を読み取り、シリアルコンソールに表示するサンプル
#
from mpu6050 import MPU6050
import time

mpu = MPU6050(0, 5, 4)     #bus(0), SCL(GP5), SDA(GP4)
mpu.MPU_Init() #initialize the MPU6050
time.sleep(1)  #waiting for MPU6050 to work steadily

while True:
    accel = mpu.MPU_Get_Accelerometer() #gain the values of Acceleration
    gyro = mpu.MPU_Get_Gyroscope()      #gain the values of Gyroscope
    print('----------------------------------------')
    print('raw accel:', accel)
    print('raw gyro:', gyro)
    print('----------------------------------------')
    print('accel:', (accel[0]/16384, accel[1]/16384, accel[2]/16384))
    print('gyro:', (gyro[0]/131, gyro[1]/131, gyro[2]/131))
    print('----------------------------------------')
    time.sleep(1)
```

出力例
```
----------------------------------------
accel: (0.029541016, 0.0009765625, 0.9992676)
gyro: (0.60305348, 0.412213736, 0.030534352)
----------------------------------------
```
表示される値の意味
```
accel: (X軸方向の加速度、Y軸方向の加速度、Z軸方向の加速度) (単位はg)
gyro: (X軸の角速度、Y軸の角速度、Z軸の角速度) (単位は角度/秒)
```
加速度は自由落下を1g(9.8m/s2)とした時の、加速度で表しています。各加速度は、角度/秒で表しています。<br>
演算式を補足します。<br>
センサーによって測定できる加速度の最大値は±2gであり、取得できる値が符号付き16bit整数で、-32768 〜 +32767の幅になります。得られた値を加速度(g)で表現するため、得られた値(RAW)に対して16384で割っています。
一方の回転の早さを表す角速度について、測定できる角速度の最大値が±250度/秒であり、取得できる値が、符号付き16bit整数のため、32768/250=131.027より、131で割って、角度/秒に変換しています。

ヨー・ロール・ピッチとXYZ軸の関係は以下の通りです。センサの刻印から見たXYZ軸は下記の図の通りです。
- X軸まわりの回転 ： ロール（Roll）（前後軸を中心とした左右への傾き・ひねり）
- Y軸まわりの回転 ： ピッチ（Pitch）（左右軸を中心とした上下の傾き・機首の上下）
- Z軸まわりの回転 ： ヨー（Yaw）

<img src="assets/MPU6050-rotate-directions.png" width=40%>


## 演習：モーションセンサで得られた加速度をLCDに表示

応用例として、加速度をLCDに表示しましょう。サンプルソースは以下です。表示内容や表示形式は用途に応じて改良してください。
LCDとの接続ピンは、`scl=Pin(19), sda=Pin(18)`を使っています。キャラクタディスプレイの使い方は、[キャラクタ液晶ディスプレイの利用](3-20-LCD-display.md)を参照してください。

file : [src/3-7-ex-motion-lcd.py](src/3-7-ex-motion-lcd.py)
```
#
# file : 3-7-ex-motion-lcd.py
# 機能：6軸モーションセンサ(MPU6050)から取得した加速度の値をI2C接続のLCDディスプレイに表示するサンプル
#
import time
from machine import Pin
from machine import I2C
from I2C_LCD import I2CLcd
from mpu6050 import MPU6050

LCD_ADDR = 0x27
i2c_1 = I2C(1, scl=Pin(19), sda=Pin(18), freq=400_000)
lcd = I2CLcd(i2c_1, LCD_ADDR, 2, 16)

mpu = MPU6050(0, 5, 4)     #bus(0), SCL(GP5), SDA(GP4)
mpu.MPU_Init() #initialize the MPU6050
time.sleep(1)  #waiting for MPU6050 to work steadily

while True:
    accel = mpu.MPU_Get_Accelerometer() #gain the values of Acceleration
    gyro = mpu.MPU_Get_Gyroscope()      #gain the values of Gyroscope
    print('----------------------------------------')
    print('raw accel:', accel)
    print('raw gyro:', gyro)
    print('----------------------------------------')
    print('accel:', (accel[0]/16384, accel[1]/16384, accel[2]/16384))
    print('gyro:', (gyro[0]/131, gyro[1]/131, gyro[2]/131))
    print('----------------------------------------')
    lcd.clear()
    lcd.putstr(f'{accel[0]/16384:.1f},{accel[1]/16384:.1f},{accel[2]/16384:.1f}\n')
    #lcd.putstr(f'X:{gyro[0]/131:2.0f} Y:{gyro[1]/131:2.0f} Z:{gyro[2]/131:2.0f}')
    time.sleep(0.5)  # wait for 500ms
```
## モーションセンサの応用例
1. モーションセンサとLCDキャラクタディスプレイ
   - モーションセンサを傾けると、傾きに応じてディスプレイの表示が左右に揺れる
2. モーションセンサとカラーLED
   - モーションセンサの回転に合わせてカラーLEDの点灯位置が回る
     

### 参考資料
- https://github.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/blob/master/Python/Python_Libraries/mpu6050.py
- TDK MPU-6050 商品ページ
   - https://product.tdk.com/ja/search/sensor/mortion-inertial/imu/info?part_no=MPU-6050
- https://invensense.tdk.com/wp-content/uploads/2015/02/MPU-6000-Register-Map1.pdf
