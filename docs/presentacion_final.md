# Guía y Estructura de la Presentación Final (16 Diapositivas)

**Curso:** Lenguajes de Programación  
**Docente:** José Espinal Teves  
**Integrantes:** Fabricio Sebastian Pantoja Benites, Kevin Vargas Huaman  
**Proyecto:** Sistema Experto de Planificación de Menú Semanal Multilenguaje  

---

| Diapositiva | Título / Tema | Puntos Clave a Exponer |
| :---: | :--- | :--- |
| **1** | **Portada** | * Título del proyecto.<br>* Nombres de los integrantes.<br>* Curso, docente y Universidad Tecnológica del Perú (UTP). |
| **2** | **Problemática** | * Dificultad de la planificación alimentaria en el hogar.<br>* Desperdicio de insumos perecibles por falta de organización.<br>* Dificultad de conciliar simultáneamente: dieta, tiempo y despensa. |
| **3** | **Solución Propuesta** | * Sistema experto interactivo y adaptativo.<br>* Recomendación de platillos factibles con insumos actuales.<br>* Estructuración automatizada de un menú semanal.<br>* Reporte de compras con ingredientes faltantes para recetas compatibles. |
| **4** | **Objetivos del Proyecto** | * **General:** Diseñar e implementar un sistema experto multilenguaje.<br>* **Específicos:**<br>  1. Lógica funcional con Scala.<br>  2. Inferencia declarativa con Prolog.<br>  3. Integración y persistencia con Python.<br>  4. Validación de coherencia entre paradigmas. |
| **5** | **Tecnologías Utilizadas** | * **Scala:** Paradigma funcional y orientado a objetos.<br>* **Prolog:** Paradigma lógico declarativo.<br>* **Python:** Lenguaje integrador y de comunicación.<br>* Justificación de por qué no se utilizó un único lenguaje. |
| **6** | **Arquitectura General** | * Diagrama interactivo de arquitectura multilenguaje (`.archify/.../nutriexpert-architecture.html`).<br>* Tabla de responsabilidades de cada componente.<br>* Desacoplamiento modular entre datos, lógica y reglas. |
| **7** | **Flujo del Sistema** | * Diagrama de secuencia del ciclo de vida (`.archify/.../recommendation-flow-sequence.html`):<br>  1. Entrada de datos del usuario.<br>  2. Procesamiento funcional en Scala.<br>  3. Inferencia de reglas en Prolog.<br>  4. Validación cruzada de coherencia.<br>  5. Generación del menú y persistencia en JSON. |
| **8** | **Módulo Scala (Lógica y Procesamiento)** | * Diagrama de clases y entidades del dominio (`.archify/.../nutriexpert-models-class.html`).<br>* Uso de *case classes* inmutables (`Usuario`, `Ingredientes`, `Platillo`).<br>* Ausencia de variables de estado mutables y efectos secundarios.<br>* Patrón *Singleton* para catálogo y servicios (`Catalogo`, `MenuService`). |
| **9** | **Código Fuente Destacado de Scala** | * Mostrar fragmentos de `MenuService.scala`:<br>  - *Pattern matching* para compatibilidad de dietas.<br>  - Funciones de orden superior (`filter`, `forall`, `filterNot`).<br>  - Algoritmo de rotación del menú semanal (`zipWithIndex`, `map`). |
| **10** | **Módulo Prolog (Reglas e Inferencia)** | * Representación de la red semántica.<br>* Hechos estáticos de platillos, tiempos y tipos.<br>* Motor deductivo mediante unificación y búsqueda con *backtracking*. |
| **11** | **Código Fuente Destacado de Prolog** | * Mostrar cláusulas de `reglas.pl`:<br>  - `apto_dieta(U, P)` (evaluación con gluten y compatibilidad).<br>  - `cabe_en_tiempo(U, P)` (tiempo límite).<br>  - `falta_ingrediente(U, P, I)` con negación por falla (`\+ tiene(U, I)`).<br>  - Regla integradora `recomendar(U, P)`. |
| **12** | **Módulo Python y API REST** | * Estructura de servicios: `scala_service.py` y `prolog_service.py`.<br>* Servidor web FastAPI (`server.py`) y endpoints REST (`/api/recomendar`).<br>* Persistencia estructurada en `data/resultados.json`. |
| **13** | **Integración de los Tres Lenguajes y Frontend** | * Conexión del Frontend SPA (HTML5/CSS3/JS) con la API REST en Python.<br>* Mecanismo de validación cruzada: `estado_coherencia: true`.<br>* Garantía de que la lógica funcional y la lógica declarativa convergen al 100%. |
| **14** | **Pruebas y Resultados** | * Tabla con los 4 casos de prueba evaluados:<br>  - **Gabriel** (Vegetariano, 30 min).<br>  - **María** (Vegano, 45 min).<br>  - **Carla** (Sin gluten, 40 min).<br>  - **Pedro** (Omnívoro, 35 min). |
| **15** | **Demostración en Vivo del Sistema** | * Demostración de la **Interfaz Gráfica Web** en `http://127.0.0.1:8000` (gestión de despensa con chips, slider de tiempo y menú semanal).<br>* Demostración en consola interactiva (`py python/src/main.py`).<br>* Inspección de la documentación Swagger en `/docs`. |
| **16** | **Conclusiones y Mejoras Futuras** | * Superioridad de la arquitectura multilenguaje frente a la monolítica.<br>* Interfaz gráfica funcional desarrollada exitosamente sobre FastAPI.<br>* Trabajo futuro: Base de datos PostgreSQL en la nube y visión artificial para escaneo de despensa. |

