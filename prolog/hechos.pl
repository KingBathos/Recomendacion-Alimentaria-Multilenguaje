% ===================== hechos.pl =====================
% ---- Catálogo de platillos (20 Recetas) ----
platillo(pasta_napolitana).
platillo(ensalada_quinua).
platillo(chaufa_verduras).
platillo(tortilla_verduras).
platillo(lomo_saltado).
platillo(aji_de_gallina).
platillo(sopa_lentejas).
platillo(tallarines_verdes).
platillo(arroz_con_pollo).
platillo(ceviche_pescado).
platillo(crema_de_zapallo).
platillo(salteado_de_champinones).
platillo(guiso_de_garbanzos).
platillo(pescado_a_la_plancha).
platillo(pastel_de_papa).
platillo(ensalada_de_palta_y_tomate).
platillo(pollo_al_horno_con_papas).
platillo(quinua_con_verduras).
platillo(estofado_de_carne).
platillo(tortilla_de_espinaca).

% tipo(Platillo, Tipo): vegano | vegetariano | omnivoro
tipo(pasta_napolitana,            vegetariano).
tipo(ensalada_quinua,             vegano).
tipo(chaufa_verduras,             vegano).
tipo(tortilla_verduras,           vegetariano).
tipo(lomo_saltado,                omnivoro).
tipo(aji_de_gallina,              omnivoro).
tipo(sopa_lentejas,               vegano).
tipo(tallarines_verdes,           vegetariano).
tipo(arroz_con_pollo,             omnivoro).
tipo(ceviche_pescado,             omnivoro).
tipo(crema_de_zapallo,            vegetariano).
tipo(salteado_de_champinones,     vegano).
tipo(guiso_de_garbanzos,          vegano).
tipo(pescado_a_la_plancha,        omnivoro).
tipo(pastel_de_papa,              vegetariano).
tipo(ensalada_de_palta_y_tomate,  vegano).
tipo(pollo_al_horno_con_papas,    omnivoro).
tipo(quinua_con_verduras,         vegano).
tipo(estofado_de_carne,           omnivoro).
tipo(tortilla_de_espinaca,        vegetariano).

% tiempo(Platillo, Minutos)
tiempo(pasta_napolitana,            20).
tiempo(ensalada_quinua,             15).
tiempo(chaufa_verduras,             25).
tiempo(tortilla_verduras,           20).
tiempo(lomo_saltado,                30).
tiempo(aji_de_gallina,              45).
tiempo(sopa_lentejas,               40).
tiempo(tallarines_verdes,           30).
tiempo(arroz_con_pollo,             40).
tiempo(ceviche_pescado,             15).
tiempo(crema_de_zapallo,            25).
tiempo(salteado_de_champinones,     15).
tiempo(guiso_de_garbanzos,          35).
tiempo(pescado_a_la_plancha,        20).
tiempo(pastel_de_papa,              45).
tiempo(ensalada_de_palta_y_tomate,  10).
tiempo(pollo_al_horno_con_papas,    45).
tiempo(quinua_con_verduras,         25).
tiempo(estofado_de_carne,           50).
tiempo(tortilla_de_espinaca,        15).

% sin_gluten(Platillo): platillos aptos para dieta sin gluten
sin_gluten(ensalada_quinua).
sin_gluten(tortilla_verduras).
sin_gluten(sopa_lentejas).
sin_gluten(ceviche_pescado).
sin_gluten(crema_de_zapallo).
sin_gluten(salteado_de_champinones).
sin_gluten(guiso_de_garbanzos).
sin_gluten(pescado_a_la_plancha).
sin_gluten(pastel_de_papa).
sin_gluten(ensalada_de_palta_y_tomate).
sin_gluten(pollo_al_horno_con_papas).
sin_gluten(quinua_con_verduras).
sin_gluten(estofado_de_carne).
sin_gluten(tortilla_de_espinaca).

% bajo_glucosa(Platillo): platillos con bajo indice glucemico y sin azucares simples
bajo_glucosa(ensalada_quinua).
bajo_glucosa(sopa_lentejas).
bajo_glucosa(ceviche_pescado).
bajo_glucosa(crema_de_zapallo).
bajo_glucosa(salteado_de_champinones).
bajo_glucosa(guiso_de_garbanzos).
bajo_glucosa(pescado_a_la_plancha).
bajo_glucosa(ensalada_de_palta_y_tomate).
bajo_glucosa(quinua_con_verduras).
bajo_glucosa(tortilla_de_espinaca).

% ingrediente_req(Platillo, Ingrediente)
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

ingrediente_req(aji_de_gallina, pollo).
ingrediente_req(aji_de_gallina, pan).
ingrediente_req(aji_de_gallina, aji_amarillo).
ingrediente_req(aji_de_gallina, leche).

ingrediente_req(sopa_lentejas, lentejas).
ingrediente_req(sopa_lentejas, zanahoria).
ingrediente_req(sopa_lentejas, cebolla).

ingrediente_req(tallarines_verdes, pasta).
ingrediente_req(tallarines_verdes, espinaca).
ingrediente_req(tallarines_verdes, queso).
ingrediente_req(tallarines_verdes, albahaca).

ingrediente_req(arroz_con_pollo, arroz).
ingrediente_req(arroz_con_pollo, pollo).
ingrediente_req(arroz_con_pollo, arveja).
ingrediente_req(arroz_con_pollo, zanahoria).

ingrediente_req(ceviche_pescado, pescado).
ingrediente_req(ceviche_pescado, limon).
ingrediente_req(ceviche_pescado, cebolla).
ingrediente_req(ceviche_pescado, aji_amarillo).

ingrediente_req(crema_de_zapallo, zapallo).
ingrediente_req(crema_de_zapallo, leche).
ingrediente_req(crema_de_zapallo, queso).
ingrediente_req(crema_de_zapallo, cebolla).

ingrediente_req(salteado_de_champinones, champiñones).
ingrediente_req(salteado_de_champinones, cebolla).
ingrediente_req(salteado_de_champinones, tomate).
ingrediente_req(salteado_de_champinones, aceite).

ingrediente_req(guiso_de_garbanzos, garbanzos).
ingrediente_req(guiso_de_garbanzos, espinaca).
ingrediente_req(guiso_de_garbanzos, tomate).
ingrediente_req(guiso_de_garbanzos, zanahoria).

ingrediente_req(pescado_a_la_plancha, pescado).
ingrediente_req(pescado_a_la_plancha, limon).
ingrediente_req(pescado_a_la_plancha, ajo).
ingrediente_req(pescado_a_la_plancha, aceite).

ingrediente_req(pastel_de_papa, papa).
ingrediente_req(pastel_de_papa, queso).
ingrediente_req(pastel_de_papa, leche).
ingrediente_req(pastel_de_papa, huevo).

ingrediente_req(ensalada_de_palta_y_tomate, palta).
ingrediente_req(ensalada_de_palta_y_tomate, tomate).
ingrediente_req(ensalada_de_palta_y_tomate, cebolla).
ingrediente_req(ensalada_de_palta_y_tomate, limon).

ingrediente_req(pollo_al_horno_con_papas, pollo).
ingrediente_req(pollo_al_horno_con_papas, papa).
ingrediente_req(pollo_al_horno_con_papas, oregano).
ingrediente_req(pollo_al_horno_con_papas, ajo).

ingrediente_req(quinua_con_verduras, quinua).
ingrediente_req(quinua_con_verduras, brocoli).
ingrediente_req(quinua_con_verduras, zanahoria).
ingrediente_req(quinua_con_verduras, choclo).

ingrediente_req(estofado_de_carne, carne).
ingrediente_req(estofado_de_carne, papa).
ingrediente_req(estofado_de_carne, zanahoria).
ingrediente_req(estofado_de_carne, arveja).

ingrediente_req(tortilla_de_espinaca, espinaca).
ingrediente_req(tortilla_de_espinaca, huevo).
ingrediente_req(tortilla_de_espinaca, cebolla).
ingrediente_req(tortilla_de_espinaca, queso).

% ---- Perfiles de usuarios de prueba ----
usuario(gabriel).
usuario(maria).
usuario(carla).
usuario(pedro).

dieta(gabriel, vegetariano).
dieta(maria,   vegano).
dieta(carla,   sin_gluten).
dieta(pedro,   omnivoro).

tiempo_disponible(gabriel, 30).
tiempo_disponible(maria,   45).
tiempo_disponible(carla,   40).
tiempo_disponible(pedro,   35).

% tiene(Usuario, Ingrediente): despensa
tiene(gabriel, pasta).    tiene(gabriel, tomate).   tiene(gabriel, queso).
tiene(gabriel, huevo).    tiene(gabriel, papa).     tiene(gabriel, cebolla).
tiene(gabriel, espinaca). tiene(gabriel, albahaca).

tiene(maria, quinua).     tiene(maria, tomate).     tiene(maria, palta).
tiene(maria, limon).      tiene(maria, lentejas).   tiene(maria, zanahoria).
tiene(maria, cebolla).

tiene(carla, huevo).      tiene(carla, papa).       tiene(carla, cebolla).
tiene(carla, lentejas).   tiene(carla, zanahoria).

tiene(pedro, carne).      tiene(pedro, cebolla).    tiene(pedro, tomate).
tiene(pedro, papa).       tiene(pedro, arroz).      tiene(pedro, zanahoria).
tiene(pedro, huevo).
