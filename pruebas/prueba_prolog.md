# Evidencia de Pruebas: Módulo Prolog

**Componentes:** `prolog/hechos.pl` y `prolog/reglas.pl`  
**Paradigma:** Lógico Declarativo  
**Objetivo:** Validar la exactitud del motor de inferencia, la unificación de términos lógicos y la deducción de recomendaciones e insumos faltantes.

---

## 1. Carga de Base de Conocimientos
En la consola de SWI-Prolog:
```prolog
?- [hechos, reglas].
true.
```

---

## 2. Consultas Lógicas de Recomendación

### Consulta 1: Platillos recomendados para Gabriel (Vegetariano, 30 min)
```prolog
?- recomendar(gabriel, P).
P = pasta_napolitana ;
P = tortilla_verduras ;
P = tallarines_verdes ;
false.
```
*Resultado:* Infiere exactamente los mismos tres platillos determinados por el módulo Scala.

---

### Consulta 2: Platillos recomendados para María (Vegano, 45 min)
```prolog
?- recomendar(maria, P).
P = ensalada_quinua ;
P = sopa_lentejas ;
false.
```
*Resultado:* Reconoce que los platillos vegetarianos u omnívoros no satisfacen la regla `compatible(vegano, vegano)`.

---

### Consulta 3: Platillos recomendados para Carla (Sin gluten, 40 min)
```prolog
?- recomendar(carla, P).
P = tortilla_verduras ;
P = sopa_lentejas ;
false.
```
*Resultado:* Evalúa con precisión el predicado unario `sin_gluten(P)`.

---

### Consulta 4: Verificación de hipótesis negativa
```prolog
?- recomendar(gabriel, lomo_saltado).
false.
```
*Resultado:* Se rechaza la hipótesis debido a que el *Lomo saltado* es omnívoro y Gabriel es vegetariano.

---

### Consulta 5: Deducción de ingredientes faltantes
```prolog
?- falta_ingrediente(gabriel, ensalada_quinua, I).
I = quinua ;
I = palta ;
I = limon.
```
*Resultado:* El motor identifica por negación por falla (`\+ tiene(gabriel, I)`) los 3 insumos exactos que impiden la preparación.

---

### Consulta 6: Agrupamiento formal con `findall/3`
```prolog
?- findall(P, recomendar(maria, P), Lista).
Lista = [ensalada_quinua, sopa_lentejas].
```
*Resultado:* Agrupa todas las soluciones lógicas en una lista de términos unificados.

