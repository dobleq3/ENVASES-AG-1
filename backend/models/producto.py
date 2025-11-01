from pydantic import BaseModel, Field
from typing import Optional

class ProduccionHora(BaseModel):
    fecha_registro: str = Field(..., example="2025-11-01")
    hora_registro: Optional[str] = Field(None, example="14:00")
    uc_real: int = Field(..., example=120)
    uc_planificado: int = Field(..., example=150)
    linea: str = Field(..., example="Línea 3")
    nro_caja: int = Field(..., example=42)
    nombre_producto: str = Field(..., example="Estuche Premium")
    hora: Optional[str] = Field(None, example="14")

class Problema(BaseModel):
    fecha: str = Field(..., example="2025-11-01")
    hora: str = Field(..., example="14:00")
    linea: str = Field(..., example="Línea 3")
    descripcion: str = Field(..., example="Falla en sensor de temperatura")

class PrediccionInput(BaseModel):
    dia_semana: int = Field(..., ge=0, le=6, example=2)  # 0 = lunes, 6 = domingo
    turno: int = Field(..., ge=1, le=3, example=1)        # Turno 1, 2 o 3
