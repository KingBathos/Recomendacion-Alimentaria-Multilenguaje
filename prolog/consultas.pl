% ===================== consultas.pl =====================
% Consultas de verificación del motor lógico (Sección 10.4)
% Ejecución: swipl -q -s prolog/consultas.pl

:- consult(reglas).
:- initialization(main, main).

mostrar_lista(Titulo, Lista) :-
    format('~w: ~w~n', [Titulo, Lista]).

main :-
    writeln('============================================================'),
    writeln(' Consultas de Verificacion - Motor Logico Prolog (NutriExpert)'),
    writeln('============================================================'),

    findall(P, recomendar(gabriel, P), RecGabriel),
    mostrar_lista('1. recomendar(gabriel, P)', RecGabriel),

    findall(P, recomendar(maria, P), RecMaria),
    mostrar_lista('2. recomendar(maria, P)', RecMaria),

    findall(P, recomendar(carla, P), RecCarla),
    mostrar_lista('3. recomendar(carla, P)', RecCarla),

    findall(P, recomendar(pedro, P), RecPedro),
    mostrar_lista('4. recomendar(pedro, P)', RecPedro),

    (   recomendar(gabriel, lomo_saltado)
    ->  writeln('5. recomendar(gabriel, lomo_saltado): true')
    ;   writeln('5. recomendar(gabriel, lomo_saltado): false')
    ),

    findall(I, falta_ingrediente(gabriel, ensalada_quinua, I), FaltantesQuinua),
    mostrar_lista('6. falta_ingrediente(gabriel, ensalada_quinua, I)', FaltantesQuinua),

    findall(P, recomendar(maria, P), ListaMaria),
    mostrar_lista('7. findall(P, recomendar(maria, P), Lista)', ListaMaria),

    writeln('============================================================'),
    halt(0).
