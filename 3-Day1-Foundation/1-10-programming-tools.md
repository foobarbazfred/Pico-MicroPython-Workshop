# 1-10 プログラミングツールの紹介

## ターミナルソフトの利用、IDEの利用
MicroPythonのプログラミング方法として以下2種類挙げられます。
1. マイコンボード上でREPLによる試作と評価を中心に行う。確定したソースコードをファイルとして保存する。
2. 統合開発環境(IDE)を用いてソースコードを作成、ある程度完成したプログラムをマイコンボード上でテストする。

(1)REPLによる評価を中心とするのは、新しいセンサを使ってみる、ドライバを試作するといった試行錯誤を行う場合に有効です。
(2)IDEによるソースコード開発は、規模の大きいソフトウェアを開発する場合に適しています。

### ターミナルソフト：TeraTerm
(1)のREPL中心の操作としてよく使われるのはTera Term等のターミナルソフトです。Raspberry Piの環境にupysh.pyを入れておけば、Unix環境でshellを使う感覚でREPL環境で対話的にファイル操作や作成が可能になります。<br>
<img src="assets/screen_tera_term.png" width=600>

### IDE（その１）： Thonny
(2)のソースコード試作中心の場合、よく使われるのはThonnyと思います。Thonnyは統合開発環境であり、コーディング以外にMicroPythonからの出力を表示し、さらに、グラフ化機能も実装されています。<br>
<img src="assets/screen_thonny_chk_firm.png" width=600>

### IDE（その２）： VSCodeとMicroPico Extensionの組み合わせ
VSCodeに対して、MicroPython用の拡張機能MicroPicoを組み合わせることで、VSCodeでコード作成、マイコンボードにプログラムを転送して実行することができます。Copilotと共同開発したり、Git上のレポジトリと連携してコード作成する場合、VSCode+MicroPico Extensionの組み合わせで開発するのが良いと思われます。<br>
<img src="assets/screen_thonny_chk_firm.png" width=600>


### メンテナンスツール(CLI)： mpremote
複数のファイルのバックアップや更新作業を行いたい時、IDE等で１ファイルずつマイコンとの間でバックアップ、更新を行うのは手間がかかります。このような場合、メンテナンスツールを使うと、作業が自動化できます。
MicroPython のリモート制御: mpremote<br>
https://micropython-docs-ja.readthedocs.io/ja/latest/reference/mpremote.html#micropython-remote-control-mpremote

#### mpremote コマンド例
RP2のFlash上に実現されているファイルシステム内の/lib配下のファイルを一覧表示
```
$ python3 -m mpremote connect /dev/ttyS17  fs ls :/lib
ls :/lib
        3164 I2C_LCD.py
        6536 LCD_API.py
        1448 hc_sr04.py
           0 mfr522.py
       16758 mfrc522.py
        5250 mpu6050.py
         428 mylib.py
           0 neopixel.pyb
        3009 neopixel2.py
        9959 sdcard.py
        2824 upysh.py
```
```
   for file in  I2C_LCD.py LCD_API.py hc_sr04.py mfrc522.py mpu6050.py mylib.py neopixel2.py sdcard.py upysh.py 
do
  echo $file
  echo "python3 -m mpremote connect /dev/ttyS17  fs cp :/lib/$file  ./lib/$file"
  python3 -m mpremote connect /dev/ttyS17  fs cp :/lib/$file  ./lib/$file
done   
```
一括転送の例
```
python3 -m mpremote connect /dev/ttyS17  fs cp -r  ./lib  :/lib
```

### MicroPython用Shell upysh
Pico2W上のFLASH領域はMicroPython用のファイルシステムとして扱えます。Unixのshellコマンドのように、REPL環境において、ファイル一覧(ls)、ディレクトリ作成(mkdir)、ファイル作成(newfile)が行えるシェル相当のツールも利用可能です。upyshと呼ばれます。upyshはビルドインモジュールではないので、別途インストールが必要です。
shellコマンドを使えるようにするにはupysh (MicroPython Shell)をインストールします。ネットワークが接続済みであれば、mipコマンドでモジュールをインストールできます。<br>

REPLによる操作 (mipを使うにはPico2Wがネットワーク接続されている必要があります)
```
import mip
mip.install('upysh')
```
```
from upysh import *

To see this help text again, type "man".

upysh commands:
clear, ls, ls(...), head(...), cat(...), newfile(...)
cp('src', 'dest'), mv('old', 'new'), rm(...)
pwd, cd(...), mkdir(...), rmdir(...)

MicroPython v1.26.1 on 2025-09-11; Raspberry Pi Pico 2 W with RP2350
Type "help()" for more information.
```
```
>>> ls
    <dir> lib
      745 boot.py
2,488k free

>>> ls('lib')
    <dir> umqtt
     2996 I2C_LCD.py
     6535 LCD_API.py
      745 ssl.mpy
     1645 upysh.mpy
     2824 upysh2.py
2,488k free
```
upyshは便利なツールですがThonnyとは相性が悪いようで、upyshをimportしたままにすると、ThonnyのShellコマンドの応答が不安定になります。ファイル操作が必要な時だけupyshをimportし、その時は、ThonnyではなくTere Termをお使いください。

### 参考資料
- Thonny; Python IDE for beginners
  - https://thonny.org/ 
- MicroPico Visual Studio Code Extension (aka Pico-W-Go)
  - https://marketplace.visualstudio.com/items?itemName=paulober.pico-w-go
- MicroPython公式ドキュメント；MicroPython のリモート制御: mpremote
  - https://micropython-docs-ja.readthedocs.io/ja/latest/reference/mpremote.html#micropython-remote-control-mpremote
- MicroPython libraries 
  - https://github.com/micropython/micropython-lib/tree/master/micropython
- GitHub: upysh.py
  - https://github.com/micropython/micropython-lib/blob/master/micropython/upysh/upysh.py
