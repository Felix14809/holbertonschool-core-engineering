#!/usr/bin/env python3
"""
Implementing a WebSocket Client
"""

import asyncio
from websockets.asyncio.client import connect


async def connect_and_send(uri: str, text: str) -> str:
    async with connect(uri) as websocket:
        await websocket.send(text)
        response = await websocket.recv()
        return response


async def main():
    response = await connect_and_send("ws://localhost:8765", "Hello WebSocket")
    print(response, end="")

if __name__ == "__main__":
    asyncio.run(main())
