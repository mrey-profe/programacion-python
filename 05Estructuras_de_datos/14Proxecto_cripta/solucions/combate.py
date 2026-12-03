"""Sesión 2 — Combate.

Os inimigos gárdanse en tres listas paralelas: a posición i de cada lista
corresponde ao mesmo inimigo.

    nomes  = ["rata", "esqueleto", "morcego"]
    vida   = [10,     25,          8]
    ataque = [3,      7,           2]
"""


def mostrar_inimigos(nomes, vida):
    """Mostra cada inimigo coa súa posición e a súa vida."""
    for i in range(len(nomes)):
        if vida[i] > 0:
            print(f"{i}. {nomes[i]} ({vida[i]} PV)")
        else:
            print(f"{i}. {nomes[i]} [derrotado]")


def vida_total(vida):
    """Suma da vida de todos os inimigos."""
    total = 0
    for v in vida:
        total += v
    return total


def inimigos_vivos(vida):
    """Cantos inimigos teñen a vida maior que 0."""
    vivos = 0
    for v in vida:
        if v > 0:
            vivos += 1
    return vivos


def mais_forte(ataque):
    """Posición do inimigo con máis ataque (-1 se a lista está baleira)."""
    if len(ataque) == 0:
        return -1
    pos_maximo = 0
    for i in range(1, len(ataque)):
        if ataque[i] > ataque[pos_maximo]:
            pos_maximo = i
    return pos_maximo


def atacar(vida, i, dano):
    """Resta dano á vida do inimigo i. A vida nunca baixa de 0."""
    vida[i] = vida[i] - dano
    if vida[i] < 0:
        vida[i] = 0


def feitizo_area(vida, dano):
    """Resta dano a TODOS os inimigos."""
    for i in range(len(vida)):
        atacar(vida, i, dano)


def dano_recibido(vida, ataque):
    """Suma do ataque dos inimigos que seguen vivos."""
    total = 0
    for i in range(len(vida)):
        if vida[i] > 0:
            total += ataque[i]
    return total


def ultimas_entradas(rexistro, n):
    """Lista coas n últimas entradas do rexistro (n >= 1)."""
    return rexistro[-n:]


# ----------------------------- EXTRA -----------------------------

def mais_debil(vida):
    """Posición do inimigo VIVO con menos vida (-1 se non queda ningún)."""
    pos_minimo = -1
    for i in range(len(vida)):
        if vida[i] > 0:
            if pos_minimo == -1 or vida[i] < vida[pos_minimo]:
                pos_minimo = i
    return pos_minimo


def rotar_quendas(quendas):
    """Nova lista: o primeiro pasa ao final."""
    return quendas[1:] + quendas[:1]


def eliminar_derrotados(nomes, vida, ataque):
    """EXTRA (avanzado): elimina das tres listas os inimigos con vida 0."""
    i = 0
    while i < len(vida):
        if vida[i] == 0:
            del nomes[i]
            del vida[i]
            del ataque[i]
        else:
            i += 1
