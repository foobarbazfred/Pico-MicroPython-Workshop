# 基礎編（１日目）

### 基礎１：マイコンについて、Pythonについて、MicroPythonについて

  - センサを活用したプロト開発、IoTプロト開発に向けて
     - [マイコンを使ってどのようなシステムが作れるか](1-1-mcu-applications.md)
     - [マイコンを使うメリット](1-1-5-why-mcu.md)
     - [扱うデータとプログラムの基本構造](1-2-data-and-program-structure.md)
     - [マイコン用アプリ開発の流れ](1-3-software-development-flow.md) 
  - マイコン基礎
    - [主要マイコン(マイコンボード)紹介）](1-4-board.md)
    - [マイコン用プログラミング言語](1-5-programming-languages.md)
       - [MicroPython/Python復習](1-6-micropython-summary.md)
  - マイコンボードのセットアップ、接続方法
    - [簡単なブロック図(Raspberry Pi Pico 2 W (RP2350))](1-7-rp2350-summary.md)
    - Raspberry Pi Pico 2 W (略称 Pico2W) ボードの説明
      - <https://micropython-docs-ja.readthedocs.io/ja/latest/rp2/quickref.html#quick-reference-for-the-rp2>
    - [ボードへの電源供給方法](1-8-powersupply.md)
    - [マイコンボードにMicroPythonを焼く方法](1-9-board-setup.md)
    - [開発環境セットアップ、ツール類紹介、ファイル転送](1-10-programming-tools.md)
  - MicroPythonプログラミング
     - [MicroPython概要](1-6-micropython-summary.md)
        - ライブラリ活用(ライブラリ管理ツールによるモジュールインストール)
        - マイコン用プログラム開発のために標準のPython(CPython)から拡張されている部分（ソフトとハードを合わせて説明）
     - [プログラミングの方法](1-11-how-to-programming.md) 
     - [REPLを活用したボトムアッププログラミング](1-12-repl-bottom-up.md)
### 基礎２：Input/Outputの基礎/Digital/Analog(PWM)
  - [LED 点滅プログラム（通称Lチカ）(GPIO利用)](2-2-blink.md)
  - 参考：[配線が要らない最もシンプルなLED点滅](2-3-simple-blink.md)
  - [GPIO アナログ入力  AD変換　ボリューム(可変抵抗)入力](2-4-analog-value.md)
  - DigitalでAnalogを表現する-> PWM(Pulse Width Modulation)を使う
    - [PWMの説明、PWMを使ってLEDの明るさ調整(DUTYを変える)](2-5-PWM.md)
    - [PWMを使ってサーボモータ制御(DUTYを変える)](2-6-servo-control-by-PWM.md)
    - [PWMを使って音再生(周波数を変える)](2-7-beep-by-PWM.md)
    - 参考：[PWMとモータドライバを使ってモータ回転制御(DUTYと出力ピンを変える)](2-8-motor-control-by-PWM.md)
  - 演習：GPIO AD/DA変換（全部はできないの選択）
    - [ボリュームで光の明るさが変わる](2-5-PWM.md#%E3%83%9C%E3%83%AA%E3%83%A5%E3%83%BC%E3%83%A0%E3%81%AE%E5%9B%9E%E8%BB%A2%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3>%81%A6led%E3%81%AE%E6%98%8E%E3%82%8B%E3%81%95%E3%82%92%E8%AA%BF%E6%95%B4)
    - [ボリュームでサーボモータの角度が変わる](2-6-servo-control-by-PWM.md#%E3%83%9C%E3%83%AA%E3%83%A5%E3%83%BC%E3%83%A0%E3%81%AE%E5%9B%9E%E8%BB%A2%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3%81%A6%E3%82%B5%E3%83%BC%E3%83%9C%E3%83%9B%E3%83%BC%E3%83%B3%E3%82%92%E5%8B%95%E3%81%8B%E3%81%99)
    - [ボリュームで音の周波数が変わる](2-7-beep-by-PWM.md#%E6%BC%94%E7%BF%92%E3%83%9C%E3%83%AA%E3%83%A5%E3%83%BC%E3%83%A0%E9%80%A3%E5%8B%95%E3%81%97%E3%81%A6%E9%9F%B3%E3%81%AE%E5%91%A8%E6%B3%A2%E6%95%B0%E3%81%8C%E5%A4%89%E3%82%8F%E3%82%8B)
    - 参考：ボリュームとモータドライバでDCモータ制御(紹介のみ)
  - 発展：フルカラーLED(NeoPixel）でアナログを表現する
    - [DigitalでAnalogを表現する-> フルカラーLED (NoePixel)を使う](2-9-NeoPixel.md)
    - ボリュームでNeoPixelの色が変わる
### 基礎３：周辺機器との接続方法、デバイス活用
  - マイコンに接続できる周辺機器
    - [センサ紹介、センサの使い方(データの取得方法)](3-1-sensors.md)
  - [マイコンと周辺機器との通信インタフェース(I2C, SPI, UART)](3-2-serial-bus.md)
    - [I2Cについて](3-3-I2C-bus.md)
    - [SPIについて](3-4-SPI-bus.md)
    - センサや周辺機器を簡単に制御できるドライバ
  - 入力装置
    - センサ接続　(接続バス　I2C) , デバイスを制御する方法（ドライバ）
      - [CO2センサ(I2C接続)](3-6-CO2-sensor.md)
      - [モーションセンサ(I2C接続)](3-7-motion-sensor.md)
      - [距離センサ(デジタル2線)](3-8-distance-sensor.md)
      - 参考：[人感センサ（デジタル1線）](3-9-pir-sensor.md)
      - 参考：[GPS（UART接続）](3-10-GPS.md)
    - 参考：[CMOSイメージセンサ(カメラ)](3-11-CMOS-camera.md)
  - 出力装置
    - [キャラクタディスプレイ（I2C接続）](3-20-LCD-display.md)
    - 参考：[グラフィックディスプレイ(SPI接続)](3-21-graphic-display.md)  
    - 発展：[DAC(PCM5100A)による音再生(I2S接続)](3-31-sound-player-pcm5100a.md) (補講３と共通)
    - 参考：[M5StickC Plus用 Speaker 2 Hat(DAC(MAX98357))による音再生(I2S接続)](3-32-sound-player-max98357.md)
  - 記憶装置
    - 発展：[SDカードの利用(SPI接続)](3-40-SD-card.md)
  - 演習：センサ活用事例（全部はできないので選択）
    - 温湿度等の空気質測定結果をLCDに表示
    - [モーションセンサで得られた加速度をLCDに表示](3-7-motion-sensor.md#%E6%BC%94%E7%BF%92%E3%83%A2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%BB%E3%83%B3%E3%82%B5%E3%81%A7%E5%BE%97%E3%82%89%E3%82%8C%E3%81%9F%E5%8A%A0%E9%80%9F%E5%BA%A6%E3%82%92lcd%E3%81%AB%E8%A1%A8%E7%A4%BA)
    - [空気質の情報をLCDに表示](3-6-CO2-sensor.md#%E6%BC%94%E7%BF%92lcd%E3%82%92%E4%BD%BF%E3%81%A3%E3%81%A6%E7%A9%BA%E6%B0%97%E8%B3%AA%E3%82%92%E8%A1%A8%E7%A4%BA)
    - [障害物との距離をLCDに表示](3-8-distance-sensor.md#%E6%BC%94%E7%BF%92%E5%AF%BE%E8%B1%A1%E7%89%A9%E3%81%BE%E3%81%A7%E3%81%AE%E8%B7%9D%E9%9B%A2%E3%82%92%E8%A8%88%E6%B8%AC%E3%81%97%E3%81%A6lcd%E3%81%AB%E8%A1%A8%E7%A4%BA%E3%81%99%E3%82%8B)
      - 障害物との距離をLCDと音で表現
    - 距離センサで得た距離に連動して再生中の音の周波数を上下させる（[デジタル版テルミン](https://github.com/foobarbazfred/Pico-MicroPython-Workshop/blob/main/4-Day2-Practical/digital-Theramin.md)）
      
### 基礎４：インターネット接続、Web API利用, MQTT利用
  - [通信機能を活かしたアプリケーションのデザインパターン](4-1-design-pattern.md)
  - [インターネット接続(Wi-Fi接続)  NTP接続](4-2-WiFi-setup.md)
  - WebAPIと接続して情報取得
    - [指定した場所の天気情報を天気予報サイトから取得](4-10-web-API.md)
    - [いろんな情報取得用WebAPI](4-10-web-API.md#%E3%81%9D%E3%81%AE%E4%BB%96api%E6%83%85%E5%A0%B1%E3%82%92%E5%8F%96%E5%BE%97%E3%81%A7%E3%81%8D%E3%82%8B%EF%BD%81%EF%BD%90%EF%BD%89)
  - MQTTによるメッセージ送受信
    - [MQTTサービスを使う](4-20-MQTT-service.md)
    - [MQTT メッセージ送信](4-21-MQTT-publish.md)
    - [MQTT メッセージ受信](4-22-MQTT-subscribe.md)
      - MQTTメッセージ受信機能を使ったPico2W遠隔操作   
  - [IoT プラットフォームの利用](4-30-IoT-PF.md)
  - [Pico2W上でWebServer構築、ブラウザ上でWidget表示](4-40-web-server.md)（補講３と共通）
  - 演習：インターネット活用アプリ試作
    - 気象情報提供APIにアクセス、天気情報を得てLCDに表示、サーボで天気（雨・曇り・晴）や気温を示す
    - 遠隔地のPico2Wをリモート操作 (SWやVRで先方のLEDやNeoPixelを光らせる 等)
  - 参考：IoT PF活用、ビジュアル化
    - IoT PFにデータをアップロード、計測データ見える化

## 時間がある場合の補講

- 補講１：MicroPythonの性能、チューニング、リソース管理
  - [性能の考え方、性能改善のアプローチ](sup-1-1-speed-of-emb-system.md) 
  - [MicroPythonの実行性能を上げる方法](sup-1-2-mpy-perf.md)
  - [MicroPythonとC言語の性能差](sup-1-3-mpy-vs-c-perf.md)
  - Heapメモリの管理（無節操に使うとMemory Exceptionでプログラムが中断(MicroPythonが落ちる?)）、作って良い配列の最大サイズは？(Heap
    メモリサイズの1/3を上限とするのが無難。その理由は？)
- 補講２：PIO...MicroPythonの遅さをハードウェアでカバーする
  - PIO(Programming IO Interface)とは何か、目的、用途
  - [内部構造](https://github.com/foobarbazfred/micropython/blob/main/rp2350_pio/README_ja.md)
  - [PIO学習パス](https://github.com/foobarbazfred/learn-rp2350-pio/blob/main/how_to_learn_pio_ja.md)
  - [PIOサンプルコード集](https://github.com/foobarbazfred/micropython/blob/main/rp2350-pio/samples/README_ja.md)
  - 使い方
    - [簡単なLチカ、SW入力](https://github.com/foobarbazfred/learn-rp2350-pio)
    - DMAを併用することでデータストリームの高速転送が可能
    - 参考：MEMS MIC(データフォーマットPDM)のデータをロス無しでメモリに取り込む
    - 参考：[MQTTで情報共有する早押し対戦ゲーム](https://github.com/foobarbazfred/mqtt-rendaoh-2025)
    - 参考：[MEMS MICで犬笛を集音してSWを動かす（試作段階）](https://github.com/foobarbazfred/micropython/blob/main/rp2040-pio/samples/dog-whistle-switch/dog-whistle-switch.py)
  - [PIO命令セット](https://github.com/foobarbazfred/micropython/blob/main/rp2350_pio/instruction_ja.md) 
- 補講３：地味なマイコンを華やかにする　表示装置、入力装置の工夫
    - [センサデータを視覚的に表示する方法](sup-3-dataviewer.md)
      - [IoT PF(ThingsBoard)によるダッシュボード](sup-3-1-dashboard-thigsboard.md)
      - [Node-REDによるダッシュボード](sup-3-2-dashboard-node-red.md)
      - [Pico2W上でWebServer構築、ブラウザ上でWidget表示](4-40-web-server.md)(基礎４と共通) 
      - [Python+NiceGUIによるオリジナルダッシュボード](sup-3-4-dashboard-nicegui.md)
      - [Thonnyのグラフ描画機能を使う](sup-3-5-plot-by-Thonny.md)
    - 音楽や音声を再生する
      - 音声合成LSIを利用(UART接続で発話できる)
        - 参考：[音声合成LSI；「AquesTalk pico LSI」による発話](https://github.com/foobarbazfred/micropython/blob/main/sound/voice-synth-atp3012/README.md)
      - I2Sによる音声再生
        - [DAC(PCM5100A)による音声再生(I2S接続)](3-31-sound-player-pcm5100a.md)(基礎４と共通)
        - 参考：再生したい音声データをSDに保存、SDから読み込みながらI2Sバス経由でDACに送信(データ形式は非圧縮のRAWデータ(MP3ではなく、WAVやPCM等)) 
      - [DVIでDigitalTVに接続、グラフィック表示](https://github.com/foobarbazfred/micropython/tree/main/rp2350-hstx)
- 補講４：マイコンとクラウドサービスとの連携
- 補講５：マイコンでAI技術をどう活用するか
  - 活用できるAIの技術とは
  - どのようにマイコンで活用するか
    - [要件分析、試作等、開発段階でのAI活用](sup-5-1-AI-assisted-development.md)
    - [AIと連携したアプリケーションの開発](sup-5-embedded_ai_ja.md)
      - WebAPIによるCloud上のAIとマイコンを連携させる
      - マイコンにAIを組み込む、Edge AI化（マイコン上で学習済み小型モデルを走らせる）
      - マイコンとAI化されたデバイスを接続する
        - 画像認識機能を持つAIカメラの活用(HuskyLens等)
        - [AIカメラを活用したプログラミング教育](https://github.com/TomoniCodeAcademy/AI-Camera) (Lego内のMiroPythonからAIカメラを制御、顔認識やライン抽出機能を活用）
      - PC上で画像認識まで行い、MQTT経由でマイコンに伝える  (GoogleのMediaPipeを利用)
        - [PCのカメラに向かって手をかざす、手の位置とグーパーを判定してMQTT Publishするサンプルコード](https://github.com/foobarbazfred/Pico-MicroPython-Workshop/blob/main/4-Day2-Practical/src/hand_gesture.html)

※README_ja.mdがマスタ
#### 補足
- リスト中、参考：と書いている項目は、十分テストできていない、または全員分のパーツがないため、紹介に留める章です。未テストの場合はその旨記載しています
- 発展：と書いている項目は、時間があれば説明、演習する章です
