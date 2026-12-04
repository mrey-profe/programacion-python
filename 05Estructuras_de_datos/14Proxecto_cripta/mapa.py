"""Sesión 4 — O mapa da cripta (listas bidimensionais).

O mapa é unha lista de filas; cada fila é unha lista de símbolos.
mapa[f][c] é a casa da fila f e a columna c.
As posicións gárdanse como listas de dous elementos: [fila, columna].
Os símbolos son regras fixas do xogo: "." chan, "#" muro, "$" tesouro,
"E" inimigo, "A" arqueiro, "S" saída, "@" xogador.
"""

import random


def crear_mapa(filas, columnas):
    """Mapa de filas x columnas cheo de chan (".")."""
    # Escribe aquí o teu código
    pass


def mostrar_mapa(mapa):
    """Mostra o mapa sen corchetes nin comiñas, cun espazo entre casas."""
    # Escribe aquí o teu código
    pass


def colocar_aleatorio(mapa, simbolo, cantidade):
    """Pon o símbolo en `cantidade` casas de chan (".") escollidas ao chou."""
    # Escribe aquí o teu código
    pass


def contar(mapa, simbolo):
    """Cantas veces aparece o símbolo no mapa."""
    # Escribe aquí o teu código
    pass


def buscar(mapa, simbolo):
    """Posición [f, c] da primeira aparición do símbolo, ou None."""
    # Escribe aquí o teu código
    pass


def destino(posicion, direccion):
    """Posición á que se chega movéndose desde posicion.

    direccion: "w" arriba, "s" abaixo, "a" esquerda, "d" dereita.
    Non comproba se a posición está dentro do mapa.
    """
    # Escribe aquí o teu código
    pass


def e_valida(mapa, posicion):
    """True se a posición está dentro do mapa e non é un muro."""
    # Escribe aquí o teu código
    pass


def contar_por_columna(mapa, simbolo):
    """Lista con cantas veces aparece o símbolo en cada columna."""
    # Escribe aquí o teu código
    pass


def arqueiro_ve(mapa, arqueiro, xogador):
    """True se están na mesma fila ou columna e non hai muros entre eles."""
    # Escribe aquí o teu código
    pass


# ----------------------------- EXTRA -----------------------------

def mostrar_con_neboa(mapa, posicion):
    """Mostra só as casas a distancia 1 do xogador (tamén en diagonal).

    O resto aparece como "?".
    """
    # Escribe aquí o teu código
    pass


def en_diagonal(a, b):
    """True se as posicións a e b están na mesma diagonal."""
    # Escribe aquí o teu código
    pass
