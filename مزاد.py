Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:01:40) [MSC v.1944 32 bit (Intel)] on win32
Enter "help" below or click "Help" above for more information.
>>> import asyncio
... import json
... import websockets
... from TikTokLive import TikTokLiveClient
... from TikTokLive.types.events import GiftEvent
... 
... # ضع هنا اسم حسابك على تيك توك
... client = TikTokLiveClient(unique_id="اسم_حسابك")
... 
... # WebSocket server لتحديث Dashboard
... connected = set()
... 
... async def ws_handler(websocket):
...     connected.add(websocket)
...     try:
...         await websocket.wait_closed()
...     finally:
...         connected.remove(websocket)
... 
... async def send_to_dashboard(data):
...     if connected:
...         message = json.dumps(data)
...         await asyncio.wait([ws.send(message) for ws in connected])
... 
... @client.on("gift")
... async def on_gift(event: GiftEvent):
...     name = event.user.uniqueId
...     amount = event.gift.count
...     print(f"{name} أرسل {amount} عملة")
...     data = {"type":"donor", "name": name, "amount": amount}
...     await send_to_dashboard(data)
... 
... async def main():
...     async with websockets.serve(ws_handler, "localhost", 8765):
...         await client.start()
... 
... asyncio.run(main())
