from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
from core.logger import logger
from api.routes import include_routes
from db.mongo import init_mongo
import uvicorn

app = FastAPI(title="API Producción Estuches")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOW_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar MongoDB
init_mongo()

# Registrar rutas
include_routes(app)

# Home
@app.get("/")
def home():
    return {"mensaje": "API de Producción de Estuches funcionando correctamente."}

# --- Mantener el servidor escuchando ---
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=settings.PORT, reload=True)
