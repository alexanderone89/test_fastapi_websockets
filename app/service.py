import json
from fastapi.websockets import WebSocket, WebSocketDisconnect
from app.connect import ConnectManager


manager = ConnectManager()

class ServiceConnect:

    async def run(self, websocket: WebSocket):
        await manager.connect(websocket)
        await manager.broadcast("Новый пользователь присоединился к чату.")
        try:
            while True:
                data = await websocket.receive_text()
                data = json.loads(data)
                count = await manager.count_message(websocket)
                data["countMessage"] = str(count)
                data_to_json = json.dumps(data)
                await manager.broadcast(data_to_json)
        except WebSocketDisconnect:
            await manager.disconnect(websocket)
            await manager.broadcast("Пользователь покинул чат.")


async def get_connect_service():
    return ServiceConnect()