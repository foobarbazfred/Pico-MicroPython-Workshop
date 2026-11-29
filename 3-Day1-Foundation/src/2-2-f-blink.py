#
# file:2-3-f-blink-on-board.py
# 概要: ボード上のLEDを点滅させるプログラム
#
from machine import Pin
import time

# setup for LED Pin
led = Pin('LED', Pin.OUT)

# loop; LED blink
while True:
    led.on()
    time.sleep(1)
    led.off()
    time.sleep(1)
