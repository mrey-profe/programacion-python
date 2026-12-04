"""A CRIPTA — o xogo completo.

NON fai falta modificar este ficheiro: xunta todo o que fixeches nas
catro sesións. Execútao para xogar.

Obxectivo: recoller polo menos 3 tesouros ($) e saír pola porta (S).
Coidado cos inimigos (E) e co arqueiro (A), que dispara se estás na súa
fila ou na súa columna e non hai muros polo medio.
"""

import random

from inventario import mostrar_inventario, usar_pocion, contar_pocions
from botin import xerar_vidas
from mapa import *
from xogar_s2 import loita
from xogar_s3 import abrir_cofre, porta_divisores


def preparar_mapa(filas, columnas):
    """Crea un mapa novo con muros, tesouros, inimigos, saída e xogador."""
    mapa = crear_mapa(filas, columnas)
    colocar_aleatorio(mapa, "#", 18)
    colocar_aleatorio(mapa, "$", 5)
    colocar_aleatorio(mapa, "E", 4)
    colocar_aleatorio(mapa, "A", 1)
    colocar_aleatorio(mapa, "S", 1)
    colocar_aleatorio(mapa, "@", 1)
    return mapa


def encontro(inventario, vida_xogador, nomes_posibles):
    """Xera un grupo de 1 a 3 inimigos e loita contra eles."""
    n = random.randint(1, 3)
    nomes = [random.choice(nomes_posibles) for _ in range(n)]
    vida = xerar_vidas(n, 6, 18)
    ataque = xerar_vidas(n, 1, 4)
    return loita(nomes, vida, ataque, inventario, vida_xogador)


# ----------------------- PROGRAMA PRINCIPAL -----------------------

FILAS = 8
COLUMNAS = 12
CAPACIDADE = 8
MINIMO_TESOUROS = 3
DANO_FRECHA = 8
NOMES_INIMIGOS = ["rata", "esqueleto", "morcego", "araña", "zombi"]
OBXECTOS_COFRE = ["corda", "chave", "poción", "pedra", "facho", "óso", "ferro"]

mapa = preparar_mapa(FILAS, COLUMNAS)
posicion = buscar(mapa, "@")
inventario = ["espada", "poción", "poción"]
vida = 100
tesouros = 0
xogando = True

while xogando:
    print()
    mostrar_mapa(mapa)
    print(f"Vida: {vida}   Tesouros: {tesouros}/{MINIMO_TESOUROS}   "
          f"Pocións: {contar_pocions(inventario)}")
    print(f"Radar de tesouros por columna: {contar_por_columna(mapa, '$')}")
    orde = input("w/a/s/d mover, i inventario, p poción, q saír: ")

    if orde == "q":
        xogando = False
    elif orde == "i":
        mostrar_inventario(inventario, CAPACIDADE)
    elif orde == "p":
        vida = usar_pocion(inventario, vida)
    elif orde in ["w", "a", "s", "d"]:
        novo = destino(posicion, orde)
        if not e_valida(mapa, novo):
            print("Por aí non se pode pasar.")
        else:
            casa = mapa[novo[0]][novo[1]]
            if casa == "$":
                tesouros += 1
                print("Atopaches un tesouro! Hai un cofre ao lado...")
                abrir_cofre(inventario, CAPACIDADE, OBXECTOS_COFRE)
            elif casa == "E" or casa == "A":
                vida = encontro(inventario, vida, NOMES_INIMIGOS)
            elif casa == "S":
                if tesouros < MINIMO_TESOUROS:
                    print(f"Necesitas {MINIMO_TESOUROS} tesouros para saír.")
                    novo = posicion
                elif porta_divisores():
                    print("\nESCAPACHES DA CRIPTA!")
                    xogando = False
                else:
                    novo = posicion
            mapa[posicion[0]][posicion[1]] = "."
            mapa[novo[0]][novo[1]] = "@"
            posicion = novo

    arqueiro = buscar(mapa, "A")
    if xogando and arqueiro is not None and arqueiro_ve(mapa, arqueiro, posicion):
        vida -= DANO_FRECHA
        print(f"Zas! O arqueiro acértache cunha frecha: -{DANO_FRECHA}")

    if vida <= 0:
        print("\nA cripta gañou esta vez...")
        xogando = False
