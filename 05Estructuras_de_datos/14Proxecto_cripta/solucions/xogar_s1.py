"""Sesión 1 — Menú para probar o inventario."""

from inventario import *
from utilidades import pedir_enteiro

CAPACIDADE = 8

inventario = cargar_inventario(CAPACIDADE)
vida = 50
opcion = -1

while opcion != 0:
    print(f"\nVida: {vida}")
    mostrar_inventario(inventario, CAPACIDADE)
    print("1. Coller obxecto  2. Tirar obxecto  3. Equipar  4. Usar poción  0. Saír")
    opcion = pedir_enteiro("Opción: ", 0, 4)
    match opcion:
        case 1:
            obxecto = input("Que colles? ")
            if not engadir_obxecto(inventario, obxecto, CAPACIDADE):
                print("Non che cabe.")
        case 2:
            obxecto = input("Que tiras? ")
            if not tirar_obxecto(inventario, obxecto):
                print("Non tes ese obxecto.")
        case 3:
            obxecto = input("Que equipas? ")
            if equipar(inventario, obxecto):
                print(f"Equipaches: {obxecto}")
            else:
                print("Non tes ese obxecto.")
        case 4:
            if contar_pocions(inventario) == 0:
                print("Non tes pocións.")
            else:
                vida = usar_pocion(inventario, vida)
                print(f"Glup! Quédanche {contar_pocions(inventario)} pocións.")
        case 0:
            print("Ata outra!")
