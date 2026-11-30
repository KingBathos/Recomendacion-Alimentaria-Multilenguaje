% ===================== recomendaciones.pl =====================
% Regla específica (ejemplo del enunciado): vegetariano con tomate,
% queso y pasta -> pasta a la napolitana
recomendar_directo(U, pasta_napolitana) :-
    dieta(U, vegetariano),
    tiene(U, tomate),
    tiene(U, queso),
    tiene(U, pasta).
