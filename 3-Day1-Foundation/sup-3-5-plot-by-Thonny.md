# Thonnyのグラフ描画機能を使う

Thonnyにはグラフ描画機能があります。グラフ表示画面を出すには、メニューから＃＃＃を選択します




print文で、下記の様にCSV形式で定期的に数値を出力すると、Thonnyは数値をグラフ化してくれます。
```
print(f"{temp:.2f}, {hum:.2f}, {co2}")
```

描画性能上の制約により、一定のウエイトを入れる必要があります。以下はランダムな数値を`print()`関数で出力してグラフ化する例です。

<img src="assets/draw-graph-by-Thonny.png" width=80%>

上記グラフ描画のために使ったソースコードは以下です。
```
import time
import random
while True:
    x = 10 * random.random()
    y = 10 * random.random()
    z = 10 * random.random()
    print(x, y, z)
    time.sleep(1)
```
上記のように、特別な関数等を使わずともCSV形式でコンソール出力するだけでグラフ化できます。
