"""
Programa principal del Sistema Experto de Planificación Alimentaria Multilenguaje.
Permite el acceso interactivo y por argumentos a todas las funciones del sistema por terminal:
- Flujo integrado (Python + Scala + Prolog)
- Procesamiento funcional exclusivo en Scala
- Inferencia lógica deductiva exclusiva en Prolog
- Consulta y visualización del catálogo de platillos
- Consulta y creación interactiva de perfiles de usuario
- Análisis de ingredientes faltantes y menú semanal
"""

import sys
import json
from pathlib import Path

# Ajustar la ruta para permitir importaciones modulares
ruta_raiz = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ruta_raiz))

from src.integracion.integrador import IntegradorSistema
from src.integracion.scala_service import ejecutar_scala
from src.integracion.prolog_service import consultar_prolog, MAPA_PLATILLOS
from src.modelos.usuario import Usuario, Ingredientes
from src.modelos.platillo import Platillo
from src.utils.archivos import cargar_json


def imprimir_encabezado() -> None:
    linea = "=" * 70
    print(linea)
    print("   SISTEMA EXPERTO DE PLANIFICACIÓN DE MENÚ SEMANAL MULTILENGUAJE")
    print("   Integración: Python (Integrador) + Scala (Lógica) + Prolog (Reglas)")
    print(linea)


def mostrar_resultado_integrado(resultado: dict) -> None:
    linea = "-" * 70
    usuario = resultado["usuario"]

    print("\n" + linea)
    print(" [1] INFORMACIÓN DEL USUARIO REGISTRADO (PYTHON)")
    print(linea)
    print(f" Nombre: {usuario['nombre']}")
    print(f" Régimen dietario: {usuario['dieta']}")
    print(f" Tiempo máximo de preparación: {usuario['tiempoMax']} minutos")
    print(f" Despensa disponible ({len(usuario['despensa'])} insumos): {', '.join(usuario['despensa'])}")

    print("\n" + linea)
    print(" [2] PROCESAMIENTO FUNCIONAL (SCALA)")
    print(linea)
    print(" -> Evaluación de restricciones, funciones de orden superior y colecciones inmutables.")
    if resultado["platillos_recomendados"]:
        for p in resultado["platillos_recomendados"]:
            print(f"    * {p['nombre']:<28} ({p['tiempo']} min) [Tipo: {p['tipo']}]")
    else:
        print("    * No se identificaron platillos viables con la despensa actual.")

    print("\n" + linea)
    print(" [3] INFERENCIA LÓGICA DECLARATIVA (PROLOG)")
    print(linea)
    print(" -> Evaluación mediante unificación de términos y resolución de reglas de Horn.")
    inferencias = resultado["modulo_prolog"]["inferencias_recomendadas"]
    print(f" -> Predicado principal: recomendar({usuario['nombre'].lower()}, Platillo)")
    print(f" -> Hechos inferidos como verdaderos: {inferencias}")

    coherencia = "VALIDADA (100% de coincidencia)" if resultado["estado_coherencia"] else "DISCREPANCIA DETECTADA"
    print(f" -> Coherencia entre paradigmas: {coherencia}")

    print("\n" + linea)
    print(" [4] RESULTADO CONSOLIDADO: MENÚ SEMANAL")
    print(linea)
    for item in resultado["menu_semanal"]:
        print(f" {item['dia']:<12}: {item['platillo']}")

    print("\n" + linea)
    print(" [5] REPORTE DE INSUMOS FALTANTES PARA PLATILLOS COMPATIBLES")
    print(linea)
    if resultado["platillos_faltantes"]:
        for item in resultado["platillos_faltantes"]:
            faltantes_str = ", ".join(item["faltantes"])
            print(f" -> {item['platillo']} ({item['tiempo']} min): Faltan [{faltantes_str}]")
    else:
        print(" -> Todos los platillos compatibles cuentan con disponibilidad total de insumos.")

    print("\n" + "=" * 70)
    print(" Flujo completado exitosamente. Datos exportados a 'data/resultados.json'.")
    print("=" * 70)


def mostrar_catalogo(integrador: IntegradorSistema) -> None:
    linea = "-" * 75
    print("\n" + linea)
    print(f"{'#':<3} {'Platillo':<26} {'Tipo':<14} {'Sin Gluten':<12} {'Minutos':<9} {'Ingredientes requeridos'}")
    print(linea)
    for idx, p in enumerate(integrador.catalogo, 1):
        gluten_str = "Sí" if p.sin_gluten else "No"
        req_str = ", ".join(p.requeridos)
        print(f"{idx:<3} {p.nombre:<26} {p.tipo:<14} {gluten_str:<12} {p.tiempo:<9} {req_str}")
    print(linea)


def mostrar_usuarios(integrador: IntegradorSistema) -> None:
    linea = "-" * 75
    print("\n" + linea)
    print(f"{'#':<3} {'Nombre':<12} {'Dieta':<15} {'Tiempo Máx':<12} {'Despensa actual'}")
    print(linea)
    for idx, u in enumerate(integrador.usuarios, 1):
        despensa_str = ", ".join(u.despensa.lista)
        print(f"{idx:<3} {u.nombre:<12} {u.dieta:<15} {u.tiempo_max:<2} min      {despensa_str}")
    print(linea)


def seleccionar_o_crear_usuario(integrador: IntegradorSistema) -> Usuario:
    print("\nUsuarios registrados:")
    for idx, u in enumerate(integrador.usuarios, 1):
        print(f"  {idx}. {u.nombre} (Dieta: {u.dieta}, Tiempo máx: {u.tiempo_max} min)")
    print(f"  {len(integrador.usuarios) + 1}. [Ingresar un nuevo usuario interactivo]")

    opcion = input(f"\nSeleccione una opción (1-{len(integrador.usuarios) + 1}) [defecto 1]: ").strip()
    if not opcion:
        return integrador.usuarios[0]

    try:
        idx_sel = int(opcion)
        if 1 <= idx_sel <= len(integrador.usuarios):
            return integrador.usuarios[idx_sel - 1]
        elif idx_sel == len(integrador.usuarios) + 1:
            return crear_usuario_interactivo(integrador)
    except ValueError:
        pass

    print("[Aviso] Opción no válida. Se utilizará el usuario 1 por defecto.")
    return integrador.usuarios[0]


def crear_usuario_interactivo(integrador: IntegradorSistema) -> Usuario:
    print("\n--- Registro de Nuevo Perfil de Usuario ---")
    nombre = input("Nombre del usuario: ").strip() or "Invitado"

    print("Tipos de dieta: 1. vegetariano | 2. vegano | 3. sin_gluten | 4. omnivoro")
    mapa_dietas = {"1": "vegetariano", "2": "vegano", "3": "sin_gluten", "4": "omnivoro"}
    opc_dieta = input("Seleccione el número de dieta (1-4) [defecto 4]: ").strip()
    dieta = mapa_dietas.get(opc_dieta, "omnivoro")

    try:
        tiempo = int(input("Tiempo máximo para cocinar en minutos [defecto 30]: ").strip() or "30")
    except ValueError:
        tiempo = 30

    print("Ingrese los ingredientes disponibles en la despensa separados por comas.")
    print("Ejemplo: pasta, tomate, queso, huevo, papa, cebolla")
    ing_input = input("Despensa: ").strip()
    if ing_input:
        lista_ing = [i.strip().lower() for i in ing_input.split(",") if i.strip()]
    else:
        lista_ing = ["papa", "huevo", "cebolla"]

    nuevo_usuario = Usuario(
        nombre=nombre,
        dieta=dieta,
        tiempo_max=tiempo,
        despensa=Ingredientes(lista=lista_ing)
    )
    integrador.usuarios.append(nuevo_usuario)
    print(f"\n[Éxito] Usuario '{nombre}' registrado correctamente.")
    return nuevo_usuario


def ejecutar_solo_scala(integrador: IntegradorSistema, usuario: Usuario) -> None:
    linea = "-" * 70
    print("\n" + linea)
    print(f" EJECUCIÓN EXCLUSIVA: MÓDULO SCALA (LÓGICA FUNCIONAL)")
    print(f" Perfil evaluado: {usuario.nombre} | Dieta: {usuario.dieta} | Tiempo: {usuario.tiempo_max} min")
    print(linea)

    resultado_scala = ejecutar_scala(usuario, integrador.catalogo)

    print("\n[Platillos Recomendados (Filtrado Funcional de Catálogo)]:")
    if resultado_scala["recomendados"]:
        for p in resultado_scala["recomendados"]:
            print(f"  * {p['nombre']:<28} ({p['tiempo']} min) [Tipo: {p['tipo']}]")
    else:
        print("  * No hay platillos preparables con los ingredientes actuales.")

    print("\n[Menú Semanal (Rotación Cíclica de Lunes a Domingo)]:")
    for item in resultado_scala["menu_semanal"]:
        print(f"  {item['dia']:<12}: {item['platillo']}")

    print("\n[Platillos Compatibles pero con Insumos Faltantes]:")
    for item in resultado_scala["casi_posibles"]:
        print(f"  * {item['platillo']:<26} (Faltan: {', '.join(item['faltantes'])})")
    print(linea)


def ejecutar_solo_prolog(integrador: IntegradorSistema, usuario: Usuario) -> None:
    linea = "-" * 70
    print("\n" + linea)
    print(f" EJECUCIÓN EXCLUSIVA: MÓDULO PROLOG (INFERENCIA DECLARATIVA)")
    print(f" Perfil evaluado: {usuario.nombre} | Dieta: {usuario.dieta} | Tiempo: {usuario.tiempo_max} min")
    print(linea)

    resultado_prolog = consultar_prolog(usuario, integrador.catalogo)

    print("\n[Consultas a la Base de Conocimientos]:")
    print(f" ?- apto_dieta({usuario.nombre.lower()}, P).")
    print(f" ?- cabe_en_tiempo({usuario.nombre.lower()}, P).")
    print(f" ?- tiene_todo({usuario.nombre.lower()}, P).")
    print(f" ?- recomendar({usuario.nombre.lower()}, Platillo).")

    print("\n[Platillos Inferidos como Verdaderos]:")
    inferencias = resultado_prolog["inferencias_recomendadas"]
    if inferencias:
        for pid in inferencias:
            nombre_plato = MAPA_PLATILLOS.get(pid, pid)
            print(f"  * {pid:<22} -> {nombre_plato}")
    else:
        print("  * Ningún platillo cumple simultáneamente las cláusulas de Horn.")

    print("\n[Deducción de Insumos Faltantes con falta_ingrediente/3]:")
    for pid, faltantes in resultado_prolog["inferencias_faltantes"].items():
        nombre_plato = MAPA_PLATILLOS.get(pid, pid)
        print(f"  * {nombre_plato:<26}: {faltantes}")
    print(linea)


def menu_interactivo(integrador: IntegradorSistema) -> None:
    while True:
        imprimir_encabezado()
        print("\n MENÚ PRINCIPAL - SELECCIÓN DE FUNCIONES POR TERMINAL")
        print(" ----------------------------------------------------")
        print(" 1. Ejecutar flujo integrado completo (Python + Scala + Prolog)")
        print(" 2. Ejecutar exclusivamente módulo Scala (Lógica funcional)")
        print(" 3. Ejecutar exclusivamente módulo Prolog (Inferencia declarativa)")
        print(" 4. Consultar catálogo gastronómico completo")
        print(" 5. Consultar perfiles de usuario y despensas registradas")
        print(" 6. Registrar un nuevo perfil de usuario interactivamente")
        print(" 7. Ver último resultado exportado (data/resultados.json)")
        print(" 0. Salir")
        print(" ----------------------------------------------------")

        opcion = input(" Ingrese una opción (0-7): ").strip()

        if opcion == "1":
            usuario = seleccionar_o_crear_usuario(integrador)
            resultado = integrador.ejecutar_flujo_integrado(usuario)
            mostrar_resultado_integrado(resultado)
            input("\nPresione [Enter] para volver al menú...")

        elif opcion == "2":
            usuario = seleccionar_o_crear_usuario(integrador)
            ejecutar_solo_scala(integrador, usuario)
            input("\nPresione [Enter] para volver al menú...")

        elif opcion == "3":
            usuario = seleccionar_o_crear_usuario(integrador)
            ejecutar_solo_prolog(integrador, usuario)
            input("\nPresione [Enter] para volver al menú...")

        elif opcion == "4":
            mostrar_catalogo(integrador)
            input("\nPresione [Enter] para volver al menú...")

        elif opcion == "5":
            mostrar_usuarios(integrador)
            input("\nPresione [Enter] para volver al menú...")

        elif opcion == "6":
            crear_usuario_interactivo(integrador)
            input("\nPresione [Enter] para volver al menú...")

        elif opcion == "7":
            try:
                datos = cargar_json("data/resultados.json")
                print("\nContenido actual de 'data/resultados.json':")
                print(json.dumps(datos, indent=2, ensure_ascii=False)[:1200] + "\n...")
            except Exception as e:
                print(f"[Aviso] No se pudo leer el archivo: {e}")
            input("\nPresione [Enter] para volver al menú...")

        elif opcion == "0":
            print("\nFinalizando el sistema. ¡Hasta pronto!\n")
            break
        else:
            print("\n[Aviso] Opción no reconocida. Intente nuevamente.")


def main() -> None:
    integrador = IntegradorSistema()

    # Si se pasan banderas o argumentos por línea de comandos:
    if len(sys.argv) > 1:
        arg = sys.argv[1].strip()

        if arg in ["--menu", "-m", "--interactivo", "-i"]:
            menu_interactivo(integrador)
            return

        if arg in ["--catalogo", "-c"]:
            imprimir_encabezado()
            mostrar_catalogo(integrador)
            return

        if arg in ["--usuarios", "-u"]:
            imprimir_encabezado()
            mostrar_usuarios(integrador)
            return

        if arg in ["--scala", "-s"]:
            imprimir_encabezado()
            nombre = sys.argv[2] if len(sys.argv) > 2 else "Gabriel"
            usuario = integrador.buscar_usuario(nombre) or integrador.usuarios[0]
            ejecutar_solo_scala(integrador, usuario)
            return

        if arg in ["--prolog", "-p"]:
            imprimir_encabezado()
            nombre = sys.argv[2] if len(sys.argv) > 2 else "Gabriel"
            usuario = integrador.buscar_usuario(nombre) or integrador.usuarios[0]
            ejecutar_solo_prolog(integrador, usuario)
            return

        # Si se pasa un nombre de usuario directamente (ej. "py main.py Maria")
        if not arg.startswith("-"):
            imprimir_encabezado()
            usuario = integrador.buscar_usuario(arg)
            if not usuario:
                print(f"[Aviso] Usuario '{arg}' no encontrado. Utilizando Gabriel.")
                usuario = integrador.usuarios[0]
            resultado = integrador.ejecutar_flujo_integrado(usuario)
            mostrar_resultado_integrado(resultado)
            return

    # Si se ejecuta directamente sin argumentos y en una terminal interactiva:
    if sys.stdin.isatty():
        menu_interactivo(integrador)
    else:
        # Modo no interactivo de respaldo (para scripts o pruebas automatizadas)
        imprimir_encabezado()
        usuario = integrador.usuarios[0]
        resultado = integrador.ejecutar_flujo_integrado(usuario)
        mostrar_resultado_integrado(resultado)


if __name__ == "__main__":
    main()
