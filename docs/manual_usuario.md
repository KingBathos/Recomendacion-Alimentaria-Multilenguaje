# Manual de Usuario - NutriExpert

**Sistema Experto de Planificación de Menú Semanal Multilenguaje**  
**Tecnologías:** Scala (Funcional) + Prolog (Lógico) + Python (Integrador y FastAPI)

---

## 1. Requisitos Previos

* **Sistema Operativo:** Windows 10 / 11 (compatible también con Linux y macOS).
* **Python:** Versión 3.10 o superior (`py --version` o `python --version`).
* **Dependencias Python:** `fastapi` y `uvicorn` (instalables con `instalar_dependencias.bat` o `py -m pip install -r python/requirements.txt`).
* **Navegador Web:** Cualquier navegador moderno (no requiere Node.js ni empaquetadores).

---

## 2. Inicio Rápido con 1 Clic (Windows)

En la raíz del proyecto se encuentran tres scripts ejecutables:
1. `instalar_dependencias.bat`: Instala o actualiza `fastapi` y `uvicorn` (ejecutar la primera vez).
2. `iniciar_interfaz_web.bat`: Inicia el servidor FastAPI y abre automáticamente la interfaz web en `http://127.0.0.1:8000`.
3. `iniciar_consola_cli.bat`: Abre la consola interactiva por terminal.

---

## 3. Cómo Iniciar la Interfaz Web

Desde una terminal en la raíz del proyecto, ejecute:

```powershell
py server.py
```

Luego acceda en su navegador a:
* **Aplicación Web (SPA):** `http://127.0.0.1:8000`
* **Documentación API (Swagger UI):** `http://127.0.0.1:8000/docs`
* **Esquema OpenAPI JSON:** `http://127.0.0.1:8000/openapi.json`

### Uso de la Interfaz Web
* **Panel de Preferencias (izquierda):**
  1. Seleccione un régimen dietario (`omnivoro`, `vegetariano`, `vegano`, `sin_gluten`, `bajo_en_glucosa`).
  2. Gestione su despensa agregando o quitando ingredientes mediante chips interactivos o sugerencias rápidas.
  3. Ajuste el tiempo máximo de preparación con el control deslizante (15 a 60 minutos).
  4. Presione **Generar Menú Semanal**.
* **Dashboard de Resultados (derecha):**
  * **Platillos Viables:** Recetas listas para preparar con los insumos actuales.
  * **Menú Semanal:** Distribución automática de lunes a domingo.
  * **Lista de Compras:** Platillos compatibles por dieta y tiempo que requieren comprar ingredientes faltantes.
  * **Catálogo Gastronómico:** Tabla interactiva de los 20 platillos registrados con buscador en tiempo real.

---

## 4. Cómo Iniciar la Consola Interactiva (CLI)

Desde una terminal en la raíz del proyecto, ejecute:

```powershell
py python/src/main.py
```

### Opciones del Menú Interactivo
La consola despliega un menú guiado con **7 opciones**:
1. **Ejecutar flujo integrado para un usuario precargado** (Gabriel, María, Carla o Pedro).
2. **Ingresar un nuevo perfil personalizado** (nombre, dieta, tiempo máximo y lista de ingredientes).
3. **Ver catálogo completo de platillos** (20 recetas con tipo, gluten, tiempo e ingredientes requeridos).
4. **Ver usuarios registrados y sus despensas**.
5. **Ejecutar exclusivamente el módulo funcional (Scala)**.
6. **Ejecutar exclusivamente el motor lógico (Prolog)**.
7. **Salir del programa**.

### Atajos Directos por Línea de Comandos
```powershell
py python/src/main.py Gabriel       # Ejecuta el flujo integrado completo para Gabriel
py python/src/main.py Maria         # Ejecuta el flujo integrado completo para María
py python/src/main.py Carla         # Ejecuta el flujo integrado completo para Carla
py python/src/main.py Pedro         # Ejecuta el flujo integrado completo para Pedro
py python/src/main.py --catalogo    # Lista los 20 platillos del catálogo
py python/src/main.py --usuarios    # Muestra los 4 perfiles precargados
py python/src/main.py --scala       # Prueba únicamente la evaluación funcional (Scala)
py python/src/main.py --prolog      # Prueba únicamente la inferencia lógica (Prolog)
```

---

## 5. Perfiles Precargados (`data/usuarios.json`)

| Perfil | Dieta | Tiempo Máximo | Despensa Inicial |
| :--- | :--- | :---: | :--- |
| **Gabriel** | `vegetariano` | 30 min | `pasta`, `tomate`, `queso`, `huevo`, `papa`, `cebolla`, `espinaca`, `albahaca` |
| **María** | `vegano` | 45 min | `quinua`, `tomate`, `palta`, `limon`, `lentejas`, `zanahoria`, `cebolla` |
| **Carla** | `sin_gluten` | 40 min | `huevo`, `papa`, `cebolla`, `lentejas`, `zanahoria` |
| **Pedro** | `omnivoro` | 35 min | `carne`, `cebolla`, `tomate`, `papa`, `arroz`, `zanahoria`, `huevo` |

---

## 6. Ejecución Independiente de Módulos (Opcional)

* **Módulo Scala (requiere SBT instalado):**
  ```powershell
  cd scala
  sbt "runMain app.Main"
  ```
* **Módulo Prolog (requiere SWI-Prolog instalado):**
  ```powershell
  swipl -q -s prolog/consultas.pl
  ```
  O de forma interactiva:
  ```prolog
  swipl prolog/reglas.pl
  ?- recomendar(gabriel, Platillo).
  ?- recomendar(pedro, Platillo).
  ```
