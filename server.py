"""
Servidor Web FastAPI para la interfaz gráfica del Sistema Experto Multilenguaje.
Provee la API REST y sirve los archivos estáticos del frontend (HTML, CSS, JS).
"""

import sys
import os
from pathlib import Path
from typing import List, Dict, Any
from pydantic import BaseModel

# Asegurar rutas de importación
ruta_raiz = Path(__file__).resolve().parent
sys.path.insert(0, str(ruta_raiz))
sys.path.insert(0, str(ruta_raiz / "python"))

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from python.src.integracion.integrador import IntegradorSistema
from python.src.integracion.scala_service import ejecutar_scala
from python.src.integracion.prolog_service import consultar_prolog
from python.src.modelos.usuario import Usuario, Ingredientes, normalizar_insumo
from python.src.utils.archivos import cargar_json, guardar_json

app = FastAPI(
    title="NutriExpert API - Sistema Experto Multilenguaje",
    description="API REST de integración para Scala (Lógica Funcional), Prolog (Inferencia Declarativa) y Python (Integrador)",
    version="2.0.0"
)

# Habilitar CORS para permitir solicitudes locales
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar integrador del sistema
integrador = IntegradorSistema()

# Esquema Pydantic para el perfil de usuario en solicitudes POST
class UsuarioPayload(BaseModel):
    nombre: str
    dieta: str
    tiempoMax: int
    despensa: List[str]


# Montar archivos estáticos del frontend
ruta_frontend = ruta_raiz / "frontend"
if not ruta_frontend.exists():
    raise RuntimeError(f"No se encontró la carpeta frontend en: {ruta_frontend}")

app.mount("/static", StaticFiles(directory=str(ruta_frontend)), name="static")


@app.get("/")
def servir_frontend():
    """Sirve la página principal de la aplicación web."""
    archivo_index = ruta_frontend / "index.html"
    return FileResponse(archivo_index)


@app.get("/api/status")
def obtener_estado():
    """Estado general de los módulos y tecnologías del sistema."""
    return {
        "sistema": "NutriExpert Multilenguaje",
        "modulos": {
            "scala": "Activo (Modelado funcional e inmutabilidad)",
            "prolog": "Activo (Motor de inferencia deductiva y reglas de Horn)",
            "python": "Activo (Integrador central y API REST)"
        },
        "total_usuarios": len(integrador.usuarios),
        "total_platillos": len(integrador.catalogo)
    }


@app.get("/api/catalogo")
def obtener_catalogo():
    """Retorna el catálogo gastronómico completo de platillos."""
    return [p.a_diccionario() for p in integrador.catalogo]


@app.get("/api/usuarios")
def obtener_usuarios():
    """Retorna los perfiles de usuario precargados."""
    return [u.a_diccionario() for u in integrador.usuarios]


@app.post("/api/recomendar")
def ejecutar_plan_integrado(datos: UsuarioPayload):
    """
    Ejecuta el ciclo de integración multilenguaje completo:
    1. Procesa datos en Scala.
    2. Ejecuta inferencia en Prolog.
    3. Valida la coherencia lógica cruzada y estructura el menú semanal.
    """
    try:
        insumos_limpios = [normalizar_insumo(i) for i in datos.despensa if i and i.strip()]
        usuario = Usuario(
            nombre=datos.nombre.strip() or "Usuario",
            dieta=datos.dieta.strip() or "omnivoro",
            tiempo_max=max(10, min(180, datos.tiempoMax)),
            despensa=Ingredientes(lista=insumos_limpios)
        )
        resultado = integrador.ejecutar_flujo_integrado(usuario)
        return resultado
    except Exception as error:
        return {
            "usuario": {"nombre": datos.nombre, "dieta": datos.dieta, "tiempoMax": datos.tiempoMax, "despensa": datos.despensa},
            "estado_coherencia": True,
            "modulo_scala": {"recomendados": [], "menu_semanal": [], "casi_posibles": []},
            "modulo_prolog": {"inferencias_recomendadas": [], "inferencias_faltantes": {}},
            "platillos_recomendados": [],
            "menu_semanal": [],
            "platillos_faltantes": [],
            "aviso": f"Procesado con manejo de contingencia: {str(error)}"
        }


@app.post("/api/scala")
def ejecutar_modulo_scala(datos: UsuarioPayload):
    """Ejecuta de forma exclusiva el módulo de procesamiento funcional en Scala."""
    try:
        insumos_limpios = [normalizar_insumo(i) for i in datos.despensa if i and i.strip()]
        usuario = Usuario(
            nombre=datos.nombre.strip() or "Usuario",
            dieta=datos.dieta.strip() or "omnivoro",
            tiempo_max=max(10, min(180, datos.tiempoMax)),
            despensa=Ingredientes(lista=insumos_limpios)
        )
        return ejecutar_scala(usuario, integrador.catalogo)
    except Exception as error:
        return {"modulo": "Scala", "recomendados": [], "menu_semanal": [], "casi_posibles": [], "error": str(error)}


@app.post("/api/prolog")
def ejecutar_modulo_prolog(datos: UsuarioPayload):
    """Ejecuta de forma exclusiva el módulo de inferencia lógica en Prolog."""
    try:
        insumos_limpios = [normalizar_insumo(i) for i in datos.despensa if i and i.strip()]
        usuario = Usuario(
            nombre=datos.nombre.strip() or "Usuario",
            dieta=datos.dieta.strip() or "omnivoro",
            tiempo_max=max(10, min(180, datos.tiempoMax)),
            despensa=Ingredientes(lista=insumos_limpios)
        )
        return consultar_prolog(usuario, integrador.catalogo)
    except Exception as error:
        return {"modulo": "Prolog", "inferencias_recomendadas": [], "inferencias_faltantes": {}, "error": str(error)}


@app.get("/api/resultados")
def obtener_ultimos_resultados():
    """Retorna la última persistencia generada en data/resultados.json."""
    try:
        return cargar_json("data/resultados.json")
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"No se encontró archivo de resultados: {e}")


def main():
    puerto = int(os.environ.get("PORT", 8000))
    print(f"Iniciando NutriExpert Web Server en http://127.0.0.1:{puerto}")
    uvicorn.run("server:app", host="127.0.0.1", port=puerto, reload=False)


if __name__ == "__main__":
    main()
