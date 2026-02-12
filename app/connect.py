from fastapi import WebSocket, WebSocketDisconnect

class ConnectManager:
    def __init__(self):
        # self.active_connections: List[WebSocket] = []
        self.active_connections: dict = {}

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        # self.active_connections.append(websocket)
        self.active_connections[websocket] = 0

    def disconnect(self, websocket: WebSocket):
        # self.active_connections.remove(websocket)
        del(self.active_connections[websocket])

    async def count_message(self, websocket: WebSocket):
        self.active_connections[websocket] += 1
        return self.active_connections[websocket]
        # await websocket.send_text(message)

    async def broadcast(self, message: str):
        for key in self.active_connections:
            await key.send_text(message)
        # for connection in self.active_connections:
        #     await connection.send_text(message)
