"""Sesión 1 — O inventario.

As funcións só usan os seus parámetros: nada de variables globais.
"""


def mostrar_inventario(inventario, capacidade):
    """Mostra o inventario sen corchetes nin comiñas."""
    if len(inventario) == 0:
        print("O inventario está baleiro.")
    else:
        print(f"Inventario ({len(inventario)}/{capacidade}): ", end="")
        for i in range(len(inventario)):
            if i < len(inventario) - 1:
                print(inventario[i], end=", ")
            else:
                print(inventario[i])


def engadir_obxecto(inventario, obxecto, capacidade):
    """Engade o obxecto ao final se hai sitio. Devolve True se o engadiu."""
    if len(inventario) >= capacidade:
        return False
    inventario.append(obxecto)
    return True


def tirar_obxecto(inventario, obxecto):
    """Elimina a primeira aparición do obxecto. Devolve True se estaba."""
    if obxecto not in inventario:
        return False
    inventario.remove(obxecto)
    return True
    # Alternativa capturando o erro de remove:
    # try:
    #     inventario.remove(obxecto)
    #     return True
    # except ValueError:
    #     return False


def posicion(inventario, obxecto):
    """Devolve a posición do obxecto ou -1 se non está. Usa index."""
    if obxecto in inventario:
        return inventario.index(obxecto)
    return -1


def posicion_percorrendo(inventario, obxecto):
    """O mesmo que posicion, percorrendo a lista (sen index nin in)."""
    i = 0
    while i < len(inventario) and inventario[i] != obxecto:
        i += 1
    if i == len(inventario):
        return -1
    return i


def contar_pocions(inventario):
    """Devolve cantas pocións hai. Usa count."""
    return inventario.count("poción")


def contar_pocions_percorrendo(inventario):
    """O mesmo que contar_pocions, percorrendo a lista (sen count)."""
    pocions = 0
    for obxecto in inventario:
        if obxecto == "poción":
            pocions += 1
    return pocions


def equipar(inventario, obxecto):
    """Move o obxecto á primeira posición. Devolve True se estaba."""
    if obxecto not in inventario:
        return False
    inventario.remove(obxecto)
    inventario.insert(0, obxecto)
    return True


def usar_pocion(inventario, vida):
    """Gasta unha poción e devolve a vida máis 20 (máximo 100)."""
    if "poción" not in inventario:
        return vida
    inventario.remove("poción")
    vida = vida + 20
    if vida > 100:
        vida = 100
    return vida


def cargar_inventario(capacidade):
    """Pide obxectos ata que se prema Intro sen escribir nada ou se encha."""
    inventario = []
    obxecto = input("Obxecto (Intro para rematar): ")
    while obxecto != "":
        if engadir_obxecto(inventario, obxecto, capacidade):
            obxecto = input("Obxecto (Intro para rematar): ")
        else:
            print("O inventario está cheo.")
            obxecto = ""
    return inventario


# ----------------------------- EXTRA -----------------------------

def obxecto_mais_longo(inventario):
    """Devolve o obxecto co nome máis longo ("" se está baleiro)."""
    mais_longo = ""
    for obxecto in inventario:
        if len(obxecto) > len(mais_longo):
            mais_longo = obxecto
    return mais_longo


def ultimos_collidos(inventario, n):
    """Devolve unha lista cos n últimos obxectos, do máis novo ao máis vello."""
    return inventario[::-1][:n]
