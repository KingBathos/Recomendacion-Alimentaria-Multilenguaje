"""
Módulo integrador del sistema: integrador.py
Responsabilidad: Integración, gestión de datos y comunicación entre lenguajes.

Conecta de forma sinérgica:
- Scala (Lógica principal y procesamiento funcional)
- Prolog (Base de conocimientos e inferencia lógica)
- Python (Adquisición de datos, integración y presentación de resultados)
"""

from typing import List, Dict, Any, Optional
from ..modelos.usuario import Usuario
from ..modelos.platillo import Platillo
from ..utils.archivos import cargar_json, guardar_json
from .scala_service import ejecutar_scala
from .prolog_service import consultar_prolog, MAPA_PLATILLOS


class IntegradorSistema:
    """
    Clase integradora que coordina el flujo de datos y la comunicación
    entre los componentes desarrollados en Scala, Prolog y Python.
    """

    def __init__(self):
        self.usuarios: List[Usuario] = []
        self.catalogo: List[Platillo] = []
        self._cargar_datos_iniciales()

    def _cargar_datos_iniciales(self) -> None:
        """Carga los registros de usuarios y platillos desde los archivos JSON."""
        datos_usuarios = cargar_json("data/usuarios.json")
        self.usuarios = [Usuario.desde_diccionario(u) for u in datos_usuarios]

        datos_platillos = cargar_json("data/platillos.json")
        self.catalogo = [Platillo.desde_diccionario(p) for p in datos_platillos]

    def buscar_usuario(self, nombre: str) -> Optional[Usuario]:
        """Busca un usuario por su nombre dentro de la colección."""
        for u in self.usuarios:
            if u.nombre.lower() == nombre.lower():
                return u
        return None

    def ejecutar_flujo_integrado(self, usuario: Usuario) -> Dict[str, Any]:
        """
        Ejecuta el ciclo de integración multilenguaje:
        1. Python obtiene los datos del perfil del usuario.
        2. Scala procesa la lógica principal, filtrado y menú semanal.
        3. Prolog realiza las inferencias lógicas en base a hechos y reglas.
        4. Python valida la coherencia entre ambos módulos y estructura el resultado final.
        """
        # Fase 1: Procesamiento funcional en Scala
        resultado_scala = ejecutar_scala(usuario, self.catalogo)

        # Fase 2: Inferencia lógica en Prolog
        resultado_prolog = consultar_prolog(usuario, self.catalogo)

        # Fase 3: Validación y consolidación de resultados
        nombres_scala = {p["nombre"] for p in resultado_scala["recomendados"]}
        ids_prolog = set(resultado_prolog["inferencias_recomendadas"])
        nombres_prolog = {MAPA_PLATILLOS.get(pid, pid) for pid in ids_prolog}

        # Coherencia entre ambos paradigmas
        coherencia_valida = (nombres_scala == nombres_prolog)

        resultado_final = {
            "usuario": usuario.a_diccionario(),
            "estado_coherencia": coherencia_valida,
            "modulo_scala": resultado_scala,
            "modulo_prolog": resultado_prolog,
            "platillos_recomendados": resultado_scala["recomendados"],
            "menu_semanal": resultado_scala["menu_semanal"],
            "platillos_faltantes": resultado_scala["casi_posibles"]
        }

        # Persistencia del resultado generado
        guardar_json("data/resultados.json", resultado_final)

        return resultado_final

