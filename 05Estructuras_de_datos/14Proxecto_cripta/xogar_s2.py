"""Sesión 2 — Combate por quendas.

NON fai falta modificar este ficheiro: usa as túas funcións de
inventario.py e combate.py. Execútao para xogar.
"""

import random

from inventario import contar_pocions, usar_pocion
from combate import *
from utilidades import pedir_enteiro


def loita(nomes, vida, ataque, inventario, vida_xogador):
    """Loita contra os inimigos. Devolve a vida que lle queda ao xogador."""
    rexistro = []
    feitizos = 2
    dano_feitizo = 6

    while vida_xogador > 0 and inimigos_vivos(vida) > 0:
        print("\n--- Inimigos ---")
        mostrar_inimigos(nomes, vida)
        print(f"Tes {vida_xogador} PV, {contar_pocions(inventario)} pocións "
              f"e {feitizos} feitizos.")
        print("1. Atacar  2. Feitizo de área  3. Beber poción")
        opcion = pedir_enteiro("Que fas? ", 1, 3)

        if opcion == 1:
            obxectivo = pedir_enteiro("A quen? ", 0, len(nomes) - 1)
            dano = random.randint(6, 12)
            atacar(vida, obxectivo, dano)
            rexistro.append(f"Golpeas a {nomes[obxectivo]}: -{dano}")
        elif opcion == 2 and feitizos > 0:
            feitizo_area(vida, dano_feitizo)
            feitizos -= 1
            rexistro.append(f"Feitizo de área: -{dano_feitizo} a todos")
        elif opcion == 3 and contar_pocions(inventario) > 0:
            vida_xogador = usar_pocion(inventario, vida_xogador)
            rexistro.append("Bebes unha poción")
        else:
            rexistro.append("Dubidas... e perdes a quenda")

        dano = dano_recibido(vida, ataque)
        if dano > 0:
            vida_xogador -= dano
            rexistro.append(f"Os inimigos fante {dano} de dano")
        eliminar_derrotados(nomes, vida, ataque)

        print("\n--- Últimos sucesos ---")
        for entrada in ultimas_entradas(rexistro, 3):
            print(entrada)

    if vida_xogador > 0:
        print("\nGañaches o combate!")
    else:
        print("\nCaíches na cripta...")
    return vida_xogador


# Isto só se executa cando lanzas este ficheiro directamente.
if __name__ == "__main__":
    nomes = ["rata", "esqueleto", "morcego"]
    vida = [12, 25, 8]
    ataque = [3, 6, 2]
    inventario = ["espada", "poción", "poción"]
    loita(nomes, vida, ataque, inventario, 60)
