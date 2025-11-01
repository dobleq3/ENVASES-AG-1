from fastapi import APIRouter, HTTPException
from models.producto import ProduccionHora
from db.mongo import db
from core.config import settings
from core.logger import logger
from fastapi import WebSocket
import json

router = APIRouter()
clientes_websocket = []

@router.post("/", response_model=dict)
async def registrar_produccion(data: ProduccionHora):
    try:
        result = db[settings.COL_PRODUCCION].insert_one(data.dict())
        logger.info(f"Producción registrada: {data.dict()}")

        mensaje = {
            "timestamp": data.fecha_registro + "T" + (data.hora_registro or "00:00") + ":00Z",
            "uc_real": data.uc_real,
            "uc_planificado": data.uc_planificado,
            "linea": data.linea,
            "nro_caja": data.nro_caja,
            "nombre_producto": data.nombre_producto,
            "hora": data.hora
        }

        for ws in clientes_websocket.copy():
            try:
                await ws.send_text(json.dumps(mensaje))
            except Exception:
                clientes_websocket.remove(ws)

        return {"id": str(result.inserted_id)}
    except Exception as e:
        logger.error(f"Error al registrar producción: {e}")
        raise HTTPException(status_code=500, detail="Error al registrar producción")

@router.get("/", response_model=list)
def obtener_produccion():
    try:
        datos = list(db[settings.COL_PRODUCCION].find())
        for d in datos:
            d["id"] = str(d["_id"])
            del d["_id"]
        logger.info(f"Producción obtenida: {len(datos)} registros")
        return datos
    except Exception as e:
        logger.error(f"Error al obtener producción: {e}")
        raise HTTPException(status_code=500, detail="Error al obtener producción")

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
