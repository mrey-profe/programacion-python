"""Executa este ficheiro para comprobar as túas funcións de combate.py."""

import combate
from combate import *
from utilidades import proba, executar, resumo, comprobar_sen_globais


def probas_vida_total():
    proba("suma da vida", vida_total([10, 0, 5]), 15)
    proba("lista baleira", vida_total([]), 0)


def probas_inimigos_vivos():
    proba("dous vivos", inimigos_vivos([10, 0, 5, 0]), 2)
    proba("ningún vivo", inimigos_vivos([0, 0]), 0)


def probas_mais_forte():
    proba("o máis forte está no medio", mais_forte([3, 9, 2]), 1)
    proba("o máis forte é o último", mais_forte([1, 2, 7]), 2)
    proba("empate: o primeiro", mais_forte([5, 5]), 0)
    proba("lista baleira", mais_forte([]), -1)


def probas_atacar():
    vida = [10, 20]
    atacar(vida, 1, 5)
    proba("resta o dano", vida, [10, 15])
    atacar(vida, 0, 30)
    proba("a vida non baixa de 0", vida, [0, 15])


def probas_feitizo_area():
    vida = [10, 3, 0, 8]
    feitizo_area(vida, 5)
    proba("resta a todos sen baixar de 0", vida, [5, 0, 0, 3])


def probas_dano_recibido():
    proba("só atacan os vivos", dano_recibido([10, 0, 5], [3, 9, 2]), 5)
    proba("todos derrotados", dano_recibido([0, 0], [3, 4]), 0)


def probas_ultimas_entradas():
    rexistro = ["a", "b", "c", "d", "e"]
    proba("as tres últimas", ultimas_entradas(rexistro, 3), ["c", "d", "e"])
    proba("se n é maior que a lista, todas", ultimas_entradas(["a"], 3), ["a"])
    proba("o rexistro non cambia", rexistro, ["a", "b", "c", "d", "e"])


def probas_eliminar_derrotados():
    nomes = ["rata", "esqueleto", "morcego", "araña"]
    vida = [0, 0, 8, 0]
    ataque = [3, 6, 2, 4]
    eliminar_derrotados(nomes, vida, ataque)
    proba("EXTRA eliminar_derrotados: nomes", nomes, ["morcego"])
    proba("EXTRA eliminar_derrotados: vida", vida, [8])
    proba("EXTRA eliminar_derrotados: ataque", ataque, [2])


def probas_extra():
    proba("EXTRA mais_debil", mais_debil([0, 7, 3, 0, 9]), 2)
    proba("EXTRA mais_debil sen vivos", mais_debil([0, 0]), -1)
    quendas = ["ti", "rata", "morcego"]
    proba("EXTRA rotar_quendas", rotar_quendas(quendas), ["rata", "morcego", "ti"])
    proba("EXTRA rotar_quendas non cambia a orixinal", quendas, ["ti", "rata", "morcego"])


executar(probas_vida_total)
executar(probas_inimigos_vivos)
executar(probas_mais_forte)
executar(probas_atacar)
executar(probas_feitizo_area)
executar(probas_dano_recibido)
executar(probas_ultimas_entradas)
executar(probas_extra)
executar(probas_eliminar_derrotados)
comprobar_sen_globais(combate)
resumo()
