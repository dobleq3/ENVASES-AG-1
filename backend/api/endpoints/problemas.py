from fastapi import APIRouter, HTTPException
from models.producto import Problema
from db.mongo import db
from core.config import settings
from core.logger import logger

router = APIRouter()

@router.post("/", response_model=dict)
def registrar_problema(data: Problema):
    try:
        result = db[settings.COL_PROBLEMAS].insert_one(data.dict())
        logger.info(f"Problema registrado: {data.dict()}")
        return {"id": str(result.inserted_id)}
    except Exception as e:
        logger.error(f"Error al registrar problema: {e}")
        raise HTTPException(status_code=500, detail="Error al registrar problema")

@router.get("/", response_model=list)
def obtener_problemas():
    try:
        datos = list(db[settings.COL_PROBLEMAS].find())
        for d in datos:
            d["id"] = str(d["_id"])
            del d["_id"]
        logger.info(f"Problemas obtenidos: {len(datos)} registros")
        return datos
    except Exception as e:
        logger.error(f"Error al obtener problemas: {e}")
        raise HTTPException(status_code=500, detail="Error al obtener problemas")
