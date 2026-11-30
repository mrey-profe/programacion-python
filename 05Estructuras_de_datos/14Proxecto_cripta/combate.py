"""Sesión 2 — Combate.

Os inimigos gárdanse en tres listas paralelas: a posición i de cada lista
corresponde ao mesmo inimigo.

    nomes  = ["rata", "esqueleto", "morcego"]
    vida   = [10,     25,          8]
    ataque = [3,      7,           2]
"""


def mostrar_inimigos(nomes, vida):
    """Mostra cada inimigo coa súa posición e a súa vida."""
    # Escribe aquí o teu código
    pass


def vida_total(vida):
    """Suma da vida de todos os inimigos."""
    # Escribe aquí o teu código
    pass


def inimigos_vivos(vida):
    """Cantos inimigos teñen a vida maior que 0."""
    # Escribe aquí o teu código
    pass


def mais_forte(ataque):
    """Posición do inimigo con máis ataque (-1 se a lista está baleira)."""
    # Escribe aquí o teu código
    pass


def atacar(vida, i, dano):
    """Resta dano á vida do inimigo i. A vida nunca baixa de 0."""
    # Escribe aquí o teu código
    pass


def feitizo_area(vida, dano):
    """Resta dano a TODOS os inimigos."""
    # Escribe aquí o teu código
    pass


def dano_recibido(vida, ataque):
    """Suma do ataque dos inimigos que seguen vivos."""
    # Escribe aquí o teu código
    pass


def ultimas_entradas(rexistro, n):
    """Lista coas n últimas entradas do rexistro (n >= 1)."""
    # Escribe aquí o teu código
    pass


# ----------------------------- EXTRA -----------------------------

def mais_debil(vida):
    """Posición do inimigo VIVO con menos vida (-1 se non queda ningún)."""
    # Escribe aquí o teu código
    pass


def rotar_quendas(quendas):
    """Nova lista: o primeiro pasa ao final."""
    # Escribe aquí o teu código
    pass


def eliminar_derrotados(nomes, vida, ataque):
    """EXTRA (avanzado): elimina das tres listas os inimigos con vida 0."""
    # Escribe aquí o teu código
    pass
