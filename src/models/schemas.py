from pydantic import BaseModel, Field
from typing import Optional

# ============================================================
# SECCIÓN 1: Schema de respuesta tributaria (Structured Output)
# ============================================================

class RespuestaTributaria(BaseModel):
    """Schema de respuesta estándar para consultas a SUNAT AI."""

    respuesta: str = Field(
        description="Respuesta a la consulta tributaria"
    )
    articulo_citado: Optional[str] = Field(
        default=None,
        description="Artículo de norma citado, ej: 'Art. 174 del Código Tributario'"
    )
    resolucion_sunat: Optional[str] = Field(
        default=None,
        description="Número de resolución, ej: 'RS-203-2015/SUNAT'"
    )
    confianza: float = Field(
        ge=0.0, le=1.0,
        description="Nivel de confianza en la respuesta (0.0 a 1.0)"
    )
    requiere_contador: bool = Field(
        description="True si la consulta requiere validación de un contador CPC"
    )
    disclaimer: str = Field(
        default=(
            "Esta información es orientativa. "
            "Consulta con un contador CPC titulado para validar su aplicación."
        )
    )