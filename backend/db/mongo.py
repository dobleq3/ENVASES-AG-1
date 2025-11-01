from pymongo import MongoClient, errors
from fastapi import HTTPException
from core.config import settings
from core.logger import logger

client = None
db = None

def init_mongo():
    global client, db
    try:
        client = MongoClient(settings.MONGO_URL, serverSelectionTimeoutMS=5000)
        client.server_info()  # Forzar conexión
        db = client[settings.DB_NAME]
        logger.info(f"Conectado a MongoDB Atlas: {settings.DB_NAME}")
    except errors.ServerSelectionTimeoutError as err:
        logger.error("Error al conectar con MongoDB Atlas: %s", err)
        raise HTTPException(status_code=500, detail="No se pudo conectar con la base de datos")
