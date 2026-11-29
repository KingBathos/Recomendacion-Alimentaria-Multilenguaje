"""
Módulo de integración con Scala: scala_service.py
Responsabilidad: Lógica principal y procesamiento funcional.

Ejecuta y coordina las operaciones del módulo Scala para:
1. Filtrado funcional de platillos según perfil nutricional y tiempo disponible.
2. Identificación de ingredientes faltantes para platillos compatibles.
3. Generación estructurada del menú semanal mediante rotación cíclica.
"""

import subprocess
import shutil
from typing import List, Dict, Any, Tuple
from pathlib import Path
from ..modelos.usuario import Usuario
from ..modelos.platillo import Platillo
from ..utils.archivos import obtener_ruta_base


DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]


def ejecutar_scala_sbt(ruta_proyecto: Path) -> str:
    """
    Ejecuta el programa principal de Scala mediante sbt run utilizando subprocess,
    conforme al esquema establecido en el diseño de integración.
    """
    try:
        comando = ["sbt", "run"]
        resultado = subprocess.run(
            comando,
            cwd=ruta_proyecto / "scala",
            capture_output=True,
            text=True,
            timeout=30
        )
        return resultado.stdout
    except (subprocess.SubprocessError, FileNotFoundError) as error:
        return f"[Aviso] No fue posible invocar sbt directamente ({error})."


def _compatibilidad_dieta(dieta: str, tipo_platillo: str) -> bool:
    """Implementa la regla de compatibilidad funcional de Scala."""
    if dieta == "omnivoro":
        return True
    elif dieta == "vegetariano":
        return tipo_platillo in ["vegano", "vegetariano"]
    elif dieta == "vegano":
        return tipo_platillo == "vegano"
    return False


def _es_apto(usuario: Usuario, platillo: Platillo) -> bool:
    """Evalúa la aptitud según la restricción dietaria del usuario."""
    if usuario.dieta == "sin_gluten":
        return platillo.sin_gluten
    elif usuario.dieta == "bajo_en_glucosa":
        return getattr(platillo, "bajo_glucosa", False)
    return _compatibilidad_dieta(usuario.dieta, platillo.tipo)


def _cabe_en_tiempo(usuario: Usuario, platillo: Platillo) -> bool:
    """Verifica si el tiempo de preparación no excede el límite del usuario."""
    return platillo.tiempo <= usuario.tiempo_max


def _faltantes(usuario: Usuario, platillo: Platillo) -> List[str]:
    """Determina los ingredientes requeridos que no se encuentran en la despensa."""
    return [ing for ing in platillo.requeridos if not usuario.despensa.contiene(ing)]


def _tiene_ingredientes(usuario: Usuario, platillo: Platillo) -> bool:
    """Determina si el usuario posee todos los ingredientes necesarios."""
    return len(_faltantes(usuario, platillo)) == 0


def procesar_logica_scala(usuario: Usuario, catalogo: List[Platillo]) -> Dict[str, Any]:
    """
    Ejecuta la lógica funcional y procesamiento principal correspondiente a Scala:
    - Filtrado de platillos aptos.
    - Ordenamiento por tiempo de preparación.
    - Asignación secuencial de menú semanal.
    - Reporte de ingredientes faltantes.
    """
    # 1. Platillos recomendados
    recomendados: List[Platillo] = []
    for p in catalogo:
        if _es_apto(usuario, p) and _cabe_en_tiempo(usuario, p) and _tiene_ingredientes(usuario, p):
            recomendados.append(p)
    recomendados.sort(key=lambda p: p.tiempo)

    # 2. Generación del menú semanal (rotación cíclica)
    menu: List[Tuple[str, str]] = []
    if recomendados:
        for i, dia in enumerate(DIAS_SEMANA):
            plato_asignado = recomendados[i % len(recomendados)].nombre
            menu.append((dia, plato_asignado))

    # 3. Platillos compatibles no preparables (faltantes)
    casi_posibles: List[Dict[str, Any]] = []
    for p in catalogo:
        if _es_apto(usuario, p) and _cabe_en_tiempo(usuario, p) and not _tiene_ingredientes(usuario, p):
            casi_posibles.append({
                "platillo": p.nombre,
                "tiempo": p.tiempo,
                "faltantes": _faltantes(usuario, p)
            })

    return {
        "modulo": "Scala",
        "usuario": usuario.nombre,
        "recomendados": [p.a_diccionario() for p in recomendados],
        "menu_semanal": [{"dia": dia, "platillo": plato} for dia, plato in menu],
        "casi_posibles": casi_posibles
    }


def ejecutar_scala(usuario: Usuario, catalogo: List[Platillo]) -> Dict[str, Any]:
    """
    Punto de entrada de integración para el módulo Scala.
    Intenta la invocación por proceso externo (sbt) y consolida la lógica de procesamiento.
    """
    ruta_base = obtener_ruta_base()
    salida_sbt = ""
    if shutil.which("sbt"):
        salida_sbt = ejecutar_scala_sbt(ruta_base)

    resultado = procesar_logica_scala(usuario, catalogo)
    if salida_sbt:
        resultado["salida_sbt"] = salida_sbt
    return resultado

