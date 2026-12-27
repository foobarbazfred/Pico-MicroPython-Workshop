### microdotによるWebServer構築

microdotモジュール(file: microdot.py)のインストール
```
import mip
mip.install('https://raw.githubusercontent.com/miguelgrinberg/microdot/refs/heads/main/src/microdot/microdot.py')
```
websocketも使う場合はwebsocket用モジュール(file: websocket.py)とhelpers.pyもインストール必要
```
mip.install('https://raw.githubusercontent.com/miguelgrinberg/microdot/refs/heads/main/src/microdot/websocket.py')
mip.install('https://raw.githubusercontent.com/miguelgrinberg/microdot/refs/heads/main/src/microdot/helpers.py')
```
上記は、/lib/microdot/ フォルダ配下に配置必要。また、file:/lib/microdot/\_\_init__.pyを作成して配置。内容は以下
```
from .microdot import *
```


WebSocketサンプル
```
#
# ws simple sample
#

import asyncio
from microdot import Microdot
from microdot.websocket import with_websocket

from web_page import HOME_PAGE
from web_page import WS_TEST_PAGE

app = Microdot()

@app.get('/')
def get_index(request):
    print('req: / ')
    return HOME_PAGE, 200, {'Content-Type': 'text/html; charset=utf-8'}

@app.get('/test')
def get_index(request):
    print('req: /test for test websocket')
    return WS_TEST_PAGE, 200, {'Content-Type': 'text/html; charset=utf-8'}
    
@app.route('/ws')
@with_websocket
async def ws_handler(request, ws):
    print('req: /ws ')
    running = [True]  # どちらかが終了したら False にする

    # create task for sender
    async def sender():
        try:
            while running[0]:
                await ws.send('HELLO')
                print('hello')
                await asyncio.sleep(1)
        except Exception as e:
            print('sender Error:',e)
        running[0] = False
        print('exit sender')

    # create task for receiver
    async def receiver():
        try:
            while running[0]:
                data = await ws.receive()
                print('received:', repr(data))
                if data is None:  # 切断
                    break
        except Exception as e:
            print('receiver Error:',e)
        running[0] = False
        print('exit receiver')

    # sender/receiverをタスクとして起動
    send_task = asyncio.create_task(sender())
    recv_task = asyncio.create_task(receiver())

    # どちらかが running[0] = False にして抜けるまで待つ
    while running[0]:
        await asyncio.sleep(0.1)

    # 残りのタスクが抜けるのを少し待つ
    await asyncio.sleep(1.5)
    print('client disconnected')

app.run(port=8085)
```
HTML定義ファイル (file: web_page.py)
```
HOME_PAGE = '''
<html>
<body>
<h1>Hello, world!</h1>
<ul>
<li><a href="/test">websocket test</a>
</ul>
</body>
</html>
'''


WS_TEST_PAGE = '''
<html>
<head><meta charset="utf-8"><title>ws monitor</title></head>
<body>
<h1>Live status</h1>
<p>state of connection: <span id="state">disconnected</span></p>
<p>
  <button id="btn-connect">connect</button>
  <button id="btn-disconnect" disabled>disconnect</button>
</p>
<p>received messages: <strong id="msg">-</strong></p>
<p>n of received: <span id="count">0</span></p>
<ul id="log"></ul>

<script>
  let n = 0;
  let ws = null;

  const state   = document.getElementById("state");
  const msg     = document.getElementById("msg");
  const count   = document.getElementById("count");
  const log     = document.getElementById("log");
  const btnConn = document.getElementById("btn-connect");
  const btnDisc = document.getElementById("btn-disconnect");

  function setButtons(connected) {
    btnConn.disabled = connected;
    btnDisc.disabled = !connected;
  }

  function connect() {
    if (ws) return;  // avoid to duplicated connection
    n = 0;
    count.textContent = 0;

    const url = "ws://" + location.host + "/ws";
    ws = new WebSocket(url);
    state.textContent = "connecting...";
    setButtons(true);

    ws.onopen = () => {
      state.textContent = "connected";
    };

    ws.onmessage = (e) => {
      n++;
      msg.textContent = e.data;
      count.textContent = n;
      const li = document.createElement("li");
      li.textContent = n + ": " + e.data;
      log.prepend(li);
      if (log.children.length > 20) log.lastChild.remove();  // delete old logs
    };

    ws.onclose = (e) => {
      state.textContent = "disconnected (" + e.code + ")";
      ws = null;
      setButtons(false);
    };

    ws.onerror = () => {
      state.textContent = "error";
    };
  }

  function disconnect() {
    if (ws) {
      state.textContent = "disconnecting...";
      ws.close(1000, "user disconnect");  // end code 
    }
  }

  btnConn.addEventListener("click", connect);
  btnDisc.addEventListener("click", disconnect);
</script>
</body>
</html>
'''

```


### 参考資料
- https://github.com/miguelgrinberg/microdot/tree/main
- https://microdot.readthedocs.io/en/v1/
-
