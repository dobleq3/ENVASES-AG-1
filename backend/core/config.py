from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    MONGO_URL = os.getenv("MONGO_URL")
    PORT = int(os.getenv("PORT", 5000))
    DB_NAME = os.getenv("DB_NAME", "mi_basedatos")
    COL_PRODUCCION = os.getenv("COL_PRODUCCION", "estuches")
    COL_PROBLEMAS = os.getenv("COL_PROBLEMAS", "problemas")
    ALLOW_ORIGINS = os.getenv("ALLOW_ORIGINS", "*").split(",")

settings = Settings()
