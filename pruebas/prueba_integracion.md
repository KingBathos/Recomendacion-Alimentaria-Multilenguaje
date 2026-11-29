# Evidencia de Pruebas: Integración Multilenguaje (Python)

**Componente:** `python/src/main.py` y `python/src/integracion/integrador.py`  
**Paradigma:** Multilenguaje (Python + Scala + Prolog)  
**Objetivo:** Validar la coordinación del flujo de datos, la verificación cruzada de coherencia entre la programación funcional y la inferencia declarativa, y la persistencia en formato JSON.

---

## 1. Caso de Prueba 1: Perfil Gabriel (Vegetariano, 30 min)

### Comando ejecutado:
```powershell
py python/src/main.py Gabriel
```

### Salida en consola:
```text
====================================================================
 SISTEMA EXPERTO DE PLANIFICACIÓN DE MENÚ SEMANAL MULTILENGUAJE
 Integración: Python (Integrador) + Scala (Lógica) + Prolog (Reglas)
====================================================================

Usuarios registrados en el sistema:
  1. Gabriel (vegetariano, máx 30 min)
  2. Maria (vegano, máx 45 min)
  3. Carla (sin_gluten, máx 40 min)
  4. Pedro (omnivoro, máx 35 min)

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
    * Pasta a la napolitana        (20 min) [Tipo: vegetariano]
    * Tortilla de verduras         (20 min) [Tipo: vegetariano]
    * Tallarines verdes            (30 min) [Tipo: vegetariano]

--------------------------------------------------------------------
 [3] INFERENCIA LÓGICA DECLARATIVA (PROLOG)
--------------------------------------------------------------------
 -> Evaluación mediante unificación de términos y resolución de reglas de Horn.
 -> Predicado principal: recomendar(gabriel, Platillo)
 -> Hechos inferidos como verdaderos: ['pasta_napolitana', 'tortilla_verduras', 'tallarines_verdes']
 -> Coherencia entre paradigmas: VALIDADA (100% de coincidencia)

--------------------------------------------------------------------
 [4] RESULTADO CONSOLIDADO: MENÚ SEMANAL
--------------------------------------------------------------------
 Lunes       : Pasta a la napolitana
 Martes      : Tortilla de verduras
 Miércoles   : Tallarines verdes
 Jueves      : Pasta a la napolitana
 Viernes     : Tortilla de verduras
 Sábado      : Tallarines verdes
 Domingo     : Pasta a la napolitana

--------------------------------------------------------------------
 [5] REPORTE DE INSUMOS FALTANTES PARA PLATILLOS COMPATIBLES
--------------------------------------------------------------------
 -> Ensalada de quinua (15 min): Faltan [quinua, palta, limon]
 -> Arroz chaufa de verduras (25 min): Faltan [arroz, zanahoria, sillao]

====================================================================
 Flujo completado exitosamente. Datos exportados a 'data/resultados.json'.
====================================================================
```

---

## 2. Caso de Prueba 2: Perfil María (Vegano, 45 min)

### Comando ejecutado:
```powershell
py python/src/main.py Maria
```

### Salida en consola:
```text
>> Procesando perfil seleccionado: Maria...

--------------------------------------------------------------------
 [1] INFORMACIÓN DEL USUARIO REGISTRADO (PYTHON)
--------------------------------------------------------------------
 Nombre: Maria
 Régimen dietario: vegano
 Tiempo máximo de preparación: 45 minutos
 Despensa disponible (7 insumos): quinua, tomate, palta, limon, lentejas, zanahoria, cebolla

--------------------------------------------------------------------
 [2] PROCESAMIENTO FUNCIONAL (SCALA)
--------------------------------------------------------------------
    * Ensalada de quinua           (15 min) [Tipo: vegano]
    * Sopa de lentejas             (40 min) [Tipo: vegano]

--------------------------------------------------------------------
 [3] INFERENCIA LÓGICA DECLARATIVA (PROLOG)
--------------------------------------------------------------------
 -> Predicado principal: recomendar(maria, Platillo)
 -> Hechos inferidos como verdaderos: ['ensalada_quinua', 'sopa_lentejas']
 -> Coherencia entre paradigmas: VALIDADA (100% de coincidencia)

--------------------------------------------------------------------
 [4] RESULTADO CONSOLIDADO: MENÚ SEMANAL
--------------------------------------------------------------------
 Lunes       : Ensalada de quinua
 Martes      : Sopa de lentejas
 Miércoles   : Ensalada de quinua
 Jueves      : Sopa de lentejas
 Viernes     : Ensalada de quinua
 Sábado      : Sopa de lentejas
 Domingo     : Ensalada de quinua

--------------------------------------------------------------------
 [5] REPORTE DE INSUMOS FALTANTES PARA PLATILLOS COMPATIBLES
--------------------------------------------------------------------
 -> Arroz chaufa de verduras (25 min): Faltan [arroz, sillao]
```

---

## 3. Persistencia de Resultados en `data/resultados.json`

Fragmento del archivo JSON generado automáticamente tras la ejecución:

```json
{
  "usuario": {
    "nombre": "Gabriel",
    "dieta": "vegetariano",
    "tiempoMax": 30,
    "despensa": [
      "pasta",
      "tomate",
      "queso",
      "huevo",
      "papa",
      "cebolla",
      "espinaca",
      "albahaca"
    ]
  },
  "estado_coherencia": true,
  "platillos_recomendados": [
    {
      "id": "pasta_napolitana",
      "nombre": "Pasta a la napolitana",
      "tipo": "vegetariano",
      "sinGluten": false,
      "tiempo": 20
    },
    {
      "id": "tortilla_verduras",
      "nombre": "Tortilla de verduras",
      "tipo": "vegetariano",
      "sinGluten": true,
      "tiempo": 20
    },
    {
      "id": "tallarines_verdes",
      "nombre": "Tallarines verdes",
      "tipo": "vegetariano",
      "sinGluten": false,
      "tiempo": 30
    }
  ],
  "menu_semanal": [
    { "dia": "Lunes", "platillo": "Pasta a la napolitana" },
    { "dia": "Martes", "platillo": "Tortilla de verduras" },
    { "dia": "Miércoles", "platillo": "Tallarines verdes" },
    { "dia": "Jueves", "platillo": "Pasta a la napolitana" },
    { "dia": "Viernes", "platillo": "Tortilla de verduras" },
    { "dia": "Sábado", "platillo": "Tallarines verdes" },
    { "dia": "Domingo", "platillo": "Pasta a la napolitana" }
  ]
}
```

---

## 4. Conclusión de la Prueba de Integración
* Se comprobó la comunicación fluida entre el integrador en Python y la lógica de Scala y Prolog.
* La condición de coherencia `estado_coherencia: true` certifica que ambos motores de razonamiento producen resultados idénticos, confirmando la fiabilidad del sistema.

