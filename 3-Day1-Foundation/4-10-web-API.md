# 4-10 WebAPIを使って情報取得

## Internet上のWebService

Internet上にはいろんなWebAPIが存在し、いろんなサービスを提供しています。無料で使えるサービスや、有料のサービスもあります。マイコンによるWebAPI活用の事例として、生活に役立つ情報を提供しているWebAPIを呼び出し、情報を提示したり、得られた情報に基づいて家電機器を最適に制御することが考えられます。

## デザインパターン；パターン５

|パターン名|構成図|特徴|
|--|--|--|
|パターン５：インターネット上のWebService(WebAPI)と連携、サービスを利用して情報を取得する(HTTP GET)|<img src="assets/design_ptn_05_get.png" width=500>|・マイコン側がWebClientとなりインターネット上のWebAPIと接続<br>・WebAPIから情報を取得<br>・WebAPIを活用することでマイコンの機能を補完できる|

[パターン一覧](4-1-design-pattern.md#%EF%BC%96%E7%A8%AE%E9%A1%9E%E3%81%AE%E3%83%87%E3%82%B6%E3%82%A4%E3%83%B3%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A8%E7%89%B9%E5%BE%B4)

## WebAPIの例；openweather

WebAPIの一例として世界の気象情報を取得できるOpenWeatherというサービスを紹介します。サイトのURLは以下です

https://openweathermap.org/

OpenWeatherでは、地点を指定してAPIを呼び出すことで地点の気象情報を得ることができます。気象情報を取得する以外に、＃＃、＃＃、＃＃等の情報が取得できます。使い方は、まずOpenWeatherのサイトにアカウントを登録し、APIを利用するための鍵を発行します。生成されたAPI鍵を用いて目的に応じたAPIにアクセスします。例えば、地点（緯度、経度）を指定して天気を取得する場合は以下となります。ここでAPI鍵は仮に12345678abcdefg とします
```
https://api.openweathermap.org/data/2.5/weather?latitude=35.738361&longitude=139.461611&appid=12345678abcdefg
```
latitude=35.738361&longitude=139.461611とは、職業大の正門の位置です

例えば、CURLコマンドを使ってアクセスすると以下の情報が得られます。（鍵は置換しています）。&が別の意味で解釈される場合があり、クオート等でURLを囲ってください。

```
$ curl  'https://api.openweathermap.org/data/2.5/weather?latitude=35.738361&longitude=139.461611&appid=12345678abcdefg' | jq '.'

{
  "coord": {
    "lon": 139.4607,
    "lat": 35.7389
  },
  "weather": [
    {
      "id": 803,
      "main": "Clouds",
      "description": "broken clouds",
      "icon": "04n"
    }
  ],
  "base": "stations",
  "main": {
    "temp": 283.95,
    "feels_like": 282.86,
    "temp_min": 283.21,
    "temp_max": 285.57,
    "pressure": 1018,
    "humidity": 68,
    "sea_level": 1018,
    "grnd_level": 1008
  },
  "visibility": 10000,
  "wind": {
    "speed": 3.09,
    "deg": 270
  },
  "clouds": {
    "all": 75
  },
  "dt": 1796475726,
  "sys": {
    "type": 2,
    "id": 2009679,
    "country": "JP",
    "sunrise": 1796420207,
    "sunset": 1796455719
  },
  "timezone": 32400,
  "id": 7279570,
  "name": "Higashimurayama",
  "cod": 200
}
```
上記応答文字列中の、weather/main, weather/descriptionが現在の天候です
C-Pythonで書くと以下となります。
```
import requests
BASE_URL='https://api.openweathermap.org/data/2.5/weather'

LOCATION=(35.738361, 139.461611)

# 環境変数 OPENWEATHER_API_KEY から取得（未設定なら None）
API_KEY = os.environ.get("OPENWEATHER_API_KEY")
if not API_KEY:
  raise RuntimeError("環境変数 OPENWEATHER_API_KEY が設定されていません。")

# リクエスト送信
lat, lon = LOCATION
request_url = f"{BASE_URL}?lat={lat}&lon={lon}&appid={API_KEY}&units=metric&lang=ja"
response = requests.get(request_url)

# 結果を表示
if response.status_code == 200:
    # レスポンスをJSON形式で取得
    data = response.json()
    print("都市名:", data.get("name"))
    print("天気:", data["weather"][0]["description"])
    print("気温:", data["main"]["temp"], "C")
    print("湿度:", data["main"]["humidity"], "%")
    print("風速:", data["wind"]["speed"], "m/s")
else:
    print("エラー:", response.text)

```
上記コードを実行すると以下となります。
```
$ python3 weathertest.py
都市名: 東村山市
天気: 曇りがち
気温: 10.88 C
湿度: 68 %
風速: 2.57 m/s
```
MicroPythonでも同様にrequestsモジュールが提供されており、ほぼ同じようなソースコードでAPIを呼び出すことができます。
MicroPython版天気情報取得プログラム
```
import urequests
BASE_URL='https://api.openweathermap.org/data/2.5/weather'

LOCATION=(35.738361, 139.461611)
API_KEY='12345678abcdefg'


lat, lon = LOCATION
request_url = f"{BASE_URL}?lat={lat}&lon={lon}&appid={API_KEY}&units=metric&lang=ja"
response = urequests.get(request_url)

if response.status_code == 200:
    data = response.json()
    print("city:", data.get("name"))
    print("weather:", data["weather"][0]["description"])
    print("temp:", data["main"]["temp"], "C")
    print("hum:", data["main"]["humidity"], "%")
    print("wind:", data["wind"]["speed"], "m/s")
else:
    print("error:", response.text)
```
実行結果は以下です
```
city: 東村山市
weather: 曇りがち
temp: 10.88 C
hum: 68 %
wind: 2.57 m/s
```
APIの呼び出し時、lang=jaと設定しているので晴天と漢字で返却されています。サービス利用規約に基づき、APIキーは他人と共用できないので、皆さんがWeatherAPIを呼び出す際は、各自でAPIキーを取得してAPIを呼び出してください。

## OpenWeather APIを代理で呼び出すProxy サービス

研修用にAWS上でWeatherAPI Proxyを構築しています。WeatherAPIを利用するためのAPIキーの取得が困難な場合は、研修用のWeatherAPI Proxyをご利用ください。

研修用Weather APIのURLと呼び出し方は以下の通りです
```
https://287vqq2f1a.execute-api.ap-northeast-1.amazon.com/v1/OpenWeatherProxy?lat=<lat>&lon=<lon>&api_key=<api_key>
```
api_keyは研修の際にお伝えします。応答JSONはWeatherAPIの仕様と同じです。マイコンからの利用を想定して応答文字コードはen(English)を指定しています。

動作確認用に、Curlで実行する例は以下です。
```
API_KEY='0123aabbbccc'
URL='https://287vqq2f1a.execute-api.ap-northeast-1.amazonaws.com/v1/OpenWeatherProxy'
LAT='35.738361'
LON='139.461611'

curl "${URL}?lat=${LAT}&lon=${LON}&api_key=${API_KEY}" 
```

MicroPythonからの呼び出し例は以下です。

file : [src/4-10-web-api-weather-proxy.py](src/4-10-web-api-weather-proxy.py)
```
#
# file : src/4-10-web-api-weather-proxy.py
# 機能： WebAPI　OpenWeatherProxyを経由して、OpenWeatherが提供する天気予報を取得する
#
import urequests

BASE_URL='https://287vqq2f1a.execute-api.ap-northeast-1.amazonaws.com/v1/OpenWeatherProxy'
LOCATION=(35.738361, 139.461611)
API_KEY='0123aabbbccc'    # <<<< set api key

lat, lon = LOCATION
request_url = f"{BASE_URL}?lat={lat}&lon={lon}&api_key={API_KEY}"
response = urequests.get(request_url)

if response.status_code == 200:
    data = response.json()
    print("city:", data.get("name"))
    print("weather:", data["weather"][0]["description"])
    print("temp:", data["main"]["temp"], "C")
    print("hum:", data["main"]["humidity"], "%")
    print("wind:", data["wind"]["speed"], "m/s")
else:
    print("error:", response.text)
```
Pico2Wで実行した結果は以下です
```
city: Higashimurayama
weather: broken clouds
temp: 10.88 C
hum: 68 %
wind: 2.57 m/s
```
API KEYが正しくない場合は以下のメッセージが表示されます。
```
error: {"error": "Forbidden: Invalid API key"}
```
緯度経度はGoogleMap等を使うと正確な値を入手できます。調べたい地点の緯度経度を指定すると、WebAPIにより現在の天気が取得できます。

### その他API（情報を取得できるＡＰＩ）
- OpenMetro：天気予報WebAPI (職業大の門あたりの気象情報)
   - https://open-meteo.com/
   - ```curl 'https://api.open-meteo.com/v1/forecast?latitude=35.738361&longitude=139.461611&current=temperature_2m,relative_humidity_2m,wind_speed_10m&timezone=Asia%2FTokyo'```<br>```curl 'https://api.open-meteo.com/v1/forecast?latitude=35.738361&longitude=139.461611&current=temperature_2m,weather_code&timezone=Asia%2FTokyo'```
- 地震API
   - https://www.p2pquake.net/develop/json_api_v2/
   - ```curl https://api.p2pquake.net/v2/history```
- 飛行情報取得API
  - https://opensky-network.org/
  - 成田空港の飛行機の情報を取得する ： ```curl 'https://opensky-network.org/api/states/all?lamin=35.52&lamax=35.58&lomin=139.75&lomax=139.82'``` 
- ISSの緯度経度
   - http://api.open-notify.org/iss-now.json
   - ```curl http://api.open-notify.org/iss-now.json```
- ZenQuotes：英語の名言をランダムで返却するWebAPI
   - https://zenquotes.io/api/random
   - ```curl  https://zenquotes.io/api/random```
- Bored API：退屈しのぎにやること提案
   - https://www.boredapi.com/api/activity
   - ```curl https://www.boredapi.com/api/activity```
- Cat Fact API：ランダムな猫の豆知識
   - https://catfact.ninja/fact
   - ```curl https://catfact.ninja/fact```
