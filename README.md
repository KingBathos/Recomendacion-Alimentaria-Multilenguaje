# Sistema Experto de Planificación de Menú Semanal Multilenguaje
**Integración de Paradigmas: Scala (Funcional) + Prolog (Lógico) + Python (Integrador & Web API)**

**Curso:** Lenguajes de Programación  
**Institución:** Universidad Tecnológica del Perú (UTP)  
**Integrantes:**
* Pantoja Benites Fabricio Sebastian
* Vargas Huaman Kevin  
**Docente:** José Espinal Teves  

---

## 1. Descripción del Proyecto

Sistema experto interactivo y adaptativo diseñado para resolver la problemática recurrente de la planificación alimentaria en el hogar. El sistema evalúa de manera simultánea:
1. **Restricciones dietarias del usuario:** Omnívoro, vegetariano, vegano o estricto sin gluten.
2. **Tiempo disponible para cocinar:** Límite máximo en minutos.
3. **Inventario de la despensa:** Ingredientes disponibles en el hogar.

A partir de estas variables, el sistema:
* Recomienda platillos viables de preparación inmediata.
* Estructura un menú semanal balanceado con rotación cíclica de lunes a domingo.
* Genera un reporte de compras con los ingredientes faltantes para platillos compatibles.
* Provee **dos interfaces de usuario funcionales**: una **interfaz gráfica web moderna (Frontend SPA)** y una **consola interactiva por terminal (CLI)**.

---

## 2. Historias de Usuario

A continuación se detallan las Historias de Usuario que guiaron el diseño funcional y arquitectónico del sistema experto, estructuradas bajo el estándar formal ágil con sus respectivos criterios de aceptación y componentes tecnológicos involucrados:

### HU-01: Recomendación adaptativa por régimen dietario y tiempo de preparación
* **Descripción:** Como persona con hábitos o restricciones nutricionales específicas (omnívoro, vegetariano, vegano o celíaco), quiero que el sistema filtre las recetas descartando ingredientes no permitidos y límites de tiempo excedidos, para cocinar únicamente platillos seguros y viables sin cálculo manual.
* **Criterios de Aceptación:**
  1. Si el usuario selecciona dieta *vegetariana*, el sistema debe excluir automáticamente todo platillo que contenga carnes o pescados (ej. lomo saltado, arroz con pollo).
  2. Si el usuario selecciona dieta *vegano*, el sistema debe excluir adicionalmente derivados animales como queso, huevo o leche.
  3. Si el usuario selecciona dieta *sin gluten*, todo platillo con gluten (ej. pastas tradicionales) debe ser descartado, aún si el tiempo y la despensa son suficientes.
  4. Ningún platillo recomendado debe superar el umbral de tiempo configurado por el usuario en minutos.
* **Módulos Involucrados:** Módulo Funcional (Scala: `MenuService.filtrarPorDieta` y `filtrarPorTiempo`), Módulo Lógico (Prolog: `apto_dieta/2` y `cabe_en_tiempo/2`).

### HU-02: Verificación de despensa y disponibilidad de ingredientes
* **Descripción:** Como encargado de la cocina doméstica, quiero que el sistema verifique el inventario de mi despensa frente a los insumos requeridos por cada platillo apto, para preparar comidas inmediatas con los insumos existentes en casa.
* **Criterios de Aceptación:**
  1. Un platillo solo se clasifica como viable para consumo inmediato si el 100% de sus ingredientes requeridos está presente en la lista de la despensa.
  2. La evaluación debe ser insensible a diferencias accidentales de mayúsculas o minúsculas.
  3. Si la despensa no cuenta con todos los insumos de una receta, esta debe ser retirada de la lista de platillos viables.
* **Módulos Involucrados:** Módulo Funcional (Scala: `MenuService.filtrarPorDespensa`), Módulo Lógico (Prolog: `tiene_todo/2` y `falta_ingrediente/3`).

### HU-03: Planificación y rotación automatizada del menú semanal
* **Descripción:** Como usuario que busca optimizar su tiempo semanal, quiero que el sistema distribuya de forma automática y secuencial los platillos aptos de lunes a domingo, para contar con un menú balanceado y evitar la monotonía culinaria.
* **Criterios de Aceptación:**
  1. El menú debe abarcar los 7 días de la semana (Lunes, Martes, Miércoles, Jueves, Viernes, Sábado y Domingo).
  2. Los platillos recomendados deben rotar cíclicamente para maximizar la variedad disponible.
  3. Si solo existe un platillo viable, se asignará a todos los días; si no existe ninguno, el sistema debe alertar al usuario e indicar la necesidad de abastecer la despensa.
* **Módulos Involucrados:** Módulo Funcional (Scala: `MenuService.generarMenuSemanal`), Módulo Integrador (Python: `IntegradorSistema`).

### HU-04: Detección de insumos faltantes y lista de compras inteligente
* **Descripción:** Como comprador del hogar, quiero que el sistema identifique aquellos platillos que cumplen con mi dieta y tiempo pero no con mi despensa, detallando exactamente qué ingredientes me faltan, para optimizar mi presupuesto en el supermercado y reducir el desperdicio.
* **Criterios de Aceptación:**
  1. El sistema debe clasificar como "casi posibles" aquellos platillos que cumplen dieta y tiempo, pero cuyo faltante de insumos es mayor a cero.
  2. Para cada platillo casi posible, se debe especificar una lista exacta de los ingredientes que el usuario debe comprar.
  3. No se deben listar recetas que ya fueron descartadas por incompatibilidad dietaria o por exceder el tiempo de preparación.
* **Módulos Involucrados:** Módulo Lógico (Prolog: regla de deducción `falta_ingrediente/3`), Módulo Funcional (Scala: método `obtenerFaltantes`).

### HU-05: Gestión interactiva y dinámica de la despensa doméstica
* **Descripción:** Como usuario de la interfaz gráfica web, quiero ingresar, editar y retirar ingredientes en tiempo real mediante fichas interactivas (*chips*) y botones rápidos, para actualizar mi inventario doméstico con facilidad.
* **Criterios de Aceptación:**
  1. El usuario puede escribir un ingrediente y agregarlo presionando Enter o el botón de añadir.
  2. Cada ingrediente se representa mediante una ficha (*chip*) con un botón para eliminarlo de inmediato.
  3. El sistema provee botones de sugerencia rápida para insumos comunes (ej. tomate, pasta, arroz, huevo, pollo, papa, lentejas).
  4. Al seleccionar un perfil precargado (Gabriel, María, Carla, Pedro), la despensa debe poblarse automáticamente con los insumos respectivos.
* **Módulos Involucrados:** Capa de Presentación (Frontend: `frontend/app.js` y `frontend/index.html`).

### HU-06: Verificación cruzada y validación de coherencia entre paradigmas
* **Descripción:** Como evaluador o docente del curso, quiero que el sistema compare de manera algorítmica las recomendaciones funcionales de Scala con las inferencias deductivas de Prolog, para certificar la consistencia del sistema experto multilenguaje.
* **Criterios de Aceptación:**
  1. El módulo integrador en Python debe contrastar los conjuntos de platillos inferidos por Prolog y calculados por Scala.
  2. Se debe emitir una bandera booleana `estado_coherencia` que sea verdadera únicamente si la concordancia entre ambos paradigmas es del 100%.
  3. Los resultados deben registrarse y persistir en el archivo estructurado `data/resultados.json`.
* **Módulos Involucrados:** Módulo Integrador (Python: `IntegradorSistema.ejecutar_flujo_integrado`), Módulos Scala y Prolog.

### HU-07: Consulta y filtrado dinámico del catálogo gastronómico
* **Descripción:** Como usuario interesado en explorar nuevas recetas, quiero visualizar el catálogo culinario completo con sus tiempos de cocción, clasificación dietaria e ingredientes, disponiendo de un filtro de búsqueda dinámico.
* **Criterios de Aceptación:**
  1. Debe existir una tabla interactiva con todas las recetas registradas en el sistema.
  2. El buscador debe filtrar en tiempo real por coincidencia en el nombre del platillo, régimen dietario o ingredientes requeridos.
  3. Cada fila debe reflejar claramente el tiempo estimado y si contiene o no gluten.
* **Módulos Involucrados:** Capa de Presentación (Frontend SPA), API REST (`GET /api/catalogo`).

### HU-08: Operación flexible por terminal (CLI) y consumo vía API REST
* **Descripción:** Como desarrollador o usuario técnico, quiero disponer de una consola interactiva por línea de comandos y de endpoints REST documentados en OpenAPI / Swagger, para operar el sistema en entornos sin navegador o integrar servicios externos.
* **Criterios de Aceptación:**
  1. La consola interactiva (`py python/src/main.py`) debe presentar un menú guiado de 7 opciones funcionales.
  2. Debe soportar argumentos de línea de comandos para ejecución directa (ej. `py python/src/main.py Gabriel`, `--catalogo`, `--usuarios`, `--scala`, `--prolog`).
  3. La API REST debe exponer las rutas estándar (`/api/status`, `/api/catalogo`, `/api/usuarios`, `/api/recomendar`, `/api/scala`, `/api/prolog`, `/api/resultados`).
  4. La documentación interactiva Swagger debe estar disponible y operativa en `/docs`.
* **Módulos Involucrados:** Módulo de Servidor y CLI (Python: `python/src/main.py`, `server.py`).

---

## 3. Catálogo Completo de Funcionalidades del Sistema

El sistema implementa un conjunto integral de funcionalidades organizadas por módulos y niveles de abstracción computacional:

### 3.1 Funcionalidades del Módulo de Planificación y Recomendación (Flujo Integrado)
* **Evaluación Multidimensional Simultánea:** Procesa en una sola ejecución el perfil del usuario (dieta), su límite temporal (tiempo de cocción) y el inventario disponible (despensa).
* **Validación Cruzada de Coherencia:** Algoritmo en Python que compara las salidas de Scala y Prolog, certificando una concordancia del 100% entre la deducción lógica y el cálculo funcional.
* **Rotación y Armado del Menú Semanal:** Asignación secuencial balanceada de platillos para los 7 días de la semana (Lunes a Domingo) sin efectos secundarios.
* **Generación de Lista de Compras Inteligente:** Identificación de recetas compatibles no preparables y deducción precisa de los insumos faltantes para su abastecimiento.
* **Persistencia Automatizada de Resultados:** Exportación estructurada del resultado de la planificación en `data/resultados.json` para trazabilidad y auditoría.

### 3.2 Funcionalidades del Módulo Funcional y Orientado a Objetos (Scala 2.13)
* **Modelado Inmutable mediante Case Classes:** Definición de estructuras de datos inmutables (`Usuario`, `Ingredientes`, `Platillo`) que garantizan ausencia de mutación accidental de estado.
* **Filtrado por Régimen Dietario:** Método `MenuService.filtrarPorDieta` basado en *pattern matching* y funciones puras para clasificar la idoneidad nutricional.
* **Filtrado por Umbral Temporal:** Método `MenuService.filtrarPorTiempo` que descarta recetas cuyo tiempo de preparación supere el límite disponible.
* **Verificación de Despensa por Orden Superior:** Método `MenuService.filtrarPorDespensa` que aplica las funciones de orden superior `forall` y `contains` sobre colecciones inmutables (`List`).
* **Algoritmo de Rotación Semanal Funcional:** Método `MenuService.generarMenuSemanal` que distribuye cíclicamente las recetas mediante transformaciones de colecciones sin efectos colaterales.
* **Cálculo de Insumos Faltantes:** Método `MenuService.obtenerFaltantes` que aplica diferencias de conjuntos (`diff`) para aislar los ingredientes a comprar.
* **Programa Principal Autónomo:** Clase ejecutable `Main.scala` para pruebas unitarias directas bajo el entorno SBT (`sbt run`).

### 3.3 Funcionalidades del Módulo Lógico Declarativo (SWI-Prolog)
* **Base de Hechos Culinarios:** Representación formal en `hechos.pl` de platillos, clasificación dietaria (`tipo/2`), tiempos de cocción (`tiempo/2`), presencia de gluten (`sin_gluten/1`), e inventarios de usuario (`tiene/2`).
* **Regla de Compatibilidad Dietaria (`apto_dieta/2`):** Cláusula deductiva que unifica las restricciones alimentarias del usuario con la tipología del platillo y verifica la exclusión de gluten.
* **Regla de Compatibilidad Temporal (`cabe_en_tiempo/2`):** Cláusula deductiva que evalúa la relación matemática de menor o igual entre el tiempo del platillo y el límite del usuario.
* **Regla de Deducción de Faltantes (`falta_ingrediente/3`):** Cláusula que utiliza la negación por falla (`\+ tiene(U, I)`) para inferir qué ingredientes requeridos no están en la despensa.
* **Regla de Suficiencia de Insumos (`tiene_todo/2`):** Cláusula deductiva que valida que no exista ningún ingrediente faltante para una receta dada.
* **Regla de Recomendación Principal (`recomendar/2`):** Meta lógica superior que unifica la conjunción de hechos válidos ante las restricciones de dieta, tiempo y despensa.
* **Consultas por Consola Lógica:** Soporte de ejecución interactiva mediante el intérprete SWI-Prolog (`swipl prolog/reglas.pl`).

### 3.4 Funcionalidades del Módulo Integrador y Servidor Web (Python / FastAPI)
* **Coordinación Central de Servicios:** Clase `IntegradorSistema` que coordina e integra la invocación de Scala y Prolog, gestiona la carga de datos y unifica los resultados.
* **Servicio de Comunicación con Scala (`scala_service.py`):** Ejecuta subprocesos SBT y cuenta con un motor funcional integrado de respaldo que asegura la operatividad en cualquier máquina.
* **Servicio de Comunicación con Prolog (`prolog_service.py`):** Ejecuta consultas SWI-Prolog y dispone de un motor de inferencia deductiva integrado de respaldo para garantizar portabilidad absoluta.
* **Servidor HTTP REST Asíncrono:** Servidor web de alto rendimiento basado en FastAPI y Uvicorn que sirve tanto la interfaz SPA como las rutas de la API REST.
* **Validación de Datos con Pydantic:** Esquemas tipados (`UsuarioPayload`) que verifican la integridad estructural de las peticiones entrantes.
* **Documentación Interactiva Automática:** Generación nativa de la interfaz OpenAPI (Swagger UI) en `/docs` y del esquema JSON en `/openapi.json`.
* **Gestión de Persistencia en JSON:** Módulo `utils/archivos.py` para la serialización y lectura segura de archivos JSON (`usuarios.json`, `platillos.json`, `resultados.json`).

### 3.5 Funcionalidades de la Interfaz Gráfica Web (Frontend SPA)
* **Configuración Directa de Preferencias:** Selección inmediata del régimen dietario (Omnívoro, Vegetariano, Vegano, Sin Gluten o Bajo en Glucosa) sin fricción de gestión de perfiles o nombres personales.
* **Gestor Visual de Despensa por Chips:** Inserción interactiva de ingredientes con Enter o botón, eliminación individualizada y botones de adición rápida para insumos comunes.
* **Control Deslizante de Tiempo Reactivo:** *Slider* interactivo calibrado de 15 a 60 minutos con actualización instantánea de la interfaz.
* **Visualización de Platillos Recomendados:** Tarjetas gastronómicas con insignias de tipo de dieta, indicadores de tiempo en minutos y lista de ingredientes comprobados.
* **Tira Visual del Calendario Semanal:** Presentación secuencial de lunes a domingo con tarjetas destacadas para cada día.
* **Reporte de Compras Inteligente:** Tarjetas para platillos casi viables con etiquetas en color semántico de alerta indicando los insumos faltantes.
* **Persistencia Estructurada y Auditoría:** Almacenamiento estructurado en `data/resultados.json` y verificación de respuestas mediante los endpoints REST del servidor.
* **Catálogo Gastronómico Interactivo:** Tabla completa de recetas culinarias con buscador en tiempo real por texto, tipo o ingredientes.
* **Diseño 100% Responsivo:** Maquetación con CSS Grid y Flexbox adaptable a pantallas ultra-anchas, escritorios, laptops, tablets y móviles (`1100px`, `860px`, `500px`).
* **Iconografía Vectorial SVG Nativa:** Catálogo propio de símbolos vectoriales SVG integrados, eliminando por completo el uso de caracteres emojis.

### 3.6 Funcionalidades de la Consola Interactiva por Terminal (CLI en main.py)
* **Menú Guiado de 7 Opciones:** Interfaz por consola estructurada para pruebas completas, consultas de catálogo, listado de usuarios y ejecuciones aisladas.
* **Modo Interactivo de Creación de Perfil:** Permite ingresar un usuario temporal (nombre, dieta, tiempo y despensa) directamente desde la terminal.
* **Soporte de Argumentos de Línea de Comandos (`sys.argv`):** Atajos directos para automatización (`py python/src/main.py Gabriel`, `--catalogo`, `--usuarios`, `--scala`, `--prolog`).
* **Tablas de Formato ASCII:** Presentación limpia y tabular de platillos e ingredientes en consola.

### 3.7 Funcionalidades de Portabilidad y Despliegue Rápido
* **Scripts de 1 Clic para Windows:** Archivos por lotes listos para ejecutar:
  - `iniciar_interfaz_web.bat`: Levanta el servidor y abre el navegador de forma automática.
  - `iniciar_consola_cli.bat`: Inicia la consola interactiva por terminal.
  - `instalar_dependencias.bat`: Instala las dependencias requeridas (`fastapi`, `uvicorn`).
* **Guías Rápidas de Ejecución:** Archivos `INSTRUCCIONES.txt` (texto plano) e `INSTRUCCIONES.md` (Markdown).
* **Paquete Comprimido Autónomo:** Archivo `.zip` con todos los recursos, datos y código fuente, listo para ser descomprimido y evaluado.

---

## 4. Interfaz Gráfica Web (Frontend Funcional y Responsivo)

El proyecto incluye un **Frontend Web moderno, reactivo y 100% responsivo** desarrollado en HTML5, CSS3 y JavaScript vanilla, servido mediante una API REST de alto rendimiento en **FastAPI**:

```
+--------------------------------------------------------------------------+
|  NUTRIEXPERT                                                             |
+--------------------------------------------------------------------------+
|  PANEL DE PREFERENCIAS (Izquierda) |  DASHBOARD DE RESULTADOS (Derecha)  |
|  1. Régimen Dietario:              |  [Pestañas de Navegación]:          |
|     (Vegano, Vegetariano,          |  * Platillos Viables (Tarjetas)     |
|      Sin Gluten, Omnívoro,         |  * Menú Semanal (Lunes a Domingo)   |
|      Bajo en Glucosa)              |  * Lista de Compras (Faltantes)     |
|  2. Despensa e Insumos (30):       |  * Catálogo Gastronómico (20)       |
|     - Desplegable categorizado     |                                     |
|     - Chips activos con conteo     |  [Grid de Contenido Seleccionado]   |
|     - Autocompletado predictivo    |  - Insignias de dieta y tiempo      |
|  3. Tiempo Disponible (Slider)     |  - Etiquetas estilizadas de gluten  |
|                                    |    (LIBRE DE GLUTEN / CONTIENE)     |
|  [ Generar Menú Semanal ]          |                                     |
+--------------------------------------------------------------------------+
```

### Principios de Diseño Visual Aplicados:
* **Jerarquía Visual y Escala:** Ordenamiento por importancia visual; cabecera minimalista (`NutriExpert`), botones de acción primaria con mayor peso tipográfico y elevación, mientras que los metadatos secundarios usan tonos neutros y tipografía compacta.
* **Composición Ergonómica de 2 Columnas:** Maquetación con CSS Grid y Flexbox estructurada en panel lateral izquierdo compacto para preferencias y área principal derecha para resultados, adaptable a pantallas ultra-anchas, escritorios, laptops, tablets y dispositivos móviles (`1100px`, `860px` y `500px`).
* **Iconografía Vectorial Propia (Sin Emojis):** Implementación de un catálogo de símbolos vectoriales SVG nativos (`<symbol>` y `<use>`) diseñados para el dominio del sistema (tiempo, dietas, insumos, checks de validación, calendario y código).
* **Contraste y Paleta Cromática Refinada:** Paleta basada en Azul Zafiro / Cobalto Real (`#1e3a8a`, `#2563eb`) y Slate Navy (`#0f172a`), evitando el exceso de blanco puro mediante fondos pizarra suaves y acentos semánticos multicromáticos para dietas y distintivos de gluten (`LIBRE DE GLUTEN` y `CONTIENE GLUTEN`).
* **Catálogo Gastronómico Ampliado:** Base de recetas expandida a **20 platillos** y **30 ingredientes únicos** categorizados para mayor variedad en las recomendaciones y menús semanales.
* **Gestor Visual de Despensa:** Sistema interactivo de *chips* para añadir y remover ingredientes en tiempo real, complementado con sugerencias rápidas.
* **Control Deslizante de Tiempo:** *Slider* calibrado de 15 a 60 minutos con actualización instantánea.
* **Validación de Coherencia Cruzada:** Verificación algorítmica de la concordancia de resultados entre la lógica funcional de Scala y la deductiva de Prolog.
* **Calendario de Menú Semanal:** Estructuración visual de lunes a domingo mediante tarjetas de rotación.
* **Lista de Compras Inteligente:** Identificación de recetas compatibles que requieren ingredientes faltantes.
* **Persistencia y Auditoría de Resultados:** Almacenamiento estructurado en `data/resultados.json` accesible para validación y auditoría de paradigmas.

---

## 5. Arquitectura del Sistema

El sistema implementa una arquitectura multilenguaje que distribuye responsabilidades según las fortalezas de cada paradigma de programación:

```
                            USUARIO
                               |
                +--------------+--------------+
                |                             |
                v                             v
       [ Interfaz Web ]             [ Terminal CLI ]
       (HTML5 / CSS / JS)            (python main.py)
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

| Tecnología | Paradigma | Responsabilidad |
| :--- | :--- | :--- |
| **Frontend Web** | Web / SPA | Interfaz gráfica interactiva, gestión de despensa por chips, visualización de menús y compras. |
| **Scala** | Funcional y Orientado a Objetos | Modelado de datos inmutables (*case classes*), filtrado por orden superior y rotación del menú semanal. |
| **Prolog** | Lógico Declarativo | Base de conocimientos declarativa, unificación de términos, resolución de cláusulas y deducción de faltantes. |
| **Python** | Imperativo / Scripting | Integrador central, servidor HTTP REST (FastAPI), gestión de subprocesos y persistencia en JSON. |

### Diagramas Interactivos de Arquitectura y Diseño (Archify)
El repositorio incluye diagramas autónomos en formato HTML interactivo (tema claro/oscuro, animación de flujo y exportación SVG/PNG):
* **Flujo de Integración Multilenguaje:** `.archify/workflow-integracion-multilenguaje-20261130-190500/nutriexpert-flujo-integracion.html`
* **Red Semántica del Dominio Culinario (Gabriel e Inferencia de Pasta a la napolitana):** `.archify/architecture-red-semantica-gabriel-20261130-191000/red-semantica-gabriel.html`
* **Arquitectura Multilenguaje:** `.archify/architecture-nutriexpert-20261129-164000/nutriexpert-architecture.html`
* **Secuencia de Recomendación (`POST /api/recomendar`):** `.archify/sequence-recommendation-flow-20261129-164000/recommendation-flow-sequence.html`
* **Modelo de Clases y Entidades del Dominio:** `.archify/class-nutriexpert-models-20261129-164000/nutriexpert-models-class.html`

---

## 6. Estructura del Repositorio

```
Lenguajde de Programacion/
│
├── .gitignore                                         <- Exclusiones de Git (cachés, targets, venv)
├── README.md                                          <- Este documento
├── INSTRUCCIONES.txt                                  <- Guía rápida de instalación y ejecución sin formato
├── INSTRUCCIONES.md                                   <- Guía rápida de instalación y ejecución en Markdown
├── Lenguajde de Porgramación Avance de Proyecto.docx.md <- Informe Técnico Final (18 secciones)
│
├── .archify/                                          <- Diagramas interactivos HTML (Arquitectura, Secuencia, Clases)
│
├── iniciar_interfaz_web.bat                           <- Script de 1 clic para iniciar la interfaz web
├── iniciar_consola_cli.bat                            <- Script de 1 clic para iniciar la consola interactiva
├── instalar_dependencias.bat                          <- Script de 1 clic para instalar paquetes requeridos
├── server.py                                          <- Servidor Web FastAPI (Inicia el Frontend)
│
├── frontend/                                          <- Interfaz Gráfica Web
│   ├── index.html                                     <- Estructura y vistas del frontend
│   ├── style.css                                      <- Estilos visuales modernos y responsivos
│   └── app.js                                         <- Cliente SPA y llamadas a la API REST
│
├── data/
│   ├── usuarios.json                                  <- Perfiles de prueba registrados
│   ├── platillos.json                                 <- Catálogo ampliado (20 platillos y 30 ingredientes)
│   └── resultados.json                                <- Salida persistida del flujo integrado
│
├── scala/
│   ├── build.sbt                                      <- Configuración de compilación SBT
│   └── src/main/scala/app/
│       ├── Main.scala                                 <- Programa de prueba independiente en Scala
│       ├── datos/Catalogo.scala                       <- Catálogo inmutable de platillos
│       ├── modelos/Modelos.scala                      <- Case classes (Usuario, Ingredientes, Platillo)
│       └── servicios/MenuService.scala                <- Lógica funcional de filtrado y menú
│
├── prolog/
│   ├── hechos.pl                                      <- Base de hechos declarativos
│   └── reglas.pl                                      <- Cláusulas deductivas (recomendar/2, faltantes)
│
├── python/
│   ├── requirements.txt                               <- Dependencias (FastAPI, Uvicorn)
│   └── src/
│       ├── main.py                                    <- Programa CLI interactivo por terminal
│       ├── server.py                                  <- Acceso modular al servidor web
│       ├── integracion/
│       │   ├── scala_service.py                       <- Comunicación y procesamiento funcional
│       │   ├── prolog_service.py                      <- Comunicación e inferencia declarativa
│       │   └── integrador.py                          <- Coordinador de servicios y validación
│       ├── modelos/
│       │   ├── usuario.py                             <- Clases Usuario e Ingredientes
│       │   └── platillo.py                            <- Clase Platillo
│       └── utils/
│           └── archivos.py                            <- Lectura y escritura de archivos JSON
│
└── pruebas/
    ├── prueba_scala.md                                <- Evidencia de pruebas del módulo Scala
    ├── prueba_prolog.md                               <- Evidencia de consultas en Prolog
    └── prueba_integracion.md                          <- Evidencia del flujo integrado en Python
```

---

## 7. Instrucciones de Ejecución

### 0. Ejecución Rápida con 1 Clic (Windows)
* **Interfaz Web:** Doble clic sobre `iniciar_interfaz_web.bat` (abre automáticamente el navegador).
* **Consola Interactiva:** Doble clic sobre `iniciar_consola_cli.bat`.
* **Instalación de Dependencias:** Doble clic sobre `instalar_dependencias.bat`.

---

### 1. Iniciar la Interfaz Web (Frontend por Terminal)

Para iniciar la aplicación web completa con su API REST:

```powershell
py server.py
```

Abre tu navegador en:
**`http://127.0.0.1:8000`**

Para explorar la documentación interactiva OpenAPI / Swagger:
**`http://127.0.0.1:8000/docs`**

---

### 2. Ejecutar por Terminal (CLI Interactivo)

Si prefieres interactuar mediante la consola de comandos:

```powershell
py python/src/main.py
```

Desplegará un menú interactivo con 7 opciones para ejecutar flujos completos, pruebas aisladas o registrar nuevos usuarios.

**Atajos directos por línea de comandos:**
```powershell
py python/src/main.py Gabriel       # Ejecuta el flujo integrado para Gabriel
py python/src/main.py Maria         # Ejecuta el flujo integrado para María
py python/src/main.py --catalogo    # Muestra el catálogo completo
py python/src/main.py --usuarios    # Muestra los usuarios y sus despensas
py python/src/main.py --scala       # Prueba únicamente la lógica de Scala
py python/src/main.py --prolog      # Prueba únicamente las reglas de Prolog
```

---

### 3. Ejecución Independiente de Módulos (Opcional)

* **Scala:**
  ```powershell
  cd scala
  sbt run
  ```

* **Prolog:**
  ```prolog
  swipl prolog/reglas.pl
  ?- recomendar(gabriel, Platillo).
  ?- falta_ingrediente(gabriel, ensalada_quinua, Insumo).
  ```

---

## 8. Endpoints de la API REST

| Método | Endpoint | Descripción |
| :--- | :--- | :--- |
| `GET` | `/` | Sirve la interfaz gráfica del Frontend Web |
| `GET` | `/api/status` | Retorna el estado operativo de los 3 módulos tecnológicos |
| `GET` | `/api/catalogo` | Lista los platillos del catálogo con tiempos e ingredientes |
| `GET` | `/api/usuarios` | Lista los perfiles de usuario precargados |
| `POST` | `/api/recomendar` | Ejecuta el flujo integrado completo (Scala + Prolog + Python) |
| `POST` | `/api/scala` | Ejecuta exclusivamente la evaluación funcional en Scala |
| `POST` | `/api/prolog` | Ejecuta exclusivamente la inferencia declarativa en Prolog |
| `GET` | `/api/resultados` | Obtiene el último resultado generado en `data/resultados.json` |

---

## 9. Licencia y Créditos
Proyecto desarrollado para el curso **Lenguajes de Programación** (Ciclo 6) en la **Universidad Tecnológica del Perú (UTP)**.  
* Integrantes: Fabricio Sebastian Pantoja Benites, Kevin Vargas Huaman  
* Docente: José Espinal Teves  
* Repositorio Oficial: https://github.com/KingBathos/Recomendacion-Alimentaria-Multilenguaje
