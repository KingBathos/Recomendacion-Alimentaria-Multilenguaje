"""
Módulo de modelos: Usuario e Ingredientes.
Representa la información del perfil del usuario, su restricción dietaria,
su tiempo disponible y el inventario de su despensa.
"""

from dataclasses import dataclass
from typing import List


def normalizar_insumo(s: str) -> str:
    """
    Normaliza el nombre de un insumo para evitar fallos por tildes,
    espacios o sinónimos comunes.
    """
    if not s:
        return ""
    texto = s.strip().lower()
    tildes = [('á', 'a'), ('é', 'e'), ('í', 'i'), ('ó', 'o'), ('ú', 'u'), ('ü', 'u')]
    for a, b in tildes:
        texto = texto.replace(a, b)
    texto = texto.replace(' ', '_').replace('-', '_')

    sinonimos = {
        'fideos': 'pasta',
        'fideo': 'pasta',
        'tallarines': 'pasta',
        'spaghetti': 'pasta',
        'aguacate': 'palta',
        'salsa_de_soya': 'sillao',
        'soya': 'sillao',
        'carne_de_res': 'carne',
        'res': 'carne',
        'pechuga_de_pollo': 'pollo',
        'aji': 'aji_amarillo',
        'kion': 'jengibre',
        'cilantro': 'culantro',
        'batata': 'camote',
        'setas': 'champiñones',
        'hongos': 'champiñones',
        'calabaza': 'zapallo',
        'mazorca': 'choclo',
        'maiz': 'choclo',
        'aceite_de_oliva': 'aceite',
        'oliva': 'aceite'
    }
    return sinonimos.get(texto, texto)


@dataclass
class Ingredientes:
    lista: List[str]

    def contiene(self, ingrediente: str) -> bool:
        ing_norm = normalizar_insumo(ingrediente)
        return any(normalizar_insumo(i) == ing_norm for i in self.lista)


@dataclass
class Usuario:
    nombre: str
    dieta: str          # vegano | vegetariano | sin_gluten | omnivoro | bajo_en_glucosa
    tiempo_max: int     # minutos disponibles para cocinar
    despensa: Ingredientes

    @classmethod
    def desde_diccionario(cls, datos: dict) -> "Usuario":
        return cls(
            nombre=datos["nombre"],
            dieta=datos["dieta"],
            tiempo_max=datos["tiempoMax"],
            despensa=Ingredientes(lista=datos.get("despensa", []))
        )

    def a_diccionario(self) -> dict:
        return {
            "nombre": self.nombre,
            "dieta": self.dieta,
            "tiempoMax": self.tiempo_max,
            "despensa": self.despensa.lista
        }

