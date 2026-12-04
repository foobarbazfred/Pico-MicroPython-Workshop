# Thonnyのグラフ描画機能を使う

Thonnyにはグラフ描画機能があります。グラフ画面を出すには、メニューからView->Plotterを選択します<br>
<img src="assets/Thonny_menu_plotter.png" width=40%>

print文で、数値を出力すると、自動的にグラフ化します。もし複数の値をグラフ化したい場合、下記の様に複数の値を一行で出力します。
```
print(f"{temp:.2f} {hum:.2f} {co2}")
```
CSV形式でもグラフ化されます。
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
    print(f'value x:{x}, value y:{y}, value z:{z}')
    time.sleep(1)
```
補足：コロン区切りでラベルを付けると、グラフ右下に系列名が表示されます。

