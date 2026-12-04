"""Executa este ficheiro para comprobar as túas funcións de mapa.py."""

import mapa
from mapa import *
from utilidades import proba, executar, resumo, comprobar_sen_globais


def mapa_exemplo():
    # Mapa de 4 filas e 5 columnas:
    #   . # $ . .
    #   . . . # $
    #   A . $ . .
    #   . . # . @
    return [
        [".", "#", "$", ".", "."],
        [".", ".", ".", "#", "$"],
        ["A", ".", "$", ".", "."],
        [".", ".", "#", ".", "@"],
    ]


def probas_crear_mapa():
    mapa = crear_mapa(3, 4)
    proba("3 filas", len(mapa), 3)
    proba("4 columnas", len(mapa[0]), 4)
    proba("todo é chan", mapa[2], [".", ".", ".", "."])
    mapa[0][0] = "#"
    proba("cambiar unha casa NON cambia as outras filas", mapa[1][0], ".")


def probas_colocar_aleatorio():
    mapa = crear_mapa(5, 5)
    colocar_aleatorio(mapa, "#", 7)
    proba("coloca exactamente 7 muros", contar(mapa, "#"), 7)


def probas_contar():
    proba("tesouros", contar(mapa_exemplo(), "$"), 3)
    proba("muros", contar(mapa_exemplo(), "#"), 3)
    proba("non hai saída", contar(mapa_exemplo(), "S"), 0)


def probas_buscar():
    proba("o xogador", buscar(mapa_exemplo(), "@"), [3, 4])
    proba("o arqueiro", buscar(mapa_exemplo(), "A"), [2, 0])
    proba("o primeiro tesouro", buscar(mapa_exemplo(), "$"), [0, 2])
    proba("algo que non está", buscar(mapa_exemplo(), "S"), None)


def probas_destino():
    proba("arriba", destino([2, 3], "w"), [1, 3])
    proba("abaixo", destino([2, 3], "s"), [3, 3])
    proba("esquerda", destino([2, 3], "a"), [2, 2])
    proba("dereita", destino([2, 3], "d"), [2, 4])


def probas_e_valida():
    mapa = mapa_exemplo()
    proba("casa libre", e_valida(mapa, [1, 1]), True)
    proba("muro", e_valida(mapa, [0, 1]), False)
    proba("fóra por arriba", e_valida(mapa, [-1, 2]), False)
    proba("fóra pola dereita", e_valida(mapa, [2, 5]), False)
    proba("fóra por abaixo", e_valida(mapa, [4, 0]), False)


def probas_contar_por_columna():
    proba("tesouros por columna", contar_por_columna(mapa_exemplo(), "$"), [0, 0, 2, 0, 1])
    proba("muros por columna", contar_por_columna(mapa_exemplo(), "#"), [0, 1, 1, 1, 0])


def probas_arqueiro_ve():
    mapa = mapa_exemplo()
    proba("mesma fila, sen muros", arqueiro_ve(mapa, [2, 0], [2, 4]), True)
    proba("mesma columna, sen muros", arqueiro_ve(mapa, [2, 0], [0, 0]), True)
    proba("mesma columna, cun muro", arqueiro_ve(mapa, [0, 3], [3, 3]), False)
    proba("mesma fila, cun muro", arqueiro_ve(mapa, [1, 0], [1, 4]), False)
    proba("nin fila nin columna", arqueiro_ve(mapa, [2, 0], [3, 4]), False)


def probas_extra():
    proba("EXTRA en_diagonal si", en_diagonal([0, 0], [3, 3]), True)
    proba("EXTRA en_diagonal (outra diagonal)", en_diagonal([0, 4], [2, 2]), True)
    proba("EXTRA en_diagonal non", en_diagonal([0, 0], [1, 3]), False)


executar(probas_crear_mapa)
executar(probas_colocar_aleatorio)
executar(probas_contar)
executar(probas_buscar)
executar(probas_destino)
executar(probas_e_valida)
executar(probas_contar_por_columna)
executar(probas_arqueiro_ve)
executar(probas_extra)
comprobar_sen_globais(mapa)
resumo()
