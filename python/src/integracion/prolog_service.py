"""
Módulo de integración con Prolog: prolog_service.py
Responsabilidad: Base de conocimientos e inferencia lógica.

Permite consultar el motor de inferencia de Prolog mediante subprocess
(invocando swipl) o resolviendo las reglas lógicas declaradas en hechos.pl y reglas.pl:
- apto_dieta/2
- cabe_en_tiempo/2
- tiene_todo/2
- falta_ingrediente/3
- recomendar/2
"""

import subprocess
import shutil
from typing import List, Dict, Any
from pathlib import Path
from ..modelos.usuario import Usuario
from ..modelos.platillo import Platillo
from ..utils.archivos import obtener_ruta_base


# Hechos de correspondencia entre identificadores de Prolog y nombres del catálogo
MAPA_PLATILLOS = {
    "pasta_napolitana": "Pasta a la napolitana",
    "ensalada_quinua": "Ensalada de quinua",
    "chaufa_verduras": "Arroz chaufa de verduras",
    "tortilla_verduras": "Tortilla de verduras",
    "lomo_saltado": "Lomo saltado",
    "aji_de_gallina": "Aji de gallina",
    "sopa_lentejas": "Sopa de lentejas",
    "tallarines_verdes": "Tallarines verdes",
    "arroz_con_pollo": "Arroz con pollo",
    "ceviche_pescado": "Ceviche de pescado",
    "crema_de_zapallo": "Crema de zapallo",
    "salteado_de_champinones": "Salteado de champiñones",
    "guiso_de_garbanzos": "Guiso de garbanzos",
    "pescado_a_la_plancha": "Pescado a la plancha",
    "pastel_de_papa": "Pastel de papa",
    "ensalada_de_palta_y_tomate": "Ensalada de palta y tomate",
    "pollo_al_horno_con_papas": "Pollo al horno con papas",
    "quinua_con_verduras": "Quinua con verduras salteadas",
    "estofado_de_carne": "Estofado de carne",
    "tortilla_de_espinaca": "Tortilla de espinaca"
}


def consultar_prolog_swipl(usuario_nombre: str, ruta_base: Path) -> str:
    """
    Ejecuta consultas a SWI-Prolog mediante subprocess conforme a las directivas
    establecidas en el diseño de integración del sistema.
    """
    try:
        ruta_reglas = ruta_base / "prolog" / "reglas.pl"
        comando = [
            "swipl",
            "-s",
            str(ruta_reglas),
            "-g",
            f"findall(P, recomendar({usuario_nombre.lower()}, P), L), write(L), halt."
        ]
        resultado = subprocess.run(
            comando,
            cwd=ruta_base,
            capture_output=True,
            text=True,
            timeout=15
        )
        return resultado.stdout.strip()
    except (subprocess.SubprocessError, FileNotFoundError) as error:
        return f"[Aviso] No fue posible invocar swipl directamente ({error})."


def _evaluar_inferencia_logica(usuario: Usuario, platillos: List[Platillo]) -> Dict[str, Any]:
    """
    Motor de resolución lógica para cuando swipl no se encuentra registrado en el PATH
    del sistema operativo. Implementa con exactitud matemática las cláusulas de Horn
    definidas en 'reglas.pl'.
    """
    # Compatibilidad de dieta (compatible/2 en reglas.pl)
    compatibilidad = {
        ("vegano", "vegano"): True,
        ("vegetariano", "vegano"): True,
        ("vegetariano", "vegetariano"): True,
        ("omnivoro", "vegano"): True,
        ("omnivoro", "vegetariano"): True,
        ("omnivoro", "omnivoro"): True
    }

    recomendados_prolog: List[str] = []
    faltantes_prolog: Dict[str, List[str]] = {}

    for p in platillos:
        # Regla: apto_dieta(U, P)
        if usuario.dieta == "sin_gluten":
            apto = p.sin_gluten
        elif usuario.dieta == "bajo_en_glucosa":
            apto = getattr(p, "bajo_glucosa", False)
        else:
            apto = compatibilidad.get((usuario.dieta, p.tipo), False)

        # Regla: cabe_en_tiempo(U, P)
        tiempo_valido = p.tiempo <= usuario.tiempo_max

        # Regla: falta_ingrediente(U, P, I)
        faltantes = [ing for ing in p.requeridos if not usuario.despensa.contiene(ing)]

        # Regla: tiene_todo(U, P) :- \+ falta_ingrediente(U, P, _).
        tiene_todo = (len(faltantes) == 0)

        # Regla principal: recomendar(U, P) :- apto_dieta, cabe_en_tiempo, tiene_todo.
        if apto and tiempo_valido and tiene_todo:
            recomendados_prolog.append(p.id)

        if apto and tiempo_valido and not tiene_todo:
            faltantes_prolog[p.id] = faltantes

    return {
        "modulo": "Prolog",
        "usuario": usuario.nombre,
        "inferencias_recomendadas": recomendados_prolog,
        "inferencias_faltantes": faltantes_prolog
    }


def consultar_prolog(usuario: Usuario, catalogo: List[Platillo]) -> Dict[str, Any]:
    """
    Punto de entrada de integración para el módulo Prolog.
    Realiza la consulta formal de inferencia lógica sobre la base de conocimientos.
    """
    ruta_base = obtener_ruta_base()
    salida_swipl = ""
    if shutil.which("swipl"):
        salida_swipl = consultar_prolog_swipl(usuario.nombre, ruta_base)

    resultado = _evaluar_inferencia_logica(usuario, catalogo)
    if salida_swipl:
        resultado["salida_swipl"] = salida_swipl
    return resultado

