# 3-20 キャラクタ液晶ディスプレイの利用

キャラクタ液晶ディスプレイ(Liquid Crystal Display(以降LCD))（LCDキャラクターディスプレイモジュール(16×2行バックライト付)）は表示領域が16桁、2行です。LCDとはI2Cで接続され、I2Cのデバイスアドレスは0x27です。

マイコンとの接続は、5V,GNDに加え、I2Cのクロック(SCL)、データ(SDA)を接続します。

LCDコントローラ(PCF8574T/PCF8574AT)の仕様は、一般的なコントローラであるHD44780やST7066と同じと思われます。LCDコントローラは8bitバスで接続する仕様です。I2Cで制御できるように、I2C<->8bitバスの変換が別のICで行われています。I2Cと8bitバスの変換にはコントローラはPCF8574T (PCF8574AT)が使われています。
描画のためのフォントはディスプレイユニットに内蔵されており、マイコンからはASCIIコードを指定することで文字が表示されます。

### LCDの接続

LCDを接続する回路図は以下です。
LCDの制御信号(I2C)に対して以下のピン(GP番号)で接続してください。(I2C(1)のデフォルトPIN配置）
- LCDのSCL：Pin(19)
- LCDのSDA：Pin(18)

<img src="assets/LCD.png" width="600">

シルク印刷では、GND : VSS, 5V : VDDとなっています。LCDは電源が5Vでので、Pico2Wの物理ピン番号40番に接続してください。

センサー等、他の入力用デバイスがI2C_0を使うことを想定して、LCDではI2C_1を使います。<br>
以下REPLを使って動作確認します。
```
from machine import Pin, I2C
i2c_1 = I2C(1, scl=Pin(19), sda=Pin(18), freq=400_000)
```
正しく接続できているか、scan関数で確認します
```
i2c_1.scan()           # デバイスが見つけられるか確認
hex(i2c_1.scan()[0])   # 16進表示で確認
```
以下が実行結果です
```
>>> hex(i2c_1.scan()[0])
'0x27'
```
REPLにおいて、i2c_1と入力するとIOとしてどのPinを使用しているか再確認できます
```
>>> i2c_1
I2C(1, freq=40000, scl=19, sda=18, timeout=40000)
```
上記結果より、I2Cハードブロック１，SCK:GPIO19、SDA:GPIO18, I2Cバスのクロック40KHz (40_000)であることが分かります。
LCDに文字を表示するには、RAM領域にASCIIコードを書き込む必要があります。プログラムですべて実装するのは大変なのですが、提供されているLCD用ドライバを利用することで、プログラム量を減らせられます。

16x2のLCD用ドライバは多種存在しますが、今回使っているキットのFreenove社が提供するLCDドライバ(I2C_LCD1602)を利用します。

MIPを使えばGitHub上のソースを直接MicroPythonにインストールすることができます。下記URLはLCD DriverのRAWファイルが取得できるURLです。
```
import mip
mip.install('https://raw.githubusercontent.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/refs/heads/master/Python/Python_Libraries/LCD_API.py')
mip.install('https://raw.githubusercontent.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/refs/heads/master/Python/Python_Libraries/I2C_LCD.py')
```
Thonnyを使ってインストールする場合は、下記URLにアクセスしてソースコードを入手してPico2Wに保存してください。
- LCD用ドライバ
 - https://github.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/blob/master/Python/Python_Libraries/LCD_API.py
 - https://github.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/blob/master/Python/Python_Libraries/I2C_LCD.py

### LCDの初期化と文字列出力
LCDを初期化して簡単な文字列を表示します。
```
from machine import I2C
from machine import Pin
from I2C_LCD import I2CLcd
LCD_ADDR = 0x27

i2c_1 = I2C(1, scl=Pin(19), sda=Pin(18), freq=400_000)
lcd = I2CLcd(i2c_1, LCD_ADDR, 2, 16)         # lines: 2 , colums: 16 
```
テスト；文字列のPrint
```
lcd.clear()
lcd.move_to(0, 0)   # clear関数を実行するとカーソル位置は(0,0)に設定されますが、念のため設定しています
lcd.putstr("# Hello, World! ")
```
文字列の途中に改行コードが含まれると２行目に改行されて出力されます
```
lcd.clear()
lcd.move_to(0, 0)   # clearすると0,0に設定されますが念のため
lcd.putstr(" ### Hello and \n  good bye ####")
```
2行目だけ出力したい場合は以下
```
lcd.clear()
lcd.move_to(0, 1)   # カーソル位置を(0, 1)に設定する
lcd.putstr("     bye!! ")
```

上記の手順をソース一式にまとめると以下の通りです。

file : [src/3-20-f-lcd-display.py](src/3-20-f-lcd-display.py)
```
#
# file : 3-20-f-lcd-display.py
# 機能：I2C接続のキャラクタ液晶ディスプレイ(16×2)を初期化し、文字列を表示するサンプル
#
from machine import Pin
from machine import I2C
from I2C_LCD import I2CLcd
LCD_ADDR = 0x27

i2c_1 = I2C(1, scl=Pin(19), sda=Pin(18), freq=40_000)
lcd = I2CLcd(i2c_1, LCD_ADDR, 2, 16)

lcd.clear()
lcd.move_to(0, 0)   # clearすると0,0に設定されますが念のため
lcd.putstr(" ### Hello and \n  good bye ####")
```

The serial-to-parallel IC chip used in this module is PCF8574T (PCF8574AT), and its default I2C address is 0x27(0x3F).

#### ご参考
I2CLcdが提供する関数
```
>>> dir(lcd)
[ *略* , 'clear', 'move_to', 'putstr', 'cursor_x', 'cursor_y', 'display_off', 'backlight_on', 'hide_cursor', 'display_on', 'show_cursor', 'blink_cursor_on', 'blink_cursor_off', 'backlight_off', 'putchar', 'custom_char', *略*]
```

###  参考資料
- Freenove社のLCD説明ページ：21. Chapter LCD1602
  - https://docs.freenove.com/projects/fnk0058/en/latest/fnk0058/codes/Python/21_LCD1602.html
- Freenoveから提供されるLCD用ドライバ
  - https://github.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/blob/master/Python/Python_Libraries/LCD_API.py
  - https://github.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/blob/master/Python/Python_Libraries/I2C_LCD.py
- ディスプレイコントローラ、ST7066の仕様書 ST7066 Dot Matrix LCD Controller/Driver 
  - https://cdn.sparkfun.com/assets/2/7/5/5/f/st7066.pdf
