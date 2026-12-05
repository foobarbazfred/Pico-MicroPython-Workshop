# NiceGUI+Python+MQTT ClientによるDashboard実装

きれいなGUI画面を作るのは大変ですが、StreamlitやNiceGUI等のモジュールを活用することで、見栄えのよいDashboardが比較的簡単に実現できます。IoT プラットフォームを契約して利用する場合基本的に有償となりますが、自作すればコストはほぼ０円です。

NiceGUI + Pythonによる自作dashboardの表示例<br>
<img  src="https://github.com/user-attachments/assets/02c3e94c-6a0c-4b43-bfc6-7105a309ede0"  width="600"  />


### 自前でIoTダッシュボードを構築する (NiceGUI編)
- Streamlit, NiceGUI等を使ってIoTダッシュボードが自作できます。
- Python+NiceGUI(Streamlit)を使ってWebServiceを試作し、PCかRPi上でWebServiceを稼働させます。
- NiceGUI/Streamlitの場合Widgetが用意されており、画面構築は比較的容易です。(VisualProgrammingよりは手間)
- 自分で実装するので自由度が高く、表示対象データの特性にグラフを最適化することができます。
- セキュリティの観点から、試作したWebServiceをインターネット上で公開するのは不可です。同一ネットワーク内（ローカルネットワーク）からの利用に留めるべきと思います。
- IoTプロトタイプ試作の学習に向きます。理由は以下
   - センサ→マイコン(RP2W)→MQTTブローカ→IoTダッシュボード自作(onPC/RPi)というIoTシステムの試作を通してシステム設計開発を学べる


### ソース一式
- NiceGUIを用いたdashboard 構築　Pythonソース<br>[dashboard_nicegui.py](src/mqtt_dashboard/dashboard_nicegui.py)

上記ソースは生成AIに自動作成してもらった例です。一部修正を入れています。Raspberry Pi(Linuxが動く版)やWSL内のUbuntuで実行してください。実行に際して、NiceGUIパッケージが必要です。

#### ご参考
Pythonを使う際は、仮想環境（venv）を作成して仮想環境に切り替えてからインストールされることをお勧めします。
```
python3 -m venv .venv
source .venv/bin/activate
```
パッケージインストール例
```
python -m pip install nicegui
python -m pip install paho-mqtt
```
Python仮想環境を終了するには以下コマンド
```
deactivate
```
