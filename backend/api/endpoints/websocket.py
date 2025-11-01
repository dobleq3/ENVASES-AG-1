from fastapi import APIRouter, WebSocket
from core.logger import logger

router = APIRouter()
clientes_websocket = []

@router.websocket("/ws/grafana")
async def websocket_grafana(websocket: WebSocket):
    await websocket.accept()
    clientes_websocket.append(websocket)
    logger.info("Cliente WebSocket conectado")

    try:
        while True:
            await websocket.receive_text()  # Mantener conexión activa
    except Exception:
        clientes_websocket.remove(websocket)
        logger.info("Cliente WebSocket desconectado")
