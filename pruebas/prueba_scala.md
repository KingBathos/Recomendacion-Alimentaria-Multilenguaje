# Evidencia de Pruebas: Módulo Scala

**Componente:** `scala/src/main/scala/app/Main.scala`  
**Paradigma:** Funcional y Orientado a Objetos  
**Objetivo:** Verificar el filtrado funcional de platillos mediante colecciones inmutables, *pattern matching* y la generación algorítmica del menú semanal.

---

## 1. Configuración del Caso de Prueba
* **Usuario:** Gabriel
* **Dieta:** Vegetariano
* **Tiempo disponible:** 30 minutos
* **Despensa:** `pasta`, `tomate`, `queso`, `huevo`, `papa`, `cebolla`, `espinaca`, `albahaca`

---

## 2. Salida de Ejecución

```text
============================================================
 Sistema Experto de Menu Semanal - Avance 1
============================================================
Usuario: Gabriel
Dieta: vegetariano
Tiempo maximo por comida: 30 min
Ingredientes disponibles: pasta, tomate, queso, huevo, papa, cebolla, espinaca, albahaca

[1] PLATILLOS RECOMENDADOS:
 -> Pasta a la napolitana      (20 min)
 -> Tortilla de verduras       (20 min)
 -> Tallarines verdes          (30 min)

[2] MENU SEMANAL:
 Lunes      : Pasta a la napolitana
 Martes     : Tortilla de verduras
 Miércoles  : Tallarines verdes
 Jueves     : Pasta a la napolitana
 Viernes    : Tortilla de verduras
 Sábado     : Tallarines verdes
 Domingo    : Pasta a la napolitana

[3] PLATILLOS COMPATIBLES QUE NO SE PUEDEN PREPARAR (ingredientes faltantes):
 -> Ensalada de quinua: faltan quinua, palta, limon
 -> Arroz chaufa de verduras: faltan arroz, zanahoria, sillao

============================================================
```

---

## 3. Análisis de Resultados
1. **Filtrado por dieta:** Se descartaron correctamente las opciones omnívoras (*Lomo saltado*, *Ají de gallina*, *Arroz con pollo*) debido a la regla funcional `compatible("vegetariano", "omnivoro") => false`.
2. **Filtrado por tiempo:** La *Sopa de lentejas* (40 min) fue excluida por superar el margen máximo de 30 minutos.
3. **Validación de ingredientes:** Se identificó que la *Ensalada de quinua* y el *Arroz chaufa de verduras* son compatibles por dieta y tiempo, pero no pueden prepararse por falta de insumos específicos en la despensa.
4. **Distribución del menú:** La rotación cíclica asignó secuencialmente los 3 platillos recomendados a lo largo de los 7 días de la semana sin efectos secundarios.

