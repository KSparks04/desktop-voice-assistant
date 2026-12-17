
import asyncio
import json
import websockets


async def test_connection():
    async with websockets.connect("ws://localhost:8000/ws") as websocket:
        print("Connected to assistant backend!")

        # Wait for an event sent by the server
        message = await websocket.recv()

        print("Received event:")
        print(json.loads(message))


asyncio.run(test_connection())
