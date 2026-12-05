# 
# file : 2-10-ex-neopixel-panel-demo.py
# drawing NeoPixel by using built-in NeoPixel driver
#
# https://micropython-docs-ja.readthedocs.io/ja/latest/esp8266/tutorial/neopixel.html
# 備考： 8x8 サイズのNeoPixel マトリクスを制御するサンプルコードです
#        MicroPythonの組み込みモジュール(neopixel)を使っています
#
# use device: NetPixel matrix Panel (8x8)
# use pin: GP28
#


from machine import Pin
from neopixel import NeoPixel
import time

PIXEL_WHITE=(2,2,2)
PIXEL_BLACK=(0,0,0)

SIZE_OF_PANEL= 8*8
NEO_PIXEL_PANEL_PIN=28

def np_clear(np):
   np.fill(PIXEL_BLACK)
   np.write()

def np_led_runner(np, size):
    np_clear(np) 
    for i in range(size):
        np[i] = PIXEL_WHITE
        if i > 0:
            np[i-1] = PIXEL_BLACK
        np.write()
        time.sleep(0.01)

# setup for controll NeoPixel
np_pin = Pin(NEO_PIXEL_PANEL_PIN,Pin.OUT)
np = NeoPixel(np_pin, SIZE_OF_PANEL)

# loop
while True:
    np_clear(np)
    np_led_runner(np, SIZE_OF_PANEL)
  
np_clear(np)


#
#
