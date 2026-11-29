"""
Módulo de utilidades para gestión de archivos y persistencia en formato JSON.
"""

import json
from pathlib import Path
from typing import List, Dict, Any


def obtener_ruta_base() -> Path:
    """Retorna la ruta raíz del proyecto."""
    return Path(__file__).resolve().parent.parent.parent.parent


def cargar_json(ruta_relativa: str) -> Any:
    """Carga y decodifica un archivo JSON dado su camino relativo a la raíz."""
    ruta = obtener_ruta_base() / ruta_relativa
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")
    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_json(ruta_relativa: str, datos: Any) -> None:
    """Guarda una estructura de datos en formato JSON en la ruta indicada."""
    ruta = obtener_ruta_base() / ruta_relativa
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=2, ensure_ascii=False)

