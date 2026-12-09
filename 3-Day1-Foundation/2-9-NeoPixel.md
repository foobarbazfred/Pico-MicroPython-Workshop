# 発展：カラーLED(NeoPixel)の制御

フルカラーLEDとしてNeoPixelがあります。NeoPixelはシリアルで制御でき、直列に複数個のNeoPixelが接続可能です。（数珠繋ぎに何個でもつなげられる）。<br>
MicroPython DocumentsのNeoPixel説明<br>
[neopixel-and-apa106-driver](https://docs.micropython.org/en/latest/rp2/quickref.html#neopixel-and-apa106-driver)<br>

出力される制御信号のタイミングが仕様と一致しないのか、組み込みモジュールのneopixelではfeeenove社のキットのフルカラーLEDが正常に動作しません。freenoveが提供するNeoPixelドライバはPIOによりタイミング制御されており、誤動作なく動作します。以下に置いていますので、このライブラリを使ってください。<br>
https://github.com/foobarbazfred/Pico-MicroPython-Workshop/blob/main/3-Day1-Foundation/src/lib/neopixel.py<br>
mipを使ってインストールすることもできます
```
import mip
mip.install('https://raw.githubusercontent.com/foobarbazfred/Pico-MicroPython-Workshop/refs/heads/main/3-Day1-Foundation/src/lib/neopixel.py')
```

結線についてはFreeNove様の図を流用しています<br>
<img src="assets/schematics_NeoPixel.png" width=500><br>
FreeNove様の説明ページ<br>
https://docs.freenove.com/projects/fnk0058/en/latest/fnk0058/codes/Python/6_NeoPixel.html<br>
組み込みモジュールとしてneopixel存在しており、import文では組み込みモジュール側が優先して読み込まれます。このため、neopixel2.py等と名前を変えてMicroPythonのFlash領域に書き込んでください。<br>
upyshを使える場合、以下でリネームできます
```
from upysh import *
mv('/lib/neopixel.py', '/lib/neopixel2.py')
```
上記ライブラリが正しく使えているかは以下で確認してください。
```
>>> import neopixel2
>>> dir(neopixel2)
['__class__', '__name__', 'Pin', '__dict__', '__file__', 'array', 'rp2', 'time', 'ws2812', 'myNeopixel']
```
dir(neopixel2)と入力すると、neopixel2モジュール内のシンボル一覧が表示されます。myNeopixelが含まれているとPIOを用いたfreenove版がロードされています。
LED数が8のNeoPixelを初期化するプログラムは以下
```
import time
from machine import Pin
from neopixel2 import myNeopixel
NUM_LEDS = 8
PIN_NO = 16
np = myNeopixel(NUM_LEDS, PIN_NO)
```
5番目のLEDを点灯させるプログラム（色は青緑）
```
pos = 5
led_r = 10
led_g = 100
led_b = 100
np.set_pixel(pos, led_r, led_g, led_b)
np.show()
```
消灯は以下です
```
np.fill(0,0,0)
np.show()
```
NeoPixelを使ってR/G/Bの色合いで中間値を表現したり、LEDの点灯位置でアナログ的に表現することが可能です。

LEDがぐるぐる回るサンプルは以下です

file : [src/2-9-ex-neopixel-rotate.py](src/2-9-ex-neopixel-rotate.py)
```
#
# file: 2-9-ex-neopixel-rotate.py
# 機能：8個のNeoPixelの点灯位置を順番に切り替え、光が回転するように見せるサンプル
#
import time
from machine import Pin
from neopixel2 import myNeopixel
NUM_LEDS = 8
PIN_NO = 16
np = myNeopixel(NUM_LEDS, PIN_NO)

led_r = 10
led_g = 100
led_b = 100

prev_pos = None
while True:
   for pos in range(NUM_LEDS):
       if prev_pos is not None:
           np.set_pixel(prev_pos, 0,0,0)
           np.show()
       np.set_pixel(pos, led_r, led_g, led_b)
       np.show()
       prev_pos = pos
       time.sleep(0.02)
```

#### ご参考
本章では、カラーLEDの制御方法を説明しています。カラーLEDの制御は制御する信号の仕様（パルス幅等）がシビアであり、正確なタイミングで制御信号を生成しないとLEDが正しく点灯しない問題があります。Freenove社提供のカラーLEDを制御するにあたり、組み込みモジュールのnetpixelを使ったところ、誤動作する症状があったので、freenove社提供のモジュールを使って説明しました。一方、MicroPythonの組み込みモジュール(neopixel)でも正常に動作する製品もあります。この場合、Freenove社製のneopixelドライバのインストールは不要です。例えば、8x8サイズのNeoPixel マトリクスパネルを使ったところ、MiroPythonの組み込みモジュールでも正常に動作しました。ご参考にソースを以下に示します。
- [組み込みモジュール版neopixelによる8x8パネル表示デモ](src/2-10-ex-neopixel-panel-demo.py)

### 演習：ボリュームの値によって、光る位置（LED)を変える

### 演習：ボリュームの値によって、色合いを変える


#### 参考資料
- MicroPython 公式ドキュメント：NeoPixel
  - https://micropython-docs-ja.readthedocs.io/ja/latest/esp8266/tutorial/neopixel.html#controlling-neopixels
