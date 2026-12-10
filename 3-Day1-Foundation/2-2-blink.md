# 2-2 LED 点滅プログラム（通称Lチカ）

MicroPyhonによりGPIOを制御する方法を示します。本章では、GPIOを出力モード、入力モードに設定して動作を確認します。

LEDとスイッチを使ってLEDを点灯、点滅させましょう。<br>
Raspberry Pi Pico 2 Wのピン配置は以下となっています。GPIO番号(図中、GPnn(nnは数字)と表記)をよくご確認ください。
<img src="assets/pico-2-w-pinout.png" width=800><br>

物理的なピン番号とGPIO番号を間違いやすいのでご注意ください。物理的なピン番号（以降、物理ピン番号）は四角で囲って数字を書いています。MicroPythonで出力ピンを指定する場合は、全てGPIO番号です。LEDはGP16（物理ピン番号21番）に接続します。LEDが点灯するかREPLで試しましょう。

#### 回路図
<img src="assets/Schematics_LED_SW.png" width=400><br>
#### 実体配線図
ご参考に実体配線図も示します。

<img src="assets/breadboard_wiring_diagram_LED_SW.png" width=400><img src="assets/LED_part_illustration.png" width=150>

押しボタンスイッチはどの端子間でオン／オフされるのか分かりづらいので取り付け方にご注意ください。以下に内部配線図を示します。

<img src="assets/figure_push_button.png" width=400>

#### 配線上のアドバイス
- 配線ミスを防ぐため、ジャンパの色分けをされることをお勧めします。3.3Vは赤、GNDは黒、信号線はそれ以外の色を使うと決めておくと、誤って電源をショートさせたり、プラスマイナスを逆に接続するミスが低減できます。
- 電源レーンも色に合わせて接続し、赤のレーンは3.3V供給専用として利用されることをお勧めします（基本的に3.3Vで回路を組みます。誤って5Vを供給しないため）。
- 配線に先立ち、まずUSBケーブルを抜いてから作業されることをお勧めします。誤ってショートさせないため。
- 配線を確認してからUSBを挿すことをお勧めします。

GP16を出力用に初期化するコードは以下です。REPLにより対話的に実行してみましょう。もしエラーが出ている場合はご連絡ください。
```
from machine import Pin
led = Pin(16, Pin.OUT)
```
点灯、消灯するプログラムは以下です。
```
led.on()
led.off()
```
REPLから入力するとLEDが点灯、消灯することが確認できます。
関数`toggle()`も用意されています。`toggle()`を実行すると、点灯・点滅・点灯・点滅の状態が反転することが分かります。
```
led.toggle()
```

押しボタンスイッチはGP15に接続します。
GP15を入力用に初期化するコードは以下です。通常はスイッチをプルアップしておき、押されたらGNDに接続する回路を組むと思います（逆のプルダウン設計もあります）。GPIOにはプルアップ回路が内蔵されていますので、GPIO側でプルアップにしておくことで、外付けのプルアップ用抵抗の取付を省略できます。なお、RP2350のGPIOには設計上の問題があり、内蔵プルダウンが想定通りに動かない場合があります。プルアップで実装するのをお勧めします。
```
from machine import Pin
sw = Pin(15, Pin.IN, Pin.PULL_UP)
```
押しボタンを押して値が0になるか確認しましょう。
```
sw.value()
```

押されている時はLEDが点灯するプログラム（部分）は以下です。
スイッチの値を取得して、値が0であればGNDに接続されている(押されている)と判断できます。
0の時は押されている時ですのでLEDを点灯させます。それ以外はLEDを消します。
```
while True:
    print(sw.value())
    if sw.value() == 0:
        led.on()
    else:
        led.off()
```
```
import time
from machine import Pin
led = Pin(16, Pin.OUT)
sw = Pin(15, Pin.IN, Pin.PULL_UP)

while True:
    print(sw.value())
    time.sleep(0.5)
    if sw.value() == 0:
        led.on()
    else:
        led.off()
```
これまでは部分的にREPLを使ってコードを追加しながらプログラムしました。全体をまとめた押しボタンスイッチ（GP15）を押している間だけLED（GP16）を点灯するプログラムは以下の通りです。

file : [src/2-2-f-blink.py](src/2-2-f-blink.py)
```
#
# file:2-2-f-blink.py
# 概要: 押しボタンスイッチの入力に応じてLEDを点灯/消灯する基本プログラム
#
from machine import Pin

# setup
led = Pin(16, Pin.OUT)
sw = Pin(15, Pin.IN, Pin.PULL_UP)

# loop
while True:
    print(sw.value())
    if sw.value() == 0:
        led.on()
    else:
        led.off()
```
上記プログラムではウエイトを入れていないので、高速に回り続けます。Thonnyを使って上記プログラムを実行した場合、`print(sw.value())`の出力が早すぎて表示が間に合わず、1/0の変化を確認できない場合があります。そのような場合は、以下の様に`sleep()`関数でループ内にウエイトを入れてください
```
import time

while True:
    *ループ*
    time.sleep(0.1)    # 0.1秒待つ
```


### 補足説明
GPIO とは General-Purpose Input/Output（汎用入出力）の略称です。汎用というのは、各GPIOピン(PAD)に対して、UART、 I2C、SPI等、複数の機能から一つを切り替えて使えるためです。<br>
<img src="assets/gpio_functions.png" width=80%><br>
どの機能をどのピンで使うかは自由に決められるわけではなく、RP2350の場合、上記図の通り、各ピンで選べる機能が決まっています。ピン配置図を見て、使いたい機能に対応したピン（GP番号）を選び、周辺デバイスを接続してください。

#### GPIO構成図
以下はGPIOの構成を表した図です。GPIO内に機能を選択するセレクタ(図中Muxing)があり、PADにどの機能を割り当てるか選ぶことができます。MicroPythonからGPIOを使う上で、機能選択は自動的に行われており機能の切り替えを意識する必要はありません。
GPIO構成図中にGPIOという名のブロックがありますが、これはマイコン側からL/Hのレベル設定を行えるSIO(Single-cycle IO)とご理解ください<br>
<img src="assets/structure_of_GPIO.png" width=60%><br>
#### IOパッド構成図
以下はIOパッドの構成図です。プルアップ／プルダウン用抵抗が接続されていることが分かります。
<img src="assets/diagram_of_a_simgle_IO_pad.png" width=60%><br>
Raspberry Pi | RP2350 Datasheetより引用

#### 補足説明：GPIO のプルダウン問題
RP2350-E9 erratumで示されるように、RP2350のGPIOに回路上の問題があり、GPIO入力パッドは一度Highになると約2.1V付近でラッチ（保持）される寄生リーク電流の問題があります。ラッチ状態を解除してLowに戻すには低い抵抗値による強いプルダウンが必要です(GPIOの内蔵プルダウンを有効にしてテストした結果、入力信号により一旦Highに上がった後、入力信号がHi-Zになっても内蔵プルダウンだけではLowに落ちず、Highに張り付いたままでした)。
- [RP2350 Datasheet(Errata - RP2350-E9) (Appendix D: D.5. GPIO D.5.1. RP2350-E9)(PDF)](https://pip.raspberrypi.com/documents/RP-008373-DS-rp2350-datasheet.pdf)
