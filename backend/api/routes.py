from fastapi import FastAPI
from api.endpoints import produccion, problemas, prediccion, websocket

def include_routes(app: FastAPI):
    app.include_router(produccion.router, prefix="/produccion", tags=["Producción"])
    app.include_router(problemas.router, prefix="/problemas", tags=["Problemas"])
    app.include_router(prediccion.router, prefix="/predecir", tags=["Predicción"])
    app.include_router(websocket.router, tags=["WebSocket"])
