from dataclasses import dataclass
from typing import List

from fastapi import WebSocket, WebSocketDisconnect

@dataclass
class User:
    websocket: WebSocket
    message_count: int = 0


class ConnectManager:
    def __init__(self):
       self.active_connections: List[User] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        newUser = User(websocket=websocket,message_count=0)
        self.active_connections.append(newUser)

    async def get_user(self, websocket: WebSocket):
        for user in self.active_connections:
            if user.websocket == websocket:
                return user

    async def disconnect(self, websocket: WebSocket):
        user = await self.get_user(websocket)
        self.active_connections.remove(user)

    async def count_message(self, websocket: WebSocket):
        user = await self.get_user(websocket)
        user.message_count += 1
        return user.message_count

    async def broadcast(self, message: str):
        for user in self.active_connections:
            await user.websocket.send_text(message)
