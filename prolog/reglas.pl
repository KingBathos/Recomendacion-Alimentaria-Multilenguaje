% ===================== reglas.pl =====================
:- consult(hechos).

% compatible(DietaUsuario, TipoPlatillo)
compatible(vegano,       vegano).
compatible(vegetariano,  vegano).
compatible(vegetariano,  vegetariano).
compatible(omnivoro,     vegano).
compatible(omnivoro,     vegetariano).
compatible(omnivoro,     omnivoro).

% El platillo respeta la restricción alimentaria del usuario
apto_dieta(U, P) :-
    dieta(U, sin_gluten),
    sin_gluten(P).
apto_dieta(U, P) :-
    dieta(U, bajo_en_glucosa),
    bajo_glucosa(P).
apto_dieta(U, P) :-
    dieta(U, D),
    D \== sin_gluten,
    D \== bajo_en_glucosa,
    tipo(P, T),
    compatible(D, T).

% El platillo se prepara dentro del tiempo disponible
cabe_en_tiempo(U, P) :-
    tiempo(P, T),
    tiempo_disponible(U, Max),
    T =< Max.

% Ingrediente que el platillo necesita y el usuario NO tiene
falta_ingrediente(U, P, I) :-
    ingrediente_req(P, I),
    \+ tiene(U, I).

% El usuario tiene todos los ingredientes del platillo
tiene_todo(U, P) :-
    \+ falta_ingrediente(U, P, _).

% REGLA PRINCIPAL DE RECOMENDACIÓN
recomendar(U, P) :-
    usuario(U),
    platillo(P),
    apto_dieta(U, P),
    cabe_en_tiempo(U, P),
    tiene_todo(U, P).

% Regla específica (ejemplo del enunciado): vegetariano con tomate,
% queso y pasta -> pasta a la napolitana
recomendar_directo(U, pasta_napolitana) :-
    dieta(U, vegetariano),
    tiene(U, tomate),
    tiene(U, queso),
    tiene(U, pasta).
