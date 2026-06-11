"""
  main.py - el punto de partida del menu
  alumna: Daniela Morán
"""
from rich import print
from typing import Set
from vendedores import crear_menu_vendedores, mostrar_encabezado, pedir_opcion
from util import pedir_confirmacion

menu_principal_opciones: Set[str] = {"0","1","2","3","4","5"}

def crear_menu_principal():
  while True:
    mostrar_encabezado("🚗  D'Gama — Sistema v1.0")

    # mostramos opciones del menu principal
    print("  1. Autos en stock")
    print("  2. Clientes")
    print("  3. Ventas")
    print("  4. Reservas")
    print("  5. Vendedores")
    print("  0. Salir")
    
    # el usuario elige una opción
    opcion_elegida = pedir_opcion(menu_principal_opciones)

    if opcion_elegida == "1": break
    elif opcion_elegida == "2": break
    elif opcion_elegida == "3": break
    elif opcion_elegida == "4": break
    elif opcion_elegida == "5": crear_menu_vendedores()
    elif opcion_elegida == "0":
      if pedir_confirmacion("  ¿Seguro que querés salir? (s/n): "):
        print("\n  Hasta luego. — Autos D'Gama\n")
        break

"""
  punto de partida
"""

if __name__ == "__main__":
  crear_menu_principal()