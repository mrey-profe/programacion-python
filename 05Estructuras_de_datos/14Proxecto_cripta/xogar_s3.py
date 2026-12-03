"""Sesión 3 — O cofre, a forxa e a porta dos divisores.

NON fai falta modificar este ficheiro: usa as túas funcións de
inventario.py e botin.py. Execútao para xogar.
"""

import random

from inventario import engadir_obxecto, mostrar_inventario
from botin import *

CAPACIDADE = 8
OBXECTOS_COFRE = ["corda", "chave", "poción", "pedra", "facho", "óso", "ferro"]

# As receitas son unha lista de listas: cada receita ten un número distinto
# de ingredientes. Isto é unha lista bidimensional (verémolas na sesión 4).
NOMES_RECEITAS = ["arpón", "lanterna", "escudo"]
RECEITAS = [
    ["corda", "ferro"],
    ["facho", "pedra"],
    ["ferro", "óso", "pedra"],
]


def abrir_cofre(inventario, capacidade, posibles):
    """Abre un cofre con 4 obxectos aleatorios de `posibles` e garda os novos."""
    cofre = [random.choice(posibles) for _ in range(4)]
    print(f"O cofre contén: {cofre}")
    for obxecto in obxectos_novos(inventario, cofre):
        if engadir_obxecto(inventario, obxecto, capacidade):
            print(f"  Collido: {obxecto}")
        else:
            print(f"  Non che cabe: {obxecto}")


def forxa(inventario, nomes_receitas, receitas):
    """Mostra que se pode fabricar e fabrica o primeiro que sexa posible."""
    for i in range(len(receitas)):
        if pode_fabricar(receitas[i], inventario):
            for ingrediente in receitas[i]:
                inventario.remove(ingrediente)
            inventario.append(nomes_receitas[i])
            print(f"  Fabricaches: {nomes_receitas[i]}")
            return
        print(f"  {nomes_receitas[i]}: fáltache {que_falta(receitas[i], inventario)}")


def porta_divisores():
    """A porta só se abre se escribes todos os divisores dun número, en orde."""
    numero = random.randint(6, 30)
    print(f"Na porta está gravado o número {numero}.")
    print("Escribe os seus divisores de menor a maior (Intro para rematar).")
    resposta = []
    texto = input("> ")
    while texto != "":
        if texto.isdigit():
            resposta.append(int(texto))
        texto = input("> ")
    if resposta == divisores(numero):
        print("A porta ábrese!")
        return True
    print(f"A porta non se move. Eran {divisores(numero)}.")
    return False


# Isto só se executa cando lanzas este ficheiro directamente.
if __name__ == "__main__":
    inventario = ["espada", "poción"]
    copia = gardar_copia(inventario)

    abrir_cofre(inventario, CAPACIDADE, OBXECTOS_COFRE)
    abrir_cofre(inventario, CAPACIDADE, OBXECTOS_COFRE)
    mostrar_inventario(inventario, CAPACIDADE)

    print("\nVas á forxa...")
    forxa(inventario, NOMES_RECEITAS, RECEITAS)
    mostrar_inventario(inventario, CAPACIDADE)

    print(f"\nPartida gardada ao principio: {copia}")
    print("(Se a copia cambiou, gardar_copia non está ben feita.)\n")

    porta_divisores()
