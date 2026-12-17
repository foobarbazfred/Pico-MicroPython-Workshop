# 4-40 RP2をWebServerとして動かす

MicroPythonにはSocketモジュールが存在しており、RP2をWebServerとして稼働させることができます。


## デザインパターン：パターン６

|パターン名|構成図|特徴|
|--|--|--|
|パターン６：Webサーバ機能を持つマイコン|<img src="assets/design_ptn_06.png" width=500><br>注：この図の矢印はネットワークの接続方向を示しています|・Webサーバによりブラウザから閲覧可能<br>・同一LAN内から複数メンバが出力結果参照可<br>・努力次第でグラフ化可能(手作り)<br>・努力次第でブラウザからマイコン配下の機器制御可能(手作り)|

[パターン一覧](4-1-design-pattern.md#%EF%BC%96%E7%A8%AE%E9%A1%9E%E3%81%AE%E3%83%87%E3%82%B6%E3%82%A4%E3%83%B3%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A8%E7%89%B9%E5%BE%B4)

以下はMicroPython公式ドキュメントで紹介されている簡単なWebServerの例です。

https://docs.micropython.org/en/latest/esp8266/tutorial/network_tcp.html#simple-http-server

80番ポートでTCPソケットをListenしています。パソコンのWebブラウザから、Pico2WのIPに対して、例えば、http://192.168.10.100:80 等のURLでアクセスすることで、MicroPython(Pico2W)はTCPのセッションを確立させ、GPIO Pinの状態を取得してHTMLを作成し、Webブラウザに返却します。ESP8266用のデモソースですが、Pico2Wでも動かすことができます。

```
import machine
pins = [machine.Pin(i, machine.Pin.IN) for i in (0, 2, 4, 5, 12, 13, 14, 15)]

html = """<!DOCTYPE html>
<html>
    <head> <title>ESP8266 Pins</title> </head>
    <body> <h1>ESP8266 Pins</h1>
        <table border="1"> <tr><th>Pin</th><th>Value</th></tr> %s </table>
    </body>
</html>
"""

import socket
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]

s = socket.socket()
s.bind(addr)
s.listen(1)

print('listening on', addr)

while True:
    cl, addr = s.accept()
    print('client connected from', addr)
    cl_file = cl.makefile('rwb', 0)
    while True:
        line = cl_file.readline()
        if not line or line == b'\r\n':
            break
    rows = ['<tr><td>%s</td><td>%d</td></tr>' % (str(p), p.value()) for p in pins]
    response = html % '\n'.join(rows)
    cl.send('HTTP/1.0 200 OK\r\nContent-type: text/html\r\n\r\n')
    cl.send(response)
    cl.close()
```

実際にPico2Wで動かした画面は以下の通りです

<img src="assets/RP2_as_WebServer.png" width=600>

ブラウザで状態を表示するだけではなく、LEDの点灯制御等もできるようにすることも可能です。
下記のソースでは、３種類のURLを実装しています。(IPは例です。研修でお使いのRaspberry Pi Pico 2 Wに割り当てられたIPで置き換えてください)。
- http://192.168.10.100:80
  - Raspberry Pi Pico 2 WのGPIO/LEDの状態表示 
- http://192.168.10.100:80/status
  - Raspberry Pi Pico 2 WのGPIO/LEDの状態表示 
- http://192.168.10.100:80/control
  -  Raspberry Pi Pico 2 WのGPIO/LEDの状態変更

GPIO/LEDの状態表示に加え、On/Off制御も可能です。<br>
<a href="src/web_server/rp2_webserver.py">Raspberry Pi Pico 2 WをWebServerとして動作させるソース</a><br>
file : [src/web_server/rp2_webserver.py](src/web_server/rp2_webserver.py)

<img src="assets/RP2_as_WebServer_kai.png" width=400><br>

Wi-Fiに接続したPico2WにどのIPが割り当てられているか？は以下の操作で確認することができます。
```
print(sta.ifconfig())
```
下記は実行した例です。Pico2Wには、192.168.10.32が割り当てられていることが分かります。
```
>>> print(sta.ifconfig())
('192.168.10.32', '255.255.255.0', '192.168.10.1', '192.168.10.1')
```
割り当てIPの情報は、シリアルコンソールやThonnyからCtl+DでMicroPythonに対してソフトウェアレベルの再起動をかけると起動時にもコンソールに表示されます。

### ご参考
- 本テキストでは、MicroPython の組み込みモジュールを使ってWebServerを実現しています。外部ライブラリのmicrodotフレームワークを活用するともう少し短いコードでWebServerを実現できそうです。
  - microdotのサイト：https://microdot.readthedocs.io/
  - https://github.com/miguelgrinberg/microdot
- プリミティブなHTMLでページを記述しているため、ブラウザ上に表示されるウエブページは簡素なものですが、JavaScriptを活用してデザインを工夫すると見栄えが良くなります。 
