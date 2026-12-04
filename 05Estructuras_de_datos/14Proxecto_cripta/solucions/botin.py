"""Sesión 3 — Botín, receitas e comprensión de listas."""

import random


# ------------------- PARTE A: copias e listas novas -------------------

def gardar_copia(inventario):
    """Devolve unha COPIA do inventario (non outra referencia á mesma lista)."""
    return inventario[:]


def obxectos_novos(inventario, cofre):
    """Lista cos obxectos do cofre que non están no inventario, sen repetir."""
    novos = []
    for obxecto in cofre:
        if obxecto not in inventario and obxecto not in novos:
            novos.append(obxecto)
    return novos


def que_falta(receita, inventario):
    """Lista cos ingredientes da receita que non están no inventario."""
    faltan = []
    for ingrediente in receita:
        if ingrediente not in inventario:
            faltan.append(ingrediente)
    return faltan


def pode_fabricar(receita, inventario):
    """True se no inventario están todos os ingredientes da receita."""
    return len(que_falta(receita, inventario)) == 0


# ----------------- PARTE B: comprensión de listas -----------------

def nomes_longos(inventario, n):
    """Obxectos con máis de n letras."""
    return [obxecto for obxecto in inventario if len(obxecto) > n]


def nomes_vivos(nomes, vida):
    """Nomes dos inimigos con vida maior que 0."""
    return [nomes[i] for i in range(len(nomes)) if vida[i] > 0]


def xerar_vidas(n, minimo, maximo):
    """Lista de n números aleatorios entre minimo e maximo."""
    return [random.randint(minimo, maximo) for _ in range(n)]


def danos_criticos(danos):
    """Nova lista co dobre de cada dano."""
    return [dano * 2 for dano in danos]


def experiencia_niveis(n):
    """Experiencia necesaria para os n primeiros niveis: 100, 200, 400, 800..."""
    return [100 * 2 ** i for i in range(n)]


def divisores(numero):
    """Divisores de numero, de menor a maior."""
    return [d for d in range(1, numero + 1) if numero % d == 0]


# ----------------------------- EXTRA -----------------------------

def que_falta_comprension(receita, inventario):
    """O mesmo que que_falta, nunha liña."""
    return [ingrediente for ingrediente in receita if ingrediente not in inventario]


def sen_negativos(numeros):
    """Nova lista cambiando os negativos por 0."""
    return [n if n > 0 else 0 for n in numeros]
