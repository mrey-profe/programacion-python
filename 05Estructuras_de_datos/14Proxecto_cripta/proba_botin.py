"""Executa este ficheiro para comprobar as túas funcións de botin.py."""

import botin
from botin import *
from utilidades import proba, executar, resumo, comprobar_sen_globais


def probas_gardar_copia():
    inventario = ["espada", "poción"]
    copia = gardar_copia(inventario)
    proba("a copia ten o mesmo contido", copia, ["espada", "poción"])
    inventario.remove("poción")
    proba("se cambia o inventario, a copia NON cambia", copia, ["espada", "poción"])


def probas_obxectos_novos():
    inv = ["espada", "corda"]
    proba("só os que non tes", obxectos_novos(inv, ["corda", "chave", "facho"]), ["chave", "facho"])
    proba("sen repetidos", obxectos_novos(inv, ["óso", "óso", "corda", "óso"]), ["óso"])
    proba("o inventario non cambia", inv, ["espada", "corda"])


def probas_receitas():
    inv = ["corda", "pedra", "espada"]
    proba("que_falta: falta o ferro", que_falta(["corda", "ferro"], inv), ["ferro"])
    proba("que_falta: non falta nada", que_falta(["pedra", "corda"], inv), [])
    proba("pode_fabricar: si", pode_fabricar(["pedra", "corda"], inv), True)
    proba("pode_fabricar: non", pode_fabricar(["corda", "ferro"], inv), False)


def probas_comprension():
    proba("nomes_longos", nomes_longos(["pa", "lanterna", "corda", "espada"], 5), ["lanterna", "espada"])
    proba("nomes_vivos", nomes_vivos(["rata", "zombi", "araña"], [0, 4, 9]), ["zombi", "araña"])
    vidas = xerar_vidas(50, 3, 7)
    proba("xerar_vidas: cantidade", len(vidas), 50)
    proba("xerar_vidas: entre os límites", min(vidas) >= 3 and max(vidas) <= 7, True)
    proba("danos_criticos", danos_criticos([4, 0, 7]), [8, 0, 14])
    proba("experiencia_niveis", experiencia_niveis(5), [100, 200, 400, 800, 1600])
    proba("divisores de 12", divisores(12), [1, 2, 3, 4, 6, 12])
    proba("divisores de 7", divisores(7), [1, 7])


def probas_extra():
    proba("EXTRA que_falta_comprension", que_falta_comprension(["corda", "ferro"], ["corda"]), ["ferro"])
    proba("EXTRA sen_negativos", sen_negativos([3, -2, 0, -7, 5]), [3, 0, 0, 0, 5])


executar(probas_gardar_copia)
executar(probas_obxectos_novos)
executar(probas_receitas)
executar(probas_comprension)
executar(probas_extra)
comprobar_sen_globais(botin)
resumo()
