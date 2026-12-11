import network
import socket
import time
from machine import Pin

# ========================================
# 1. GPIO設定
# ========================================

led = Pin(16, Pin.OUT)
sw = Pin(15, Pin.IN, Pin.PULL_UP)

led.off()

# ========================================
# 2. Wi-Fi設定
# ========================================
ssid = 'aterm-e9ee87'
password = '8a615584ee0a9' 

# ========================================
# 3. 変数設定
# ========================================

count = 0
led_state = False

last_sw = 1
last_change = time.ticks_ms()

debounce_ms = 50

start_time = time.ticks_ms()

graph_data = [[0, 0]]

MAX_POINTS = 300

# ========================================
# 4. スイッチ監視
# ========================================

def check_switch():

    global count
    global last_sw
    global last_change

    current_sw = sw.value()
    now = time.ticks_ms()

    if current_sw != last_sw:

        if time.ticks_diff(
            now, last_change
        ) > debounce_ms:

            if current_sw == 0:

                count += 1

                elapsed = time.ticks_diff(
                    now, start_time
                ) / 1000

                graph_data.append(
                    [elapsed, count]
                )

                if len(graph_data) > MAX_POINTS:
                    graph_data.pop(0)

                print("累積押下回数:", count)

            last_sw = current_sw
            last_change = now


# ========================================
# 5. LED制御
# ========================================

def control_led(state):

    global led_state

    if state:

        led.on()
        led_state = True

    else:

        led.off()
        led_state = False


# ========================================
# 6. Wi-Fi接続
# ========================================

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

wlan.connect(ssid, password)

print("Wi-Fi接続中...")

while not wlan.isconnected():

    check_switch()
    time.sleep_ms(10)

ip_address = wlan.ifconfig()[0]

print("Wi-Fi接続完了")
print("http://" + ip_address)


# ========================================
# 7. HTML生成
# ========================================

def create_html():

    html = """<!DOCTYPE html>
<html lang="ja">

<head>

<meta charset="UTF-8">

<meta name="viewport"
content="width=device-width,initial-scale=1">

<title>Pico IoT モニター</title>

<style>

body {
    font-family: sans-serif;
    text-align: center;
    background: #222;
    color: white;
    margin: 20px;
}

.lamp {
    width: 100px;
    height: 100px;
    border-radius: 50%;
    background: #555;
    margin: 20px auto;
    border: 4px solid white;
}

button {
    font-size: 22px;
    padding: 15px 30px;
    margin: 10px;
    border: none;
    border-radius: 10px;
    cursor: pointer;
}

.on {
    background: #ff3333;
    color: white;
}

.off {
    background: #666;
    color: white;
}

.count {
    font-size: 32px;
    color: yellow;
}

canvas {
    background: white;
    width: 100%;
    max-width: 700px;
    border-radius: 8px;
}

</style>

</head>

<body>

<h1>Pico IoT モニター</h1>

<h2>LED制御</h2>

<div class="lamp" id="lamp"></div>

<h2 id="ledStatus">LED OFF</h2>

<button class="on" onclick="ledControl('on')">
LED ON
</button>

<button class="off" onclick="ledControl('off')">
LED OFF
</button>

<hr>

<h2>スイッチ累積押下回数</h2>

<div class="count" id="count">0</div>

<h2>押下回数グラフ</h2>

<canvas id="graph"
width="700"
height="350"></canvas>

<p>横軸：経過時間（秒）</p>
<p>縦軸：累積押下回数</p>

<script>

const canvas =
document.getElementById("graph");

const ctx = canvas.getContext("2d");

// ========================================
// LED制御
// ========================================

async function ledControl(state) {

    try {

        const response =
            await fetch("/led?state=" + state);

        if (!response.ok) {
            throw new Error("LED制御失敗");
        }

        await update();

    } catch (e) {

        console.log(e);
        alert("LED制御に失敗しました");

    }
}

// ========================================
// グラフ描画
// ========================================

function drawGraph(data, elapsed, count) {

    ctx.clearRect(
        0, 0,
        canvas.width,
        canvas.height
    );

    const left = 60;
    const right = 20;
    const top = 20;
    const bottom = 50;

    const w =
        canvas.width - left - right;

    const h =
        canvas.height - top - bottom;

    const maxX = Math.max(10, elapsed);
    const maxY = Math.max(5, count);

    // 軸
    ctx.strokeStyle = "black";
    ctx.lineWidth = 1;

    ctx.beginPath();

    ctx.moveTo(left, top);
    ctx.lineTo(left, top + h);
    ctx.lineTo(left + w, top + h);

    ctx.stroke();

    ctx.font = "14px sans-serif";
    ctx.fillStyle = "black";

    // 横軸目盛
    for (let i = 0; i <= 5; i++) {

        let x = left + w * i / 5;

        let value = maxX * i / 5;

        ctx.fillText(
            value.toFixed(0),
            x - 10,
            top + h + 20
        );
    }

    // 縦軸目盛
    for (let i = 0; i <= 5; i++) {

        let y = top + h - h * i / 5;

        let value = maxY * i / 5;

        ctx.fillText(
            value.toFixed(0),
            15,
            y + 5
        );
    }

    // 折れ線
    ctx.strokeStyle = "red";
    ctx.lineWidth = 3;

    ctx.beginPath();

    data.forEach((p, i) => {

        let x =
            left + p[0] / maxX * w;

        let y =
            top + h - p[1] / maxY * h;

        if (i == 0) {
            ctx.moveTo(x, y);
        } else {
            ctx.lineTo(x, y);
        }

    });

    // 現在時刻まで水平線
    if (data.length > 0) {

        let x = left + elapsed / maxX * w;

        let y =
            top + h - count / maxY * h;

        ctx.lineTo(x, y);
    }

    ctx.stroke();
}

// ========================================
// データ取得
// ========================================

async function update() {

    try {

        const response =
            await fetch("/data");

        const data =
            await response.json();

        // 累積回数
        document.getElementById(
            "count"
        ).textContent = data.count;

        // LED状態
        const lamp =
            document.getElementById("lamp");

        if (data.led) {

            lamp.style.background = "red";

            lamp.style.boxShadow =
                "0 0 30px red";

            document.getElementById(
                "ledStatus"
            ).textContent = "LED ON";

        } else {

            lamp.style.background = "#555";

            lamp.style.boxShadow = "none";

            document.getElementById(
                "ledStatus"
            ).textContent = "LED OFF";
        }

        drawGraph(
            data.graph,
            data.elapsed,
            data.count
        );

    } catch (e) {

        console.log(e);

    }
}

// 1秒ごと更新
setInterval(update, 1000);

update();

</script>

</body>
</html>
"""

    return html


# ========================================
# 8. JSONデータ生成
# ========================================

def create_json():

    elapsed = time.ticks_diff(
        time.ticks_ms(),
        start_time
    ) / 1000

    points = []

    for p in graph_data:

        points.append(
            "[" + str(p[0]) +
            "," + str(p[1]) + "]"
        )

    json_data = (
        '{"count":' + str(count) +
        ',"led":' +
        ('true' if led_state else 'false') +
        ',"elapsed":' + str(elapsed) +
        ',"graph":[' +
        ",".join(points) +
        ']}'
    )

    return json_data


# ========================================
# 9. Webサーバー起動
# ========================================

addr = socket.getaddrinfo(
    '0.0.0.0', 80
)[0][-1]

s = socket.socket()

s.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

s.bind(addr)
s.listen(1)

s.settimeout(0.02)

print("Webサーバー起動")


# ========================================
# 10. メインループ
# ========================================

while True:

    check_switch()

    cl = None

    try:

        cl, addr = s.accept()

        cl.settimeout(1)

        request = cl.recv(1024)

        # LED ON
        if b"GET /led?state=on" in request:

            control_led(True)

            cl.send(
                b"HTTP/1.0 200 OK\r\n"
                b"Content-Type: text/plain\r\n"
                b"Connection: close\r\n\r\n"
                b"OK"
            )

        # LED OFF
        elif b"GET /led?state=off" in request:

            control_led(False)

            cl.send(
                b"HTTP/1.0 200 OK\r\n"
                b"Content-Type: text/plain\r\n"
                b"Connection: close\r\n\r\n"
                b"OK"
            )

        # データ取得
        elif b"GET /data" in request:

            response = create_json()

            cl.send(
                b"HTTP/1.0 200 OK\r\n"
                b"Content-Type: application/json\r\n"
                b"Connection: close\r\n\r\n"
            )

            cl.send(response.encode())

        # HTML表示
        else:

            response = create_html()

            cl.send(
                b"HTTP/1.0 200 OK\r\n"
                b"Content-Type: text/html; charset=utf-8\r\n"
                b"Connection: close\r\n\r\n"
            )

            cl.send(response.encode())

    except OSError:
        pass

    finally:

        if cl is not None:
            cl.close()

    time.sleep_ms(5)