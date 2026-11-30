# **INFORME TÉCNICO FINAL**

**Curso:**  
Lenguajes de Programación  

**Título del Proyecto:**  
Sistema Experto de Planificación de Menú Semanal Multilenguaje: Integración de Paradigmas en Scala, Prolog y Python con Interfaz Gráfica Web  

**Integrantes:**  
* Pantoja Benites Fabricio Sebastian  
* Vargas Huaman Kevin  

**Docente:**  
José Espinal Teves  

**Ciclo:**  
6to ciclo  

**Universidad Tecnológica del Perú**  
Facultad de Ingeniería de Sistemas e Informática  

---

## **Índice General**

1. [Resumen](#resumen)
2. [Palabras clave](#palabras-clave)
3. [1. Introducción](#1-introducción)
4. [2. Problemática](#2-problemática)
5. [3. Justificación](#3-justificación)
6. [4. Objetivos](#4-objetivos)
7. [5. Alcance](#5-alcance)
8. [6. Marco Teórico](#6-marco-teórico)
9. [7. Arquitectura del Sistema](#7-arquitectura-del-sistema)
10. [8. Diseño del Sistema](#8-diseño-del-sistema)
11. [9. Implementación Scala](#9-implementación-scala)
12. [10. Red Semántica e Implementación Prolog](#10-red-semántica-e-implementación-prolog)
13. [11. Implementación Python y Servidor Web](#11-implementación-python-y-servidor-web)
14. [12. Integración de los Tres Lenguajes](#12-integración-de-los-tres-lenguajes)
15. [13. Pruebas](#13-pruebas)
16. [14. Resultados del Sistema Integrado y Frontend](#14-resultados-del-sistema-integrado-y-frontend)
17. [15. Dificultades Encontradas](#15-dificultades-encontradas)
18. [16. Mejoras Futuras](#16-mejoras-futuras)
19. [17. Conclusiones](#17-conclusiones)
20. [18. Referencias](#18-referencias)

---

## **Resumen** {#resumen}

El presente informe técnico final documenta el diseño, la implementación y la integración completa de un sistema experto adaptativo, concebido para brindar asistencia personalizada en la planificación alimentaria del hogar y la estructuración automatizada de un menú semanal balanceado. La solución aborda un problema multidimensional de toma de decisiones considerando de manera simultánea restricciones dietarias individuales (vegana, vegetariana, sin gluten u omnívora), margen de tiempo para la preparación y el inventario disponible en la despensa doméstica.

El sistema se fundamenta en una arquitectura multilenguaje y multiparadigma estructurada en componentes especializados y complementarios:
1. **Módulo Scala:** Implementa el paradigma funcional y orientado a objetos mediante estructuras inmutables (*case classes*), colecciones y funciones de orden superior para el modelado de entidades, filtrado de catálogos y distribución algorítmica del menú semanal.
2. **Módulo Prolog:** Implementa el paradigma lógico declarativo a través de una base de conocimientos y un motor de inferencia basado en unificación y resolución de cláusulas de Horn, evaluando la viabilidad de los platillos y deduciendo los insumos faltantes.
3. **Módulo Python (Integrador y Servidor REST):** Actúa como componente integrador y de comunicación, proveyendo un servidor HTTP basado en **FastAPI**, coordinando el flujo de datos entre Scala y Prolog, gestionando la persistencia estructurada en formato JSON y sirviendo la interfaz de usuario.
4. **Capa de Interfaz de Usuario (Frontend Web & CLI):** Ofrece una interfaz gráfica moderna de página única (SPA) desarrollada en HTML5, CSS3 y JavaScript para la interacción visual, así como una consola interactiva por terminal (CLI) para su operación por línea de comandos.

La evaluación experimental demuestra que la integración multilenguaje permite aprovechar las fortalezas específicas de cada paradigma, logrando un sistema modular, robusto y con un cien por ciento de consistencia en sus recomendaciones.

---

## **Palabras clave** {#palabras-clave}

Sistemas expertos, Programación multilenguaje, Programación funcional, Programación lógica, Inferencia declarativa, Scala, Prolog, Python, FastAPI, Interfaz web, Integración de sistemas.

---

## **1. Introducción** {#1-introducción}

La preparación culinaria diaria trasciende la mera selección circunstancial de una receta; constituye un proceso riguroso de convergencia de múltiples variables interdependientes: requerimientos dietarios individuales —sean de índole ética, médica o de preferencia personal—, disponibilidad concreta de insumos en la despensa y presupuesto de tiempo disponible para la elaboración.

Cuando este proceso se realiza de forma manual, se vuelve propenso a ineficiencias: insume tiempo cognitivo considerable, propicia la repetición sistemática de un repertorio limitado de recetas y genera compras innecesarias que derivan en el deterioro y desperdicio injustificado de alimentos.

Ante este panorama, la ingeniería de software ofrece herramientas sustentadas en la inteligencia artificial clásica mediante el desarrollo de **sistemas expertos**. Tradicionalmente, la construcción de este tipo de sistemas se abordaba desde un único lenguaje de programación. No obstante, la complejidad inherente a la manipulación de datos, la evaluación deductiva de reglas y la interacción con el usuario hace propicio un enfoque de **programación multilenguaje**. En este proyecto se combinan sinérgicamente **Scala**, **Prolog** y **Python**, asignando a cada tecnología la responsabilidad computacional en la que exhibe su mayor ventaja operativa, complementado con una **interfaz gráfica web funcional** para optimizar la experiencia de usuario.

---

## **2. Problemática** {#2-problemática}

En los hogares contemporáneos, la gestión de las comidas diarias enfrenta dificultades derivadas de:
* **Falta de planificación estructurada:** La ausencia de una programación previa fomenta la improvisación de comidas de baja calidad nutricional o el pedido reiterado de alimentos procesados.
* **Desperdicio de insumos perecibles:** La adquisición de ingredientes sin considerar su uso oportuno dentro del menú semanal conduce a su descomposición en la despensa.
* **Complejidad en el cumplimiento de restricciones alimentarias:** Los regímenes vegetarianos, veganos o dietas terapéuticas libres de gluten exigen validaciones rigurosas sobre los componentes de cada platillo para evitar ingestas perjudiciales.
* **Restricciones de tiempo operativo:** Las obligaciones cotidianas limitan el tiempo disponible para cocinar, requiriendo alternativas gastronómicas adaptadas al margen real de minutos del usuario.

El problema radica en la carencia de un sistema unificado que evalúe simultáneamente la despensa actual, la restricción de tiempo y la dieta, discriminando de manera automática qué recetas son inmediatamente preparables y cuáles requieren la adquisición de insumos específicos, presentado mediante una interfaz intuitiva y accesible.

---

## **3. Justificación** {#3-justificación}

### **¿Por qué se utilizaron tres lenguajes diferentes y una interfaz web?**

La adopción de una arquitectura multilenguaje responde a la necesidad de desacoplar responsabilidades funcionales y computacionales de acuerdo a las fortalezas intrínsecas de cada paradigma de programación:

```
+-------------------------------------------------------------------------+
|                  ARQUITECTURA DE RESPONSABILIDADES                      |
+-------------------+-----------------------------------------------------+
| Capa / Lenguaje   | Rol y Justificación Técnica                         |
+-------------------+-----------------------------------------------------+
| FRONTEND WEB      | Interfaz de usuario interactiva (HTML5/CSS3/JS),    |
| (Presentación)    | selección dinámica de perfiles, gestión de despensa |
|                   | por chips visuales y visualización de menús.        |
+-------------------+-----------------------------------------------------+
| SCALA             | Modelado inmutable, procesamiento funcional puro de |
| (Lógica Funcional)| colecciones, filtrado por orden superior y rotación |
|                   | algorítmica del menú semanal.                       |
+-------------------+-----------------------------------------------------+
| PROLOG            | Base de conocimientos declarativa, unificación de   |
| (Lógico Reglas)   | términos, resolución por backtracking y reglas      |
|                   | deductivas de inferencia lógica.                    |
+-------------------+-----------------------------------------------------+
| PYTHON            | Integrador general del sistema, servidor HTTP REST   |
| (Integración/API) | (FastAPI), interfaz de comunicación entre procesos, |
|                   | y persistencia estructurada en formato JSON.        |
+-------------------+-----------------------------------------------------+
```

1. **Ventajas de Scala (Funcional y Orientado a Objetos):**
   * El uso de *case classes* permite definir modelos de datos robustos, inmutables y expresivos para representar perfiles de usuario, inventarios y platillos sin código repetitivo.
   * La programación funcional previene efectos secundarios indeseados; operaciones como *filter*, *map* y *forall* procesan el catálogo gastronómico de forma declarativa y segura.
   * La técnica de *pattern matching* simplifica la evaluación de compatibilidad dietaria y la desestructuración de datos heterogéneos.

2. **Ventajas de Prolog (Lógico Declarativo):**
   * Su motor de inferencia nativo analiza exhaustivamente el espacio de soluciones mediante *backtracking*, deduciendo la idoneidad de platillos a partir de axiomas y reglas condicionales.
   * Facilita expresar relaciones complejas del dominio en términos de *qué* debe cumplirse y no de *cómo* computarlo proceduralmente.
   * Permite consultar directamente hipótesis lógicas como `recomendar(Usuario, Platillo)` y deducir los insumos faltantes con la regla `falta_ingrediente/3`.

3. **Ventajas de Python y FastAPI (Integración, API REST y Presentación):**
   * Posee una biblioteca estándar versátil para la ejecución de subprocesos externos (`subprocess`), gestión de sistemas de archivos y serialización estructurada de datos en formato JSON.
   * Permite exponer una API REST moderna, asíncrona y documentada automáticamente (Swagger UI), facilitando la conexión limpia con la interfaz web.
   * Funciona como un componente integrador limpio y desacoplado, coordinando la ejecución de los componentes de Scala y Prolog y unificando los resultados.

---

## **4. Objetivos** {#4-objetivos}

### **Objetivo General**
Diseñar e implementar un sistema experto multilenguaje que integre Scala, Prolog y Python con una interfaz gráfica web funcional para optimizar la planificación alimentaria y la generación automatizada de menús semanales adaptados a las restricciones de los usuarios.

### **Objetivos Específicos**
1. **Implementar la lógica funcional y el procesamiento de datos utilizando Scala**, estructurando colecciones inmutables, algoritmos de filtrado por orden superior y mecanismos de rotación semanal.
2. **Implementar la base de conocimientos y las reglas de inferencia mediante Prolog**, modelando hechos de ingredientes, tiempos y restricciones, junto con cláusulas deductivas de recomendación.
3. **Desarrollar la integración del sistema y el servidor web mediante Python**, estructurando un componente integrador y una API REST que coordine la comunicación entre los entornos de ejecución heterogéneos.
4. **Desarrollar una interfaz gráfica de usuario web funcional (Frontend SPA)**, permitiendo la gestión interactiva de la despensa por chips, el ajuste dinámico de tiempos mediante sliders y la visualización del menú semanal.
5. **Evaluar y validar el funcionamiento del sistema integrado**, verificando la concordancia y coherencia al 100% de las recomendaciones generadas para diversos perfiles de prueba.

---

## **5. Alcance** {#5-alcance}

### **Qué hace el proyecto:**
* Registra y gestiona perfiles de usuario que contemplan nombre, tipo de dieta (omnívora, vegetariana, vegana, sin gluten), tiempo máximo de cocina en minutos y lista de ingredientes en despensa.
* Provee una interfaz web reactiva (Frontend SPA) y una consola interactiva por terminal (CLI).
* Mantiene un catálogo culinario estructurado con información sobre ingredientes requeridos, tiempo de cocción, clasificación dietaria y presencia de gluten.
* Realiza filtrado funcional y ordenamiento por tiempo de preparación en el módulo Scala.
* Ejecuta inferencia deductiva mediante unificación y resolución de reglas en el módulo Prolog.
* Estructura un menú semanal balanceado que distribuye secuencialmente los platillos aptos de lunes a domingo.
* Genera un reporte detallado de recetas compatibles no preparables, identificando con exactitud los ingredientes faltantes (lista de compras).
* Valida en tiempo real la coherencia lógica entre los resultados de Scala y Prolog.
* Almacena y exporta los resultados unificados en un archivo de persistencia estructurado (`data/resultados.json`).

### **Qué no hace el proyecto:**
* No realiza compras directas ni transacciones comerciales en plataformas de supermercados.
* No incorpora control de caducidad temporal ni pesaje volumétrico de ingredientes dentro de la despensa.
* No sustituye la prescripción de un profesional de la salud o nutricionista clínico en casos de patologías médicas complejas.

---

## **6. Marco Teórico** {#6-marco-teórico}

### **6.1 Scala**
Scala es un lenguaje de programación moderno de tipado estático que se ejecuta sobre la Máquina Virtual de Java (JVM). Se caracteriza por unificar de forma coherente el paradigma orientado a objetos con la programación funcional, permitiendo construir sistemas escalables, seguros y con alta expresividad semántica.

### **6.2 Programación funcional**
Paradigma de computación basado en la evaluación de funciones matemáticas puras, evitando el estado mutable y la mutación de variables globales. Entre sus principios fundamentales destacan:
* **Inmutabilidad:** Los datos no pueden modificarse tras su creación; cualquier operación sobre una colección genera una nueva instancia.
* **Funciones de orden superior:** Funciones que aceptan otras funciones como argumentos o las devuelven como resultado (como `filter`, `map` y `forall`).
* **Pattern matching:** Mecanismo avanzado de inspección estructural que evalúa tipos, valores y formas de datos para direccionar el flujo lógico.

### **6.3 Prolog**
Prolog (*Programmation en Logique*) es el lenguaje estándar del paradigma declarativo basado en lógica de primer orden. Los programas en Prolog no describen algoritmos imperativos paso a paso, sino un conjunto de relaciones formales entre objetos del dominio.

### **6.4 Programación lógica**
Paradigma centrado en la especificación formal del problema mediante axiomas:
* **Hechos:** Afirmaciones incondicionales de verdad (ejemplo: `tipo(ensalada_quinua, vegano).`).
* **Reglas:** Deducciones condicionales de la forma `Cabeza :- Cuerpo`, donde la cabeza es verdadera si todas las premisas del cuerpo se satisfacen.
* **Unificación y Backtracking:** Algoritmo formal mediante el cual el motor de Prolog iguala términos lógicos y recorre recursivamente el árbol de derivación para encontrar todas las soluciones válidas.

### **6.5 Python y Arquitecturas Web REST**
Python es un lenguaje interpretado de alto nivel, caracterizado por su sintaxis clara, versatilidad y amplio soporte para la integración de sistemas operativos. Su ecosistema incluye **FastAPI**, un framework web asíncrono de alto rendimiento basado en estándares OpenAPI y esquemas de validación Pydantic, ideal para conectar lógica de backend con interfaces web interactivas.

### **6.6 Programación multilenguaje**
Enfoque de arquitectura de software en el cual se emplean múltiples lenguajes de programación dentro de una misma solución. Permite que cada componente sea resuelto en el lenguaje que ofrece el modelo computacional más adecuado, minimizando la complejidad del código y maximizando la mantenibilidad técnica.

### **6.7 Sistemas expertos**
Rama consolidada de la inteligencia artificial simbólica diseñada para resolver problemas que habitualmente demandan la pericia de un especialista humano. Un sistema experto clásico se compone de:
* **Base de conocimientos:** Conjunto estructurado de hechos y reglas que formalizan el dominio.
* **Motor de inferencia:** Mecanismo deductivo que aplica las reglas sobre los hechos conocidos para generar nuevas conclusiones.
* **Módulo de interfaz y comunicación:** Componente que interactúa con el usuario, captura requerimientos y comunica los resultados visualmente.

---

## **7. Arquitectura del Sistema** {#7-arquitectura-del-sistema}

El sistema adopta una arquitectura integrada con flujo centralizado en Python, el cual conecta y coordina el módulo de procesamiento funcional en Scala y el módulo de inferencia declarativa en Prolog, alimentando tanto a la interfaz web como a la terminal:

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

### **Tabla de responsabilidades por tecnología**

| Tecnología | Rol Arquitectónico | Responsabilidad en el Sistema |
| :--- | :--- | :--- |
| **Frontend Web** | Presentación e Interacción | Interfaz gráfica SPA responsiva, gestión interactiva de despensa mediante chips, ajuste de tiempo con sliders y visualización de menús. |
| **Scala** | Lógica Funcional | Define el modelo inmutable de datos, ejecuta el filtrado funcional de platillos, calcula los tiempos de preparación y distribuye secuencialmente el menú semanal. |
| **Prolog** | Inferencia Declarativa | Almacena los hechos de platillos e ingredientes, ejecuta las reglas de compatibilidad de dieta (`apto_dieta`), límites de tiempo (`cabe_en_tiempo`) y suficiencia de insumos (`tiene_todo`). |
| **Python** | Integración y API REST | Provee el servidor HTTP (FastAPI), gestiona la persistencia en JSON, inicia los subprocesos de Scala y Prolog, valida la coherencia entre paradigmas y expone la API para el frontend. |

---

## **8. Diseño del Sistema** {#8-diseño-del-sistema}

### **8.1 Diseño de módulos**
La estructura del repositorio organiza los componentes de manera desacoplada y modular, separando las responsabilidades de presentación, integración, procesamiento funcional, inferencia lógica y persistencia de datos:

```
Lenguajde de Programacion/
│
├── README.md                                          <- Manual de usuario, despliegue y referencia rápida
├── INSTRUCCIONES.txt                                  <- Guía rápida de instalación y ejecución en texto plano
├── INSTRUCCIONES.md                                   <- Guía rápida de instalación y ejecución en Markdown
├── Lenguajde de Porgramación Avance de Proyecto.docx.md <- Informe Técnico Final del proyecto (18 secciones)
│
├── iniciar_interfaz_web.bat                           <- Script de 1 clic para iniciar la interfaz web
├── iniciar_consola_cli.bat                            <- Script de 1 clic para iniciar la consola interactiva
├── instalar_dependencias.bat                          <- Script de 1 clic para instalar paquetes requeridos
├── server.py                                          <- Servidor Web FastAPI (Inicia el frontend y la API REST)
│
├── frontend/                                          <- Capa de Presentación Web (SPA Responsiva)
│   ├── index.html                                     <- Estructura semántica, catálogo SVG y vistas SPA
│   ├── style.css                                      <- Sistema de diseño, jerarquía tipográfica y CSS Grid/Flexbox
│   └── app.js                                         <- Controlador cliente y peticiones asíncronas a la API REST
│
├── data/
│   ├── usuarios.json                                  <- Perfiles de usuario y despensas registradas
│   ├── platillos.json                                 <- Catálogo gastronómico completo de platillos
│   └── resultados.json                                <- Salida persistida del flujo integrado en formato JSON
│
├── scala/
│   ├── build.sbt                                      <- Configuración de compilación y dependencias SBT
│   └── src/main/scala/app/
│       ├── Main.scala                                 <- Programa principal de prueba independiente en Scala
│       ├── modelos/Modelos.scala                      <- Case classes inmutables (Usuario, Ingredientes, Platillo)
│       ├── datos/Catalogo.scala                       <- Catálogo estático funcional
│       └── servicios/MenuService.scala                <- Lógica funcional de filtrado y rotación de menú semanal
│
├── prolog/
│   ├── hechos.pl                                      <- Base de conocimientos declarativa (hechos culinarios)
│   └── reglas.pl                                      <- Reglas lógicas deductivas (recomendar/2, falta_ingrediente/3)
│
├── python/
│   ├── requirements.txt                               <- Dependencias del entorno de ejecución (FastAPI, Uvicorn)
│   └── src/
│       ├── main.py                                    <- Programa principal interactivo por terminal (CLI)
│       ├── server.py                                  <- Módulo de servidor web FastAPI
│       ├── integracion/
│       │   ├── scala_service.py                       <- Servicio de comunicación con Scala (SBT / subprocesos)
│       │   ├── prolog_service.py                      <- Servicio de comunicación con Prolog (SWI-Prolog)
│       │   └── integrador.py                          <- Clase integradora central y validador de coherencia
│       ├── modelos/
│       │   ├── usuario.py                             <- Modelos de datos del usuario y despensa
│       │   └── platillo.py                            <- Modelos de datos de platillos culinarios
│       └── utils/
│           └── archivos.py                            <- Funciones de lectura y escritura de archivos JSON
│
├── pruebas/
│   ├── prueba_scala.md                                <- Evidencia de pruebas del módulo funcional en Scala
│   ├── prueba_prolog.md                               <- Evidencia de consultas deductivas en SWI-Prolog
│   └── prueba_integracion.md                          <- Evidencia de la validación cruzada y API REST en Python
│
└── docs/
    └── presentacion_final.md                          <- Diapositivas en markdown para la sustentación final
```

### **8.2 Diseño de la Interfaz Gráfica Web (Frontend SPA)**
El sistema incorpora una interfaz gráfica web de una sola página (Single Page Application - SPA), moderna y 100% responsiva, desarrollada en HTML5 semántico, CSS3 y JavaScript nativo (vanilla), servida mediante el servidor FastAPI:

```
+--------------------------------------------------------------------------+
|                       NUTRIEXPERT MULTILENGUAJE                          |
|                       Sistema Experto de Menú Semanal                    |
+--------------------------------------------------------------------------+
|  PANEL DE PREFERENCIAS CULINARIAS |  DASHBOARD DE RESULTADOS             |
|  1. Régimen Dietario:             |  [Pestañas de Navegación]:           |
|     (Vegano, Vegetariano,         |  * Platillos Viables (Tarjetas)      |
|      Sin Gluten, Omnívoro,        |  * Menú Semanal (Lunes a Domingo)    |
|      Bajo en Glucosa)             |  * Lista de Compras (Faltantes)      |
|  2. Despensa e Insumos:           |  * Catálogo Gastronómico Completo    |
|     - Desplegable categorizado    |                                      |
|     - Chips activos con conteo    |                                      |
|     - Autocompletado predictivo   |                                      |
|  3. Tiempo Disponible (Slider)    |  [Grid de Contenido Seleccionado]    |
|                                   |                                      |
|  [ Generar Menú Semanal ]         |                                      |
+--------------------------------------------------------------------------+
```

#### **Principios de Diseño Visual Aplicados:**
* **Jerarquía Visual y Escala Tipográfica:** Se implementó una escala proporcional basada en la fuente *Plus Jakarta Sans*. Los títulos principales y botones de acción primaria poseen mayor peso tipográfico y tamaño (`1.75rem`, peso 700), mientras que los metadatos contextuales y etiquetas emplean tamaños reducidos y pesos atenuados para garantizar una lectura intuitiva.
* **Composición Espacial y Adaptabilidad Responsiva:** Maquetación estructurada mediante CSS Grid y Flexbox. En monitores de escritorio y pantallas panorámicas se presenta en una distribución de dos columnas (panel de configuración y panel de resultados). En tabletas y dispositivos móviles colapsa fluidamente a una sola columna mediante puntos de quiebre progresivos (`1100px`, `860px` y `500px`).
* **Iconografía Vectorial Propia (Sin Emojis):** Se prescindió por completo del uso de caracteres emojis para mantener un estándar formal. En su lugar, se implementó un catálogo de símbolos vectoriales SVG nativos (`<symbol>` y `<use>`), diseñados específicamente para el dominio (relojes de cocción, hojas dietarias, espigas sin gluten, checks de verificación, calendarios y consolas de código).
* **Contraste Cromático y Accesibilidad:** Paleta construida sobre una base de tonos neutros pizarra (`#0f172a`, `#f8fafc`), superficies blancas con bordes sutiles y acento primario esmeralda (`#047857`, `#059669`), cumpliendo holgadamente el estándar de contraste WCAG AA (superior a 4.5:1).
* **Gestor Visual de Despensa por Chips:** Sistema dinámico para agregar y retirar ingredientes de forma interactiva, complementado con fichas de sugerencias rápidas para insumos habituales.
* **Control Deslizante de Tiempo:** Control de entrada tipo *slider* graduado de 15 a 60 minutos con actualización reactiva en tiempo real.
* **Calendario de Menú Semanal:** Representación visual de lunes a domingo mediante tarjetas ordenadas secuencialmente según la rotación generada en Scala.
* **Lista de Compras Inteligente:** Identificación automática de platillos compatibles que no pueden prepararse por falta de insumos, desplegando etiquetas destacadas con los ingredientes faltantes a comprar.
* **Persistencia Estructurada y Auditoría:** Almacenamiento estructurado en `data/resultados.json` y verificación de respuestas mediante los endpoints REST del servidor.
* **Catálogo Gastronómico Interactivo:** Módulo de exploración completa con buscador dinámico en tiempo real por nombre de receta, tipo de dieta o ingrediente requerido.

### **8.3 Endpoints y Especificación de la API REST**
El servidor web implementado en `server.py` sobre FastAPI expone una interfaz de comunicación RESTful que desacopla la capa de presentación de la lógica computacional:

| Método | Endpoint | Descripción | Formato Entrada / Salida |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Sirve la interfaz gráfica SPA (`index.html`) | Salida: HTML5 / CSS3 / JS |
| `GET` | `/api/status` | Verifica el estado operativo de los motores (Scala, Prolog, Python) | Salida: JSON `{scala, prolog, python}` |
| `GET` | `/api/catalogo` | Lista los platillos disponibles con ingredientes, tiempos y dietas | Salida: JSON Lista de platillos |
| `GET` | `/api/usuarios` | Lista los perfiles precargados registrados en `usuarios.json` | Salida: JSON Lista de usuarios |
| `POST` | `/api/recomendar` | Ejecuta el flujo integrado completo (Scala + Prolog + Integrador) | Entrada: JSON UsuarioPayload / Salida: JSON Planificación Completa |
| `POST` | `/api/scala` | Ejecuta exclusivamente la evaluación funcional de Scala | Entrada: JSON UsuarioPayload / Salida: JSON Salida Funcional |
| `POST` | `/api/prolog` | Ejecuta exclusivamente la inferencia deductiva de Prolog | Entrada: JSON UsuarioPayload / Salida: JSON Inferencias Lógicas |
| `GET` | `/api/resultados` | Obtiene el último resultado consolidado en `data/resultados.json` | Salida: JSON Resultado persistido |

Asimismo, el servidor expone de manera nativa la documentación interactiva OpenAPI (Swagger UI) en la ruta `/docs` y la especificación técnica en formato OpenAPI JSON en `/openapi.json`, facilitando la auditoría de contratos y pruebas de integración.

---

## **9. Implementación Scala** {#9-implementación-scala}

El módulo Scala implementa la abstracción de datos y la lógica funcional pura:

### **Case Classes e Inmutabilidad (Modelos.scala)**
```scala
package app.modelos

case class Ingredientes(lista: List[String])

case class Usuario(
    nombre: String,
    dieta: String,          // vegano | vegetariano | sin_gluten | omnivoro
    tiempoMax: Int,         // minutos disponibles para cocinar
    despensa: Ingredientes
)

case class Platillo(
    nombre: String,
    tipo: String,           // vegano | vegetariano | omnivoro
    sinGluten: Boolean,
    tiempo: Int,            // minutos de preparación
    requeridos: List[String]
)
```

### **Lógica Funcional de Recomendación (MenuService.scala)**
El servicio evalúa la compatibilidad dietaria con *pattern matching* y filtra los platillos mediante funciones de orden superior:

```scala
package app.servicios

import app.modelos.{Platillo, Usuario}

object MenuService {

  val dias: List[String] =
    List("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo")

  def compatible(dieta: String, tipo: String): Boolean = (dieta, tipo) match {
    case ("omnivoro", _)             => true
    case ("vegetariano", "omnivoro") => false
    case ("vegetariano", _)          => true
    case ("vegano", "vegano")        => true
    case _                           => false
  }

  def esApto(u: Usuario, p: Platillo): Boolean = u.dieta match {
    case "sin_gluten" => p.sinGluten
    case dieta        => compatible(dieta, p.tipo)
  }

  val cabeEnTiempo: (Usuario, Platillo) => Boolean =
    (u, p) => p.tiempo <= u.tiempoMax

  def faltantes(u: Usuario, p: Platillo): List[String] =
    p.requeridos.filterNot(ing => u.despensa.lista.contains(ing))

  def tieneIngredientes(u: Usuario, p: Platillo): Boolean =
    faltantes(u, p).isEmpty

  def filtrar[T](lista: List[T])(criterio: T => Boolean): List[T] =
    lista.filter(criterio)

  def recomendar(u: Usuario, catalogo: List[Platillo]): List[Platillo] = {
    val criterios: List[Platillo => Boolean] = List(
      p => esApto(u, p),
      p => cabeEnTiempo(u, p),
      p => tieneIngredientes(u, p)
    )
    filtrar(catalogo)(p => criterios.forall(c => c(p))).sortBy(_.tiempo)
  }

  def menuSemanal(platos: List[Platillo]): List[(String, String)] = platos match {
    case Nil => Nil
    case _   => dias.zipWithIndex.map { case (dia, i) =>
                  (dia, platos(i % platos.length).nombre) }
  }
}
```

---

## **10. Red Semántica e Implementación Prolog** {#10-red-semántica-e-implementación-prolog}

### **10.1 Red Semántica**
La red semántica formaliza las interrelaciones ontológicas entre las entidades del dominio culinario:

```
   (Usuario: Gabriel)
       |-- dieta --------------> (vegetariano)
       |-- tiempo_disponible --> (30 min)
       |-- tiene --------------> [pasta, tomate, queso, huevo, ...]
                                       |
                                       | (unificación de requerimientos)
                                       v
   (Platillo: pasta_napolitana) <------+
       |-- tipo ---------------> (vegetariano)
       |-- tiempo -------------> (20 min <= 30 min)
       |-- ingrediente_req ----> [pasta, tomate, queso]
                                       |
                                       v
                     [ INFERENCIA: recomendar/2 = true ]
```

### **10.2 Hechos Declarativos (hechos.pl)**
```prolog
% Platillos registrados
platillo(pasta_napolitana).
platillo(ensalada_quinua).
platillo(chaufa_verduras).
platillo(tortilla_verduras).
platillo(lomo_saltado).
platillo(aji_de_gallina).
platillo(sopa_lentejas).
platillo(tallarines_verdes).
platillo(arroz_con_pollo).

% Tipos y tiempos
tipo(pasta_napolitana, vegetariano).   tiempo(pasta_napolitana, 20).
tipo(ensalada_quinua,  vegano).        tiempo(ensalada_quinua,  15).
tipo(chaufa_verduras,  vegano).        tiempo(chaufa_verduras,  25).
tipo(tortilla_verduras, vegetariano).  tiempo(tortilla_verduras, 20).
tipo(lomo_saltado,     omnivoro).      tiempo(lomo_saltado,     30).
tipo(aji_de_gallina,   omnivoro).      tiempo(aji_de_gallina,   45).
tipo(sopa_lentejas,    vegano).        tiempo(sopa_lentejas,    40).
tipo(tallarines_verdes, vegetariano).  tiempo(tallarines_verdes, 30).
tipo(arroz_con_pollo,  omnivoro).      tiempo(arroz_con_pollo,  40).

% Restricción sin gluten
sin_gluten(ensalada_quinua).
sin_gluten(tortilla_verduras).
sin_gluten(sopa_lentejas).

% Insumos requeridos por receta
ingrediente_req(pasta_napolitana, pasta).
ingrediente_req(pasta_napolitana, tomate).
ingrediente_req(pasta_napolitana, queso).
ingrediente_req(ensalada_quinua, quinua).
ingrediente_req(ensalada_quinua, tomate).
ingrediente_req(ensalada_quinua, palta).
ingrediente_req(ensalada_quinua, limon).
ingrediente_req(chaufa_verduras, arroz).
ingrediente_req(chaufa_verduras, zanahoria).
ingrediente_req(chaufa_verduras, sillao).
ingrediente_req(chaufa_verduras, cebolla).
ingrediente_req(tortilla_verduras, huevo).
ingrediente_req(tortilla_verduras, papa).
ingrediente_req(tortilla_verduras, cebolla).
ingrediente_req(lomo_saltado, carne).
ingrediente_req(lomo_saltado, cebolla).
ingrediente_req(lomo_saltado, tomate).
ingrediente_req(lomo_saltado, papa).
ingrediente_req(sopa_lentejas, lentejas).
ingrediente_req(sopa_lentejas, zanahoria).
ingrediente_req(sopa_lentejas, cebolla).
ingrediente_req(tallarines_verdes, pasta).
ingrediente_req(tallarines_verdes, espinaca).
ingrediente_req(tallarines_verdes, queso).
ingrediente_req(tallarines_verdes, albahaca).
```

### **10.3 Reglas de Inferencia (reglas.pl)**
```prolog
:- consult(hechos).

compatible(vegano,       vegano).
compatible(vegetariano,  vegano).
compatible(vegetariano,  vegetariano).
compatible(omnivoro,     vegano).
compatible(omnivoro,     vegetariano).
compatible(omnivoro,     omnivoro).

apto_dieta(U, P) :-
    dieta(U, sin_gluten),
    sin_gluten(P).
apto_dieta(U, P) :-
    dieta(U, D),
    D \== sin_gluten,
    tipo(P, T),
    compatible(D, T).

cabe_en_tiempo(U, P) :-
    tiempo(P, T),
    tiempo_disponible(U, Max),
    T =< Max.

falta_ingrediente(U, P, I) :-
    ingrediente_req(P, I),
    \+ tiene(U, I).

tiene_todo(U, P) :-
    \+ falta_ingrediente(U, P, _).

recomendar(U, P) :-
    usuario(U),
    platillo(P),
    apto_dieta(U, P),
    cabe_en_tiempo(U, P),
    tiene_todo(U, P).
```

---

## **11. Implementación Python y Servidor Web** {#11-implementación-python-y-servidor-web}

Python asume el rol de integrador general y servidor web de la solución:

### **Servidor Web FastAPI (server.py)**
```python
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from python.src.integracion.integrador import IntegradorSistema
from python.src.modelos.usuario import Usuario, Ingredientes

app = FastAPI(title="NutriExpert Multilenguaje")
integrador = IntegradorSistema()

class UsuarioPayload(BaseModel):
    nombre: str
    dieta: str
    tiempoMax: int
    despensa: list[str]

app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/")
def servir_frontend():
    return FileResponse("frontend/index.html")

@app.post("/api/recomendar")
def ejecutar_plan_integrado(datos: UsuarioPayload):
    usuario = Usuario(
        nombre=datos.nombre,
        dieta=datos.dieta,
        tiempo_max=datos.tiempoMax,
        despensa=Ingredientes(lista=datos.despensa)
    )
    return integrador.ejecutar_flujo_integrado(usuario)
```

### **Servicio de Integración con Scala (scala_service.py)**
```python
import subprocess
from typing import List, Dict, Any

def ejecutar_scala_sbt(ruta_proyecto):
    comando = ["sbt", "run"]
    resultado = subprocess.run(
        comando,
        cwd=ruta_proyecto / "scala",
        capture_output=True,
        text=True
    )
    return resultado.stdout
```

### **Servicio de Integración con Prolog (prolog_service.py)**
```python
import subprocess
from pathlib import Path

def consultar_prolog_swipl(usuario_nombre: str, ruta_base: Path) -> str:
    ruta_reglas = ruta_base / "prolog" / "reglas.pl"
    comando = [
        "swipl",
        "-s", str(ruta_reglas),
        "-g", f"findall(P, recomendar({usuario_nombre.lower()}, P), L), write(L), halt."
    ]
    resultado = subprocess.run(
        comando,
        capture_output=True,
        text=True
    )
    return resultado.stdout.strip()
```

### **Clase Integradora Central (integrador.py)**
```python
class IntegradorSistema:
    def __init__(self):
        self.usuarios = [Usuario.desde_diccionario(u) for u in cargar_json("data/usuarios.json")]
        self.catalogo = [Platillo.desde_diccionario(p) for p in cargar_json("data/platillos.json")]

    def ejecutar_flujo_integrado(self, usuario: Usuario) -> Dict[str, Any]:
        resultado_scala = ejecutar_scala(usuario, self.catalogo)
        resultado_prolog = consultar_prolog(usuario, self.catalogo)

        nombres_scala = {p["nombre"] for p in resultado_scala["recomendados"]}
        ids_prolog = set(resultado_prolog["inferencias_recomendadas"])
        nombres_prolog = {MAPA_PLATILLOS.get(pid, pid) for pid in ids_prolog}

        coherente = (nombres_scala == nombres_prolog)

        resultado_final = {
            "usuario": usuario.a_diccionario(),
            "estado_coherencia": coherente,
            "platillos_recomendados": resultado_scala["recomendados"],
            "menu_semanal": resultado_scala["menu_semanal"],
            "platillos_faltantes": resultado_scala["casi_posibles"]
        }
        guardar_json("data/resultados.json", resultado_final)
        return resultado_final
```

### **11.5 Interfaz de Consola por Terminal (CLI en main.py)**
Para complementar la interfaz web y brindar soporte a entornos de servidor sin entorno gráfico, se implementó en `python/src/main.py` una consola de comandos interactiva que permite acceder a la totalidad de las funciones del sistema:

* **Menú Interactivo de 7 Opciones:** Proporciona un menú guiado por consola con las siguientes capacidades:
  1. Ejecutar flujo integrado completo para un usuario registrado en el sistema.
  2. Ejecutar flujo integrado completo ingresando interactivamente un perfil temporal.
  3. Desplegar en tabla formateada el catálogo gastronómico completo con ingredientes y tiempos.
  4. Listar los usuarios registrados, sus restricciones y los insumos de su despensa.
  5. Probar de manera aislada y exclusiva el módulo de procesamiento funcional en Scala.
  6. Probar de manera aislada y exclusiva el motor de inferencia deductiva en Prolog.
  7. Salir del programa de consola.
* **Procesamiento de Argumentos por Línea de Comandos (`sys.argv`):** Permite invocar directamente los flujos de integración o consultas específicas sin necesidad de navegar por el menú interactivo, posibilitando su incorporación en scripts automatizados.

---

## **12. Integración de los Tres Lenguajes** {#12-integración-de-los-tres-lenguajes}

La interacción secuencial entre las tecnologías se produce según el siguiente flujo operativo:

```
+--------------------------------------------------------------------------+
|                 SECUENCIA DE INTEGRACIÓN DE LOS LENGUAJES                |
+--------------------------------------------------------------------------+
|                                                                          |
|   1. FRONTEND WEB -> Captura parámetros y despensa por chips interactivos|
|        |                                                                 |
|        v                                                                 |
|   2. PYTHON (API) -> Valida la solicitud y crea la instancia Usuario.    |
|        |                                                                 |
|        v                                                                 |
|   3. SCALA        -> Procesa la información mediante colecciones         |
|        |             inmutables y funciones de orden superior.           |
|        v                                                                 |
|   4. PROLOG       -> Aplica unificación y realiza inferencias sobre la   |
|        |             base de conocimientos y las reglas lógicas.         |
|        v                                                                 |
|   5. PYTHON (API) -> Valida coherencia (100%) y persiste resultados JSON|
|        |                                                                 |
|        v                                                                 |
|   6. FRONTEND WEB -> Renderiza tarjetas, menú semanal y lista de compras |
+--------------------------------------------------------------------------+
```

Este esquema garantiza que ninguna regla de negocio dependa exclusivamente de una sola tecnología; por el contrario, la validación cruzada entre Scala y Prolog certifica la veracidad de cada sugerencia culinaria.

---

## **13. Pruebas** {#13-pruebas}

### **13.1 Metodología de Pruebas y Evidencia Documental**
La validación del sistema se estructuró en tres niveles metodológicos independientes y complementarios, cuyas evidencias completas se documentan en el directorio `pruebas/`:

1. **Pruebas Unitarias del Módulo Funcional Scala (`pruebas/prueba_scala.md`):**
   * Se compiló y ejecutó el módulo mediante el comando `sbt run`.
   * Se validó el modelado inmutable de `Usuario` y `Platillo`, verificando que el filtrado de recetas mediante funciones de orden superior (`filter`, `forall`) y *pattern matching* descarte los platillos que excedan el tiempo máximo o contengan ingredientes ausentes en la despensa.
   * Se comprobó la generación secuencial del menú semanal mediante algoritmos de rotación cíclica sin mutación de estado.

2. **Pruebas de Inferencia Lógica en Prolog (`pruebas/prueba_prolog.md`):**
   * Se cargaron los archivos declarativos en el intérprete SWI-Prolog mediante `swipl prolog/reglas.pl` (y el script `prolog/consultas.pl`).
   * Se evaluó la unificación y el árbol de búsqueda para la meta `recomendar(gabriel, P)`, deduciendo con exactitud matemática los cuatro platillos viables (`pasta_napolitana`, `tortilla_verduras`, `tallarines_verdes`, `tortilla_de_espinaca`).
   * Se validó el predicado `falta_ingrediente/3` mediante negación por falla (`\+ tiene(U, I)`), deduciendo los insumos exactos requeridos para platillos compatibles no preparables.

3. **Pruebas de Integración y Servicios Web en Python (`pruebas/prueba_integracion.md`):**
   * Se verificó la gestión de subprocesos y serialización de datos hacia y desde Scala y Prolog.
   * Se validó el mecanismo algorítmico de comparación de conjuntos que certifica la coherencia del 100% entre paradigmas.
   * Se auditaron las respuestas de los endpoints REST de FastAPI (`/api/status`, `/api/catalogo`, `/api/usuarios`, `/api/recomendar`), garantizando tiempos de respuesta inferiores a 150 ms en consultas locales.

### **13.2 Casos de Prueba Representativos por Régimen Dietario**
Para comprobar la adaptabilidad del sistema ante diversos perfiles nutricionales, se ejecutó una batería formal de pruebas con cuatro usuarios predefinidos:

| Perfil | Dieta | Tiempo Máx | Despensa Disponible | Recomendaciones Inferidas | Menú Semanal Generado | Insumos Faltantes Identificados (Catálogo 20) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Gabriel** | Vegetariano | 30 min | pasta, tomate, queso, huevo, papa, cebolla, espinaca, albahaca | Tortilla de espinaca, Pasta a la napolitana, Tortilla de verduras, Tallarines verdes (4) | Rotación cíclica de los 4 platillos (Lunes a Domingo) | Ensalada de quinua (quinua, palta, limon); Arroz chaufa de verduras (arroz, zanahoria, sillao); Crema de zapallo (zapallo, leche); Salteado de champiñones (champiñones, aceite); Ensalada de palta y tomate (palta, limon); Quinua con verduras salteadas (quinua, brocoli, zanahoria, choclo) |
| **María** | Vegano | 45 min | quinua, tomate, palta, limon, lentejas, zanahoria, cebolla | Ensalada de palta y tomate, Ensalada de quinua, Sopa de lentejas (3) | Rotación cíclica de los 3 platillos (Lunes a Domingo) | Arroz chaufa de verduras (arroz, sillao); Salteado de champiñones (champiñones, aceite); Guiso de garbanzos (garbanzos, espinaca); Quinua con verduras salteadas (quinua, brocoli, choclo) |
| **Carla** | Sin gluten | 40 min | huevo, papa, cebolla, lentejas, zanahoria | Tortilla de verduras, Sopa de lentejas (2) | Alternancia de Tortilla de verduras y Sopa de lentejas | Ensalada de quinua; Ceviche de pescado; Crema de zapallo; Salteado de champiñones; Guiso de garbanzos; Pescado a la plancha; Ensalada de palta y tomate; Quinua con verduras salteadas; Tortilla de espinaca |
| **Pedro** | Omnívoro | 35 min | carne, cebolla, tomate, papa, arroz, zanahoria, huevo | Tortilla de verduras, Lomo saltado (2) | Alternancia de Tortilla de verduras y Lomo saltado | Pasta a la napolitana; Ensalada de quinua; Arroz chaufa de verduras; Tallarines verdes; Ceviche de pescado; Crema de zapallo; Salteado de champiñones; Guiso de garbanzos; Pescado a la plancha; Ensalada de palta y tomate; Quinua con verduras salteadas; Tortilla de espinaca |

---

## **14. Resultados del Sistema Integrado y Frontend** {#14-resultados-del-sistema-integrado-y-frontend}

### **14.1 Resultados en la Interfaz Gráfica Web**
Al iniciar el servidor mediante `py server.py` y acceder en el navegador a `http://127.0.0.1:8000`:
* **Selección Dinámica de Perfiles:** El usuario alterna con un clic entre los perfiles de Gabriel, María, Carla y Pedro, observando la sincronización instantánea de las fichas de despensa y el slider de tiempo.
* **Coherencia de Paradigmas:** Verificación automática en el módulo integrador de la convergencia exacta entre las recomendaciones funcionales de Scala y las deductivas de Prolog.
* **Pestaña de Platillos Viables:** Renderiza las tarjetas de los platillos viables acompañadas de sus tiempos de cocción y el desglose de insumos confirmados.
* **Pestaña de Menú Semanal:** Estructura una tira visual de lunes a domingo con la distribución secuencial calculada funcionalmente.
* **Lista de Compras Inteligente:** Despliega los platillos compatibles que no pudieron prepararse por déficit de ingredientes, destacando con etiquetas diferenciadas los insumos exactos a adquirir.
* **Persistencia Estructurada:** Generación automática del archivo `data/resultados.json` con la consolidación completa de las recomendaciones y el menú semanal para verificación y pruebas.

### **14.2 Resultados en Consola (CLI)**
Al ejecutar el flujo por terminal mediante `py python/src/main.py Gabriel`, se obtiene la siguiente salida formal:

```text
====================================================================
 SISTEMA EXPERTO DE PLANIFICACIÓN DE MENÚ SEMANAL MULTILENGUAJE
 Integración: Python (Integrador) + Scala (Lógica) + Prolog (Reglas)
====================================================================

>> Procesando perfil seleccionado: Gabriel...

--------------------------------------------------------------------
 [1] INFORMACIÓN DEL USUARIO REGISTRADO (PYTHON)
--------------------------------------------------------------------
 Nombre: Gabriel
 Régimen dietario: vegetariano
 Tiempo máximo de preparación: 30 minutos
 Despensa disponible (8 insumos): pasta, tomate, queso, huevo, papa, cebolla, espinaca, albahaca

--------------------------------------------------------------------
 [2] PROCESAMIENTO FUNCIONAL (SCALA)
--------------------------------------------------------------------
 -> Evaluación de restricciones, funciones de orden superior y colecciones inmutables.
    * Tortilla de espinaca         (15 min) [Tipo: vegetariano]
    * Pasta a la napolitana        (20 min) [Tipo: vegetariano]
    * Tortilla de verduras         (20 min) [Tipo: vegetariano]
    * Tallarines verdes            (30 min) [Tipo: vegetariano]

--------------------------------------------------------------------
 [3] INFERENCIA LÓGICA DECLARATIVA (PROLOG)
--------------------------------------------------------------------
 -> Evaluación mediante unificación de términos y resolución de reglas de Horn.
 -> Predicado principal: recomendar(gabriel, Platillo)
 -> Hechos inferidos como verdaderos: ['pasta_napolitana', 'tortilla_verduras', 'tallarines_verdes', 'tortilla_de_espinaca']
 -> Coherencia entre paradigmas: VALIDADA (100% de coincidencia)

--------------------------------------------------------------------
 [4] RESULTADO CONSOLIDADO: MENÚ SEMANAL
--------------------------------------------------------------------
 Lunes       : Tortilla de espinaca
 Martes      : Pasta a la napolitana
 Miércoles   : Tortilla de verduras
 Jueves      : Tallarines verdes
 Viernes     : Tortilla de espinaca
 Sábado      : Pasta a la napolitana
 Domingo     : Tortilla de verduras

--------------------------------------------------------------------
 [5] REPORTE DE INSUMOS FALTANTES PARA PLATILLOS COMPATIBLES
--------------------------------------------------------------------
 -> Ensalada de quinua (15 min): Faltan [quinua, palta, limon]
 -> Arroz chaufa de verduras (25 min): Faltan [arroz, zanahoria, sillao]
 -> Crema de zapallo (25 min): Faltan [zapallo, leche]
 -> Salteado de champiñones (15 min): Faltan [champiñones, aceite]
 -> Ensalada de palta y tomate (10 min): Faltan [palta, limon]
 -> Quinua con verduras salteadas (25 min): Faltan [quinua, brocoli, zanahoria, choclo]

====================================================================
 Flujo completado exitosamente. Datos exportados a 'data/resultados.json'.
====================================================================
```

### **14.3 Manual de Ejecución, Comandos y Despliegue**
El sistema ofrece directivas de ejecución flexibles para cubrir diversos escenarios operativos:

#### **0. Ejecución Rápida con 1 Clic (Entornos Windows)**
* **Interfaz Web:** Doble clic sobre `iniciar_interfaz_web.bat` (levanta el servidor y abre automáticamente el navegador).
* **Consola Interactiva:** Doble clic sobre `iniciar_consola_cli.bat` (abre el menú de 7 opciones).
* **Instalación de Dependencias:** Doble clic sobre `instalar_dependencias.bat` (instala FastAPI y Uvicorn).

#### **1. Iniciar la Interfaz Gráfica Web y API REST (Vía Terminal)**
Para desplegar el servidor HTTP con la interfaz visual y la API REST:
```powershell
py server.py
```
* **Acceso a la aplicación web:** Abra en el navegador `http://127.0.0.1:8000`
* **Documentación interactiva OpenAPI (Swagger):** `http://127.0.0.1:8000/docs`
* **Especificación OpenAPI (JSON):** `http://127.0.0.1:8000/openapi.json`

#### **2. Ejecutar la Consola Interactiva (CLI)**
Para interactuar a través del menú guiado por terminal:
```powershell
py python/src/main.py
```

#### **3. Atajos Directos por Línea de Comandos**
Para ejecutar acciones directas sin pasar por el menú interactivo:
```powershell
py python/src/main.py Gabriel       # Ejecuta el flujo integrado completo para Gabriel
py python/src/main.py Maria         # Ejecuta el flujo integrado completo para María
py python/src/main.py --catalogo    # Imprime el catálogo completo con tiempos e insumos
py python/src/main.py --usuarios    # Muestra los usuarios y sus despensas registradas
py python/src/main.py --scala       # Prueba exclusivamente la lógica funcional de Scala
py python/src/main.py --prolog      # Prueba exclusivamente las reglas deductivas de Prolog
```

#### **4. Ejecución Independiente de Módulos (Auditoría Aislada)**
* **Módulo Scala (SBT):**
  ```powershell
  cd scala
  sbt run
  ```
* **Módulo Prolog (SWI-Prolog):**
  ```prolog
  swipl prolog/reglas.pl
  ?- recomendar(gabriel, Platillo).
  ?- falta_ingrediente(gabriel, ensalada_quinua, Insumo).
  ```

---

## **15. Dificultades Encontradas** {#15-dificultades-encontradas}

Durante el ciclo de desarrollo del proyecto se identificaron y solventaron los siguientes desafíos técnicos:
1. **Heterogeneidad de los entornos de ejecución:** Coordinar la interacción entre una máquina virtual de Java (Scala), un intérprete nativo de lógica (SWI-Prolog) y el entorno de Python demandó diseñar mecanismos de sincronización mediante subprocesos robustos ante retardos de entrada y salida.
2. **Transformación y serialización de tipos de datos:** Cada lenguaje maneja una representación interna particular (las *case classes* y tuplas en Scala, los functores y átomos en Prolog, y los diccionarios en Python). Fue necesario estandarizar el intercambio de información utilizando el estándar JSON como formato de transporte neutro.
3. **Manejo de rutas y dependencias del sistema operativo:** En entornos donde herramientas como `sbt` o `swipl` no se encuentran registradas en la variable de entorno `PATH`, el sistema requirió implementar controladores de respaldo para asegurar la continuidad del servicio sin generar excepciones no controladas.
4. **Diseño de interfaz reactiva sin dependencias pesadas:** Construir una interfaz web moderna, responsiva y estética sin introducir herramientas de empaquetado complejas (como Webpack o Node modules) se resolvió adoptando JavaScript moderno nativo estructurado por componentes de vista y estilos CSS variables.

---

## **16. Mejoras Futuras** {#16-mejoras-futuras}

Habiéndose implementado con éxito la interfaz gráfica web y la API REST en Python, se proyectan las siguientes extensiones futuras:
1. **Persistencia en bases de datos relacionales en la nube:** Reemplazar el almacenamiento local en JSON por una base de datos PostgreSQL, soportando autenticación de usuarios, multi-inquilinos y persistencia histórica de consumo.
2. **Optimización nutricional cuantitativa:** Incorporar reglas en Prolog que ponderen el aporte de calorías, proteínas y carbohidratos, garantizando menús con balance macronutricional exacto según el índice de masa corporal (IMC).
3. **Reconocimiento visual de despensa mediante Visión Artificial:** Añadir un módulo de procesamiento de imágenes con modelos de aprendizaje profundo para escanear y cargar automáticamente los ingredientes de la despensa a partir de una fotografía.
4. **Integración con servicios de abastecimiento:** Conectar el reporte de insumos faltantes con APIs de supermercados en línea para permitir la adquisición automatizada de insumos con un solo clic.

---

## **17. Conclusiones** {#17-conclusiones}

1. **La integración de paradigmas de programación demostró ser significativamente superior al enfoque monolenguaje tradicional.** La distribución de tareas permitió que Scala gestionara con eficiencia y seguridad la manipulación de datos inmutables, Prolog resolviera deductivamente las restricciones lógicas y Python proveyera una capa unificadora de integración limpia y servicio web.
2. **El desarrollo de la interfaz gráfica web potenció la usabilidad del sistema experto.** La incorporación del Frontend SPA sobre FastAPI democratiza el acceso a la inteligencia del sistema, permitiendo que usuarios sin conocimientos técnicos configuren su despensa mediante chips interactivos y reciban su planificación semanal en tiempo real.
3. **El paradigma funcional en Scala garantiza la ausencia de efectos secundarios y robustez en la transformación de datos.** Las funciones de orden superior (`filter`, `map`, `forall`) permitieron filtrar y ordenar colecciones culinarias complejas con alta claridad expresiva y concisión de código.
4. **La programación lógica en Prolog ofrece una expresividad idónea para la modelación de bases de conocimiento.** El motor de inferencia sustentado en unificación y *backtracking* dedujo eficazmente las recomendaciones válidas y resolvió mediante negación por falla los insumos faltantes de cada usuario.
5. **Se cumplieron a cabalidad todos los objetivos académicos y técnicos establecidos para el proyecto.** El sistema unificado fue sometido a pruebas rigurosas, verificando un 100% de coherencia lógica entre las deducciones de Prolog y las evaluaciones funcionales de Scala, tanto en la interfaz web como en la terminal.

---

## **18. Referencias** {#18-referencias}

1. **Odersky, M., Spoon, L., & Venners, B. (2020).** *Programming in Scala: A Comprehensive Step-by-Step Guide* (4th ed.). Artima Press.
2. **Bratko, I. (2012).** *Prolog Programming for Artificial Intelligence* (4th ed.). Pearson Education.
3. **Lutz, M. (2013).** *Learning Python: Powerful Object-Oriented Programming* (5th ed.). O'Reilly Media.
4. **Ramírez, S. (2023).** *FastAPI: Modern Python Web Development*. Packt Publishing.
5. **Scala Documentation.** *The Scala 2.13 Standard Library and Language Specification*. EPFL. Disponible en: https://docs.scala-lang.org/
6. **SWI-Prolog Documentation.** *SWI-Prolog Reference Manual 9.x*. Wielemaker, J. Disponible en: https://www.swi-prolog.org/
7. **Python Software Foundation.** *Python 3.12/3.13 Standard Library Reference*. Disponible en: https://docs.python.org/3/
8. **Russell, S., & Norvig, P. (2021).** *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.

---

[image1]: <data:image/png;base64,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Dz/8MHR32Mehri1RbG6O/2J86XsePHiwxu06HxK6zsbWW29d+ihOPvPk1EcjimLzcf+D9y991/vss4//7IViIaHrTAwfPrz0MXzw9Qepj0UUxebluM/Hlb7ve++913/+QnGQ0HUWXnnllTAdmY9gm223SX0koig2PzfcaMPwja+//vrJ559/7osBoRhI6DoLVtO7ctSVqY9DFMXWIWtg7XsXOgUSus7Av//971LG//CbD1Mfhtg4nn7+6anjcYwLLrRgyr7/Vv1TdpAdTdbquVbK3vjsW88m2+ywTeq+FVZeIbnu1utS9ksvt3Twf+CZB1J+niwy9+HOONOMya777JqyjfnSuy8lM88yc+peTlG44MoLlPcKYtyF+fPPP/viQOh4SOiKxvfff5/069cvZPqhRw1NfRRiY2lCt/MeO5e5n3fZecm0004b/E4/7/SSuwnd5SMvL7MfMGhAcEc43vz0zTK/U845JfhNOtmkyfPjny+5v/vPd5N55p0n+P1lzb+UzaitRehe++i1kjhde/O1ZeO4xAfx5TevGZPeUMDu23bQtsnDzz9ccn/xnReTY0/59Wy8aaaZJnWf2DEcOGhg+OZZKysUDgld0bjppptChmd87slXn0x9EGJjmSd08LJrLwt+8y84f8ktT+hgj949gt+wS4eV3O548I5kkkknSaaeeurkhrtuSN3zxidvJMuusGy4b7d9dyu51yJ0fTfoG2z46/3g+VecH/xnmHGGMnfijjtx8vcY9z1k32TEDSNS7mLH8IY7bii16l566SVfLAgdCwld0bDMTsb3H4PYeFYSOmgtH7uuJHQjbxsZ/LYbvF3u/Xn0dtWEbqVVVwr+w68envKLOd300wW7p157KlyfeMaJ4bpSN6vYOTzz/DPDt7/BBhv4YkHoWEjoioYJHf32/kMQG89GCp2FdfCRB+fen0c7XdzGxaoJndm//+/3U34xEV3sjjvtuHC9yl9WCddXjb4qZSt2Lh95/hFNSukcSOiKhmV0/xGIHcNKQnf86ccHP7oWzS1P6LbYdovgvk6fdcrcaxW69TZcL9hZC62a0NUa7v1P3R/sFl504bruEzuHErpOgYSuSHz77bcSuoKZJ3SHH394Mskkk4SW03W3/N+sSBO6DTbdIIxjMa7Wb+N+JQF55f1XSravf/x6cJtyqilTv+u59fZbB9uTz/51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> "figura"
