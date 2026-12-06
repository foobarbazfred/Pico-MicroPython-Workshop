# 研修用教材とドキュメント類
## 使用教材
- マイコンボードはRaspberry Pi Pico 2 W (略称：Pico2W)を使用します(本資料中、RPI Pico,  RP2等と記載している所があります。本研修で使うマイコンボードは、Pico2W のみです)
   - https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html
- プログラミング言語はMicroPythonです(MicroPythonをベースに改良されたCircuitPythonもありますが今回は使いません)
- マイコンボード、ブレッドボード、センサ類一式がキットとしてまとめられたFREENOVE社のStarter Kitを使用します。表示装置として、LCD、LED、NeoPixel、センサとして空気質センサ、距離センサ等が含まれます。
   - https://store.freenove.com/products/fnk0058
- キットを使う上でのマニュアル類は以下（FREENOVE社提供）
   - https://docs.freenove.com/projects/fnk0058/en/latest/fnk0058/codes/Python.html
   - https://github.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/blob/master/Python/Python_Tutorial.pdf (PDF)
- キットに対応するドライバ類は以下
   - https://github.com/Freenove/Freenove_Ultimate_Starter_Kit_for_Raspberry_Pi_Pico/tree/master/Python

## 追加教材
FREENOVE社のStarter Kitでは少し足りないため下記パーツを追加しています
1. 温湿度センサ；M5Stack用 温湿度CO2センサ（SCD41）
   - 理由：IoTの基本として、空気質の計測が挙げられる。キット一式の中のセンサでもいいのだが、通信バスがI2Cでないのと、CO2を計測したいので、センサを追加したい
2. 村田製作所製の圧電サウンダ―
   - 理由：FREENOVE社のStarter Kitにも圧電サウンダ―が入っていますが、テストで使っているとショートしてしまったようであり、信頼性の高い村田製作所製に置き換え
3. SDカードとSDカードスロット
   - 理由: 大規模ストレージの取り扱いを課題に含めたい(講義するかどうかはセミナーの進み具合による）

## ファイル共有の仕組み
２日目は実際に手を動かして試作していただく。チーム構成としたい。この時、チームメンバでプログラムや設計書を共有できる仕組みが必要。大学様のネットワーク次第ですが、大学構内ネットワークの縛りがなければGoolgeDrive上等で共有するのも可能

## 参考資料
- MicroPython言語仕様書
  - https://micropython-docs-ja.readthedocs.io/ja/latest/
- https://www.raspberrypi.com/documentation/microcontrollers/micropython.html
- https://github.com/micropython/micropython
- https://github.com/micropython/micropython-lib
- https://github.com/adafruit/circuitpython
- https://micropython-docs-ja.readthedocs.io/ja/latest/library/machine.I2S.html
- Product Information Portal (RP2350)
  - https://pip.raspberrypi.com/categories/1214-rp2350/ 
- PDF形式ドキュメント
   - Raspberry Pi Pico-series Python SDK（MicroPythonによるプログラミング解説書(Raspberry Pi財団)） 
     - https://datasheets.raspberrypi.com/pico/raspberry-pi-pico-python-sdk.pdf
   - Get started with MicroPython on Raspberry Pi Pico (子供向けに書かれたRpi Pico/MicroPython 入門書(Raspberry Pi財団))
     - https://github.com/raspberrypipress/released-pdfs/blob/main/get-started-with-micropython-raspberry-pi-pico.pdf
   - https://files.seeedstudio.com/wiki/Grove_Shield_for_Pi_Pico_V1.0/Begiinner%27s-Guide-for-Raspberry-Pi-Pico.pdf
   - https://docs.freenove.com/projects/fnk0058/en/latest/fnk0058/codes/Python.html
   - Pico2W ボードの回路図
      - https://datasheets.raspberrypi.com/picow/pico-2-w-schematic.pdf
   - RP2350 Datasheet (Pico2Wに搭載されているマイコン、RP2350の仕様書) 
      - https://pip-assets.raspberrypi.com/categories/1214-rp2350/documents/RP-008373-DS-4-rp2350-datasheet.pdf
 - sample source
   - https://github.com/miketeachman/micropython-i2s-examples/blob/master/examples/play_wav_from_sdcard_blocking.py
   - https://github.com/wendlers/micropython-mfrc522/tree/master
- MicroPython Source Code
   - https://github.com/micropython/micropython/tree/master

※ README_ja.mdがマスタ
