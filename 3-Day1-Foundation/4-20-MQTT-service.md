# 4-20 MicroPythonでMQTTサービスを使う

## MQTT概要
MQTT(Message Queuing Telemetry Transport)を使うことで、複数拠点に配置したセンサデータの収集や、家庭内に設置した機器を遠隔から制御するアプリケーションが容易に実現できます。
<img src="assets/about_MQTT.png" width=1200>

記事を発行するPublisherに加え、記事を受け取るSubscriberも実現可能です

## MQTT ブローカ

MQTTサービスを使うためには、MQTTメッセージを中継してくれるMQTTブローカが必要になります。通信する範囲がローカルネットワーク内で収まるのであれば、ラズパイ等にMQTT ブローカを構築することが可能です。インターネットを介して遠隔地とメッセージを送受信するには、インターネット上で運用されるMQTTブローカが必要です。
インターネット上で無料で運用されているMQTTブローカは複数ありますが、今回は比較的遅延の少ない、EMQXのPublicMQTTブローカを用います。<br>
<img src="assets/MQTT_Broker_EMQX.png" width=600>

## 無料で使えるMQTT ブローカ

使いやすいMQTTブローカを整理します。いずれも無料で使えるPublic MQTT Brokerが提供されています。一般公開されているMQTT Brokerなので、誰もがPublis/Subscribeできます。Subscribeの条件が成立すれば、自分が発行したメッセージを他人が購読する場合もあります。秘匿性の高いメッセージを配信する場合はPrivate MQTT Brokerを使ってください。

| サービス名 | 特徴　| URL |
|--|--|--|
|HiveMQ|無料で使えるPublic MQTT Brokerサービスがあります|https://www.mqtt-dashboard.com/|
|EMQX|無料で使えるPublic MQTT Brokerサービスがあります|https://www.emqx.com/ja/mqtt/public-mqtt5-broker|
|Shiftr.io|無料で使えるPublic MQTT Brokerサービスがあります<br>アカウント登録することでPrivateなMQTT Brokerが無料で利用できます(Basic Planは0円) <br>Dashboardサービスがあり、Publisher/Describer間の通信状況をGUIで確認することができます|https://www.shiftr.io/cloud|

## MicroPythonで使えるMQTTライブラリ

MicroPython 用のMQTTライブラリも存在し、MQTTを活用したアプリケーションを簡単につくることができます。
MicroPython用MQTTライブラリはリポジトリに登録されており、MicroPythonのMIPによりネットワーク経由でインストールすることができます。
1. まずmipモジュールをインポートします(REPL)
```
import mip
```
2. mip.install()関数を用いてumqtt.simpeをインストールします
```
mip.install('umqtt.simple')
```
上記操作によりMicroPythonのFlash(ファイルシステム)にumqtt.simpleがインストールされます。
以下は実行結果です
```
>>> import mip
>>> dir(mip)
['__class__', '__name__', 'const', '__dict__', '__file__', '__path__', 'sys', '_CHUNK_SIZE', '__version__', '_check_exists', '_chunk', '_download_file', '_ensure_path_exists', '_install_json', '_install_package', '_rewrite_url', 'allowed_mip_url_prefixes', 'install', 'requests']
>>> mip.install('umqtt.simple')
Installing umqtt.simple (latest) from https://micropython.org/pi/v2 to /lib
Copying: /lib/ssl.mpy
Copying: /lib/umqtt/simple.mpy
Done
```
もしupyshライブラリが利用可能であれば、ls()関数によりファイルの存在が確認できます。
インストールによりファイルが置かれたか確認します。以下の操作により、 Flash上のファイルシステム内に、`/lib/umqtt/simple.mpy` が置かれたことが分かります
```
>>> ls('lib')
    <dir> umqtt
      745 ssl.mpy
     2824 upysh.py
2,504k free
>>> ls('lib/umqtt')
     2529 simple.mpy
2,504k free
```
upyshライブラリが未導入の場合、'os.listdir(')関数を使うとファイルシステム上のファイルを確認することができます。下記のように、`os.listdir()`関数を使うことで、/lib/umqttフォルダ配下に、simple.pyファイルがインストールされたことが分かります。
```
>>> import os
>>> os.listdir('/lib')
['I2C_LCD.py', 'LCD_API.py', 'hc_sr04.py', 'mpu6050.py', 'mylib.py', 'scd41.py', 'ssl.mpy', 'umqtt']
>>> os.listdir('/lib/umqtt')
['simple.mpy']
```


