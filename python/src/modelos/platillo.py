"""
Módulo de modelos: Platillo.
Representa los platillos registrados en el catálogo gastronómico.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class Platillo:
    id: str
    nombre: str
    tipo: str           # vegano | vegetariano | omnivoro
    sin_gluten: bool
    tiempo: int         # minutos de preparación
    requeridos: List[str]
    bajo_glucosa: bool = False

    @classmethod
    def desde_diccionario(cls, datos: dict) -> "Platillo":
        return cls(
            id=datos["id"],
            nombre=datos["nombre"],
            tipo=datos["tipo"],
            sin_gluten=datos["sinGluten"],
            tiempo=datos["tiempo"],
            requeridos=datos.get("requeridos", []),
            bajo_glucosa=datos.get("bajoGlucosa", False)
        )

    def a_diccionario(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "tipo": self.tipo,
            "sinGluten": self.sin_gluten,
            "bajoGlucosa": self.bajo_glucosa,
            "tiempo": self.tiempo,
            "requeridos": self.requeridos
        }

