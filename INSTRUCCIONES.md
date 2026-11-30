# Guía Rápida de Instalación y Funcionamiento

**Sistema Experto de Planificación de Menú Semanal Multilenguaje (NutriExpert)**  
*Integración de Paradigmas: Scala (Funcional) + Prolog (Lógico) + Python (Integrador & Web API)*  
*Universidad Tecnológica del Perú (UTP) - Curso: Lenguajes de Programación*  

---

## 1. Requisitos Previos

* **Sistema Operativo:** Windows 10 u 11 (también compatible con Linux y macOS).
* **Python:** Versión 3.10 o superior (verificable con `py --version` o `python --version`).
* **Frontend:** No requiere Node.js, npm ni herramientas complejas de empaquetado; el cliente se ejecuta de manera nativa en cualquier navegador web moderno.

---

## 2. Ejecución Rápida con un Solo Clic (Windows)

El proyecto incluye scripts por lotes (`.bat`) configurados para su ejecución inmediata:

1. **[Recomendado] Iniciar la Interfaz Web:**
   * Ejecutar haciendo doble clic en `iniciar_interfaz_web.bat`.
   * El script levantará el servidor HTTP y abrirá automáticamente el navegador en:
     `http://127.0.0.1:8000`
2. **Iniciar la Consola Interactiva (CLI):**
   * Ejecutar haciendo doble clic en `iniciar_consola_cli.bat`.
   * Desplegará el menú interactivo con 7 opciones para pruebas, consultas y registro de perfiles.
3. **Instalar Dependencias:**
   * Si se ejecuta por primera vez en un equipo nuevo, hacer doble clic en `instalar_dependencias.bat`.

---

## 3. Ejecución Manual desde Terminal (PowerShell / CMD)

Abrir una consola en el directorio raíz del proyecto:

### A. Instalación de dependencias
```powershell
py -m pip install -r python/requirements.txt
```

### B. Iniciar el Servidor Web (Frontend y API REST)
```powershell
py server.py
```
* **Aplicación Web:** `http://127.0.0.1:8000`
* **Documentación interactiva Swagger UI:** `http://127.0.0.1:8000/docs`
* **Esquema OpenAPI JSON:** `http://127.0.0.1:8000/openapi.json`

### C. Iniciar la Consola Interactiva (CLI)
```powershell
py python/src/main.py
```

### D. Atajos directos por línea de comandos
```powershell
py python/src/main.py Gabriel       # Flujo integrado completo para Gabriel
py python/src/main.py Maria         # Flujo integrado completo para María
py python/src/main.py --catalogo    # Catálogo culinario con tiempos e insumos
py python/src/main.py --usuarios    # Usuarios registrados y sus despensas
py python/src/main.py --scala       # Evaluación funcional exclusiva en Scala
py python/src/main.py --prolog      # Inferencia deductiva exclusiva en Prolog
```

---

## 4. Ejecución Independiente de Módulos (Auditoría Aislada)

* **Módulo Scala (con SBT instalado):**
  ```powershell
  cd scala
  sbt run
  ```

* **Módulo Prolog (con SWI-Prolog instalado):**
  ```prolog
  swipl prolog/reglas.pl
  ?- recomendar(gabriel, Platillo).
  ?- falta_ingrediente(gabriel, ensalada_quinua, Insumo).
  ```

> [!NOTE]
> **Portabilidad garantizada:** El integrador en Python cuenta con evaluadores de respaldo integrados que garantizan el funcionamiento completo de la lógica funcional y deductiva en cualquier computadora, incluso si SBT o SWI-Prolog no se encuentran configurados en el `PATH` del sistema.

---

## 5. Estructura del Repositorio

* `server.py`: Servidor HTTP en FastAPI que expone la API REST y sirve el frontend.
* `iniciar_interfaz_web.bat`: Script de inicio rápido de la interfaz web con 1 clic.
* `iniciar_consola_cli.bat`: Script de inicio rápido de la consola por terminal con 1 clic.
* `instalar_dependencias.bat`: Script de instalación automática de paquetes Python.
* `frontend/`: Interfaz gráfica web moderna (HTML5, CSS3, JavaScript vanilla).
* `data/`: Archivos JSON de perfiles (`usuarios.json`), recetas (`platillos.json`, catálogo ampliado a 20 platillos y 30 ingredientes) y resultados (`resultados.json`).
* `python/`: Módulo integrador, modelos, utilidades y consola interactiva (CLI).
* `scala/`: Lógica funcional en Scala 2.13 (modelos inmutables y servicio de menús).
* `prolog/`: Base de conocimientos (`hechos.pl`) y motor de inferencia (`reglas.pl`).
* `.archify/`: Diagramas interactivos autónomos en HTML (Arquitectura, Secuencia y Clases) listos para abrir en cualquier navegador web.
* `pruebas/`: Evidencias documentales de pruebas unitarias y de integración.
* `docs/`: Diapositivas para la presentación final (`presentacion_final.md`).
* `README.md`: Documentación técnica general.
* `Lenguajde de Porgramación Avance de Proyecto.docx.md`: Informe técnico formal del proyecto (18 secciones).
