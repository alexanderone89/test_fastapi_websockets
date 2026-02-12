from fastapi import FastAPI, WebSocket, Request
from app.handles import router


app = FastAPI()
app.include_router(router)
