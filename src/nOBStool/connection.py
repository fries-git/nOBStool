import websockets
import asyncio
import base64
import hashlib
import json

def generate_auth(password, salt, challenge):
    secret = base64.b64encode(hashlib.sha256((password + salt).encode()).digest()).decode()
    auth = base64.b64encode(hashlib.sha256((secret + challenge).encode()).digest()).decode()
    return auth

async def connect(password: str, ip: str = "localhost", port: int = 4455):
    global ws

    try:
        ws = await websockets.connect(f"ws://{ip}:{port}")
        data = json.loads(await ws.recv())

        challenge = data["d"]["authentication"]["challenge"]
        salt = data["d"]["authentication"]["salt"]

        auth = generate_auth(password, salt, challenge)

        js = {"op": 1,"d": {"rpcVersion": 1,"authentication": auth,"eventSubscriptions": 2047 | 65536 | 131072 | 262144 | 524288}}
        await ws.send(json.dumps(js))

        while True:
            message = json.loads(await ws.recv())

            if message["op"] == 2:
                break

        return ws

    except Exception as e:
        print(e)

async def receive():
    message = json.loads(await ws.recv())
    return message