from typing import Annotated

from fastapi import APIRouter
from fastapi import WebSocket, Request
from fastapi.params import Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from app.service import ServiceConnect, get_connect_service

router = APIRouter()
templates = Jinja2Templates(directory='app/templates')

@router.get("/", response_class=HTMLResponse)
def read_index(request: Request):
    return templates.TemplateResponse("index.html", {"request" : request})


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket, connect_service: Annotated[ServiceConnect, Depends(get_connect_service)] ):
    await connect_service.run(websocket)
