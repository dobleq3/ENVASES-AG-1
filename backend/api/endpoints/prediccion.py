from fastapi import APIRouter, HTTPException
from models.producto import PrediccionInput
from core.logger import logger
import joblib

router = APIRouter()

@router.post("/", response_model=dict)
def predecir_uc(data: PrediccionInput):
    try:
        modelo = joblib.load("modelo_prediccion.pkl")
        entrada = [[data.dia_semana, data.turno]]
        uc_estimado = modelo.predict(entrada)
        logger.info(f"Predicción realizada: entrada={entrada}, salida={uc_estimado}")
        return {"uc_estimado": int(uc_estimado[0])}
    except Exception as e:
        logger.error(f"Error en predicción: {e}")
        raise HTTPException(status_code=500, detail="Error en predicción")
