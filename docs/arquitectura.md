# Arquitectura del Sistema - NutriExpert

**Proyecto:** Sistema Experto de Planificación de Menú Semanal Multilenguaje  
**Integración de Paradigmas:** Scala (Funcional) + Prolog (Lógico) + Python (Integrador y API REST)

---

## 1. Visión General de la Arquitectura

El sistema adopta una arquitectura integrada con flujo centralizado en **Python**, el cual conecta y coordina el módulo de procesamiento funcional en **Scala** y el módulo de inferencia declarativa en **Prolog**, alimentando tanto a la interfaz gráfica web (SPA) como a la consola interactiva (CLI).

```
                            USUARIO
                               |
                +--------------+--------------+
                |                             |
                v                             v
       [ Interfaz Web ]             [ Terminal CLI ]
       (HTML5 / CSS / JS)            (py python/src/main.py)
                |                             |
                +--------------+--------------+
                               |
                               v
                     +-------------------+
                     |      PYTHON       |
                     | Integrador & API  |
                     +---------+---------+
                               |
               +---------------+---------------+
               |                               |
               v                               v
       +---------------+               +---------------+
       |     SCALA     |               |    PROLOG     |
       +-------+-------+               +-------+-------+
               |                               |
               v                               v
        Lógica principal                Base de reglas
        y Procesamiento                 e Inferencia
               |                               |
               +---------------+---------------+
                               |
                               v
                     +-------------------+
                     |     RESULTADO     |
                     |  Consolidación y  |
                     |   Menú Semanal    |
                     +-------------------+
```

---

## 2. Tabla de Responsabilidades por Tecnología

| Tecnología | Rol Arquitectónico | Responsabilidad en el Sistema |
| :--- | :--- | :--- |
| **Frontend Web** | Presentación e Interacción | Interfaz gráfica SPA responsiva en diseño de 2 columnas, paleta Azul Zafiro y Slate Navy, gestión interactiva de despensa mediante chips, ajuste de tiempo con sliders y visualización de resultados en 4 pestañas. |
| **Scala** | Lógica Funcional | Define el modelo inmutable de datos (`Usuario`, `Ingredientes`, `Platillo`), ejecuta el filtrado funcional de platillos con funciones de orden superior, calcula los tiempos de preparación y distribuye secuencialmente el menú semanal. |
| **Prolog** | Inferencia Declarativa | Almacena los hechos de los 20 platillos, 30 ingredientes y perfiles en `hechos.pl`; ejecuta las reglas de compatibilidad de dieta (`apto_dieta/2`), límites de tiempo (`cabe_en_tiempo/2`), suficiencia de insumos (`tiene_todo/2`), faltantes (`falta_ingrediente/3`) y recomendación (`recomendar/2` y `recomendar_directo/2`). |
| **Python** | Integración y API REST | Provee el servidor HTTP (FastAPI), gestiona la persistencia en JSON (`data/platillos.json`, `usuarios.json`, `resultados.json`), coordina la ejecución entre Scala y Prolog, valida la coherencia cruzada entre paradigmas y expone la API REST para el frontend. |

---

## 3. Diseño Modular del Repositorio

El repositorio separa de forma desacoplada la presentación, la integración, el procesamiento funcional, la inferencia lógica y los datos:

* `server.py`: Punto de entrada del servidor HTTP FastAPI y servicio de archivos estáticos.
* `frontend/`: Capa de presentación SPA (`index.html`, `style.css`, `app.js`) con iconografía SVG nativa.
* `data/`: Datos en formato JSON (`platillos.json` con 20 platillos, `usuarios.json` con 4 perfiles y `resultados.json`).
* `scala/src/main/scala/app/`:
  * `modelos/Modelos.scala`: *Case classes* inmutables (`Usuario`, `Ingredientes`, `Platillo`).
  * `datos/Catalogo.scala`: Catálogo funcional sincronizado de 20 platillos.
  * `servicios/MenuService.scala`: Filtrado funcional, cálculo de faltantes y rotación semanal.
  * `Main.scala`: Punto de entrada autónomo para verificación con `sbt "runMain app.Main"`.
* `prolog/`:
  * `hechos.pl`: Base de hechos declarativos de platillos, ingredientes y perfiles (`gabriel`, `maria`, `carla`, `pedro`).
  * `recomendaciones.pl`: Reglas de recomendación directa (`recomendar_directo/2`).
  * `reglas.pl`: Motor principal de inferencia que carga `hechos.pl` y `recomendaciones.pl`.
  * `consultas.pl`: Script ejecutable de verificación de consultas lógicas.
* `python/src/`:
  * `integracion/integrador.py`: Módulo integrador central (`IntegradorSistema`) y validación de coherencia.
  * `integracion/scala_service.py` y `prolog_service.py`: Servicios de comunicación y respaldo multiparadigma.
  * `modelos/` y `utils/`: Esquemas de dominio y lectura/escritura JSON.
  * `main.py`: Consola interactiva (CLI).

---

## 4. Especificación de la API REST

| Método | Endpoint | Descripción | Entrada / Salida |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Sirve la interfaz gráfica SPA (`index.html`) | Salida: HTML5 / CSS3 / JS |
| `GET` | `/api/status` | Verifica el estado operativo de los motores (Scala, Prolog, Python) | Salida: JSON `{scala, prolog, python}` |
| `GET` | `/api/catalogo` | Lista los 20 platillos disponibles con ingredientes, tiempos y dietas | Salida: JSON Lista de platillos |
| `GET` | `/api/usuarios` | Lista los perfiles precargados registrados en `usuarios.json` | Salida: JSON Lista de usuarios |
| `POST` | `/api/recomendar` | Ejecuta el flujo integrado completo (Scala + Prolog + Integrador) | Entrada: JSON `UsuarioPayload` / Salida: JSON Planificación Completa |
| `POST` | `/api/scala` | Ejecuta exclusivamente la evaluación funcional de Scala | Entrada: JSON `UsuarioPayload` / Salida: JSON Salida Funcional |
| `POST` | `/api/prolog` | Ejecuta exclusivamente la inferencia deductiva de Prolog | Entrada: JSON `UsuarioPayload` / Salida: JSON Inferencias Lógicas |
| `GET` | `/api/resultados` | Obtiene el último resultado consolidado en `data/resultados.json` | Salida: JSON Resultado persistido |

Documentación interactiva disponible en `/docs` (Swagger UI) y `/openapi.json`.

---

## 5. Flujo de Integración Multilenguaje Paso a Paso

1. **Frontend Web (`app.js`):** El usuario selecciona su régimen dietario, ajusta el tiempo máximo disponible y configura su despensa mediante chips interactivos, enviando una petición `POST /api/recomendar`.
2. **Python API (`server.py` / `integrador.py`):** FastAPI valida el `UsuarioPayload` mediante Pydantic e invoca a `IntegradorSistema.ejecutar_flujo_integrado(usuario)`.
3. **Módulo Scala (`scala_service.py` / `MenuService`):** Evalúa funcionalmente el catálogo inmutable, filtra los platillos aptos en tiempo y despensa, ordena por tiempo de preparación y genera la rotación cíclica de lunes a domingo.
4. **Módulo Prolog (`prolog_service.py` / `reglas.pl`):** Evalúa las cláusulas de Horn mediante unificación para deducir los platillos recomendables (`recomendar/2`) y los insumos faltantes para platillos compatibles (`falta_ingrediente/3`).
5. **Validación de Coherencia (`integrador.py`):** Python contrasta las salidas de Scala y Prolog emitiendo la bandera `estado_coherencia` (100% de coincidencia) y persiste el resultado consolidado en `data/resultados.json`.
6. **Despliegue en UI (`app.js`):** El cliente actualiza reactivamente las cuatro vistas: Platillos Viables, Menú Semanal, Lista de Compras y Catálogo Gastronómico.

---

## 6. Diagramas Interactivos Complementarios

En la carpeta `.archify/` se incluyen diagramas HTML autónomos que detallan visualmente esta arquitectura:
* Flujo de integración paso a paso: `.archify/workflow-integracion-multilenguaje-20261130-190500/nutriexpert-flujo-integracion.html`
* Red semántica del dominio e inferencia lógica (Gabriel y Pasta a la napolitana): `.archify/architecture-red-semantica-gabriel-20261130-191000/red-semantica-gabriel.html`
* Arquitectura general: `.archify/architecture-nutriexpert-20261129-164000/nutriexpert-architecture.html`
* Secuencia del flujo de recomendación: `.archify/sequence-recommendation-flow-20261129-164000/recommendation-flow-sequence.html`
* Modelo de clases y entidades del dominio: `.archify/class-nutriexpert-models-20261129-164000/nutriexpert-models-class.html`
