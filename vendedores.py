"""
  vendedores.py - Codigo del menú de los vendedores 
  alumna: Daniela Morán
"""
from typing import Set
from datetime import date
from pathlib import Path
from util import mostrar_encabezado, pedir_opcion, pedir_email, pedir_decimal, pedir_confirmacion, calcular_siguiente_id, cargar_json_a_lista, persistir_lista_a_json

RUTA_ARCHIVO_VENDEDORES = Path(__file__).parent.resolve().joinpath("vendedores.json")
RUTA_ARCHIVO_VENTAS = Path(__file__).parent.resolve().joinpath("ventas.json")
RUTA_ARCHIVO_AUTOS = Path(__file__).parent.resolve().joinpath("autos.json")

menu_vendedores_opciones: Set[str] = {"1","2","3","4","5","9"}

lista_vendedores = cargar_json_a_lista(RUTA_ARCHIVO_VENDEDORES)
lista_ventas = cargar_json_a_lista(RUTA_ARCHIVO_VENTAS)
lista_autos = cargar_json_a_lista(RUTA_ARCHIVO_AUTOS)

def crear_menu_vendedores():
  while True:
    mostrar_encabezado("👔  VENDEDORES")

    # mostramos opciones del menu vendedores
    print("  1. Registrar vendedor nuevo")
    print("  2. Listar todos los vendedores")
    print("  3. Buscar vendedor")
    print("  4. Actualizar comisión")
    print("  5. Dar de baja vendedor")
    print("  9. Volver al menú principal")

    # el usuario elige una opción
    opcion_elegida = pedir_opcion(menu_vendedores_opciones)

    if opcion_elegida == "1": menu_registrar_vendedor()
    elif opcion_elegida == "2": menu_listar_vendedores()
    elif opcion_elegida == "3": menu_buscar_vendedor()
    elif opcion_elegida == "4": menu_actualizar_comision()
    elif opcion_elegida == "5": menu_dar_baja_vendedor()
    elif opcion_elegida == "9": 
        break

def menu_registrar_vendedor():
  mostrar_encabezado("REGISTRAR VENDEDOR NUEVO")

  vendedor = {
      "id":                   calcular_siguiente_id(lista_vendedores),
      "dni":                  input("  DNI: ").strip(),
      "nombre_completo":      input("  Nombre completo: ").strip(),
      "telefono":             input("  Teléfono: ").strip(),
      "email":                pedir_email("  Email: "),
      "comision_porcentaje":  pedir_decimal("  Porcentaje de comisión (ej: 3.0): "),
      "fecha_ingreso":        date.today().strftime("%Y-%m-%d"),
      "estado":               "activo",
  }
  
  lista_vendedores.append(vendedor)
  persistir_lista_a_json(lista_vendedores, RUTA_ARCHIVO_VENDEDORES)

  print(f"\n  ✔  Vendedor #{vendedor['id']} — {vendedor['nombre_completo']} registrado.")
  input("\n  Presioná Enter para continuar...")

def menu_listar_vendedores():
    mostrar_encabezado("LISTADO DE VENDEDORES")

    if not lista_vendedores:
        print("  No hay vendedores registrados.")
        input("\n  Presioná Enter para continuar...")
        return
    
    for vendedor in lista_vendedores:
        print("─" * 55)
        print(f"  ID: {vendedor['id']}  |  DNI: {vendedor['dni']}  |  Estado: {vendedor['estado']}")
        print(f"  Nombre: {vendedor['nombre_completo']}")
        print(f"  Tel: {vendedor['telefono']}  |  Email: {vendedor['email']}")
        print(f"  Comisión: {vendedor['comision_porcentaje']}%  |  Ingreso: {vendedor['fecha_ingreso']}")
    
    print("─" * 55)
    input("\n  Presioná Enter para continuar...")

def menu_buscar_vendedor():
    mostrar_encabezado("BUSCAR VENDEDOR")

    texto = input("  DNI, nombre o número interno: ").strip()
    vendedor = buscar_vendedor(texto)

    if vendedor:
        print("─" * 55)
        print(f"  ID: {vendedor['id']}  |  DNI: {vendedor['dni']}  |  Estado: {vendedor['estado']}")
        print(f"  Nombre: {vendedor['nombre_completo']}")
        print(f"  Tel: {vendedor['telefono']}  |  Email: {vendedor['email']}")
        print(f"  Comisión: {vendedor['comision_porcentaje']}%  |  Ingreso: {vendedor['fecha_ingreso']}")

        # Cruza con la lista de ventas y autos
        vendedor_id = vendedor["id"]
        lista_ventas_vendedor = [v for v in lista_ventas if str(v["id_vendedor"]) == str(vendedor_id)]
        total_comision = sum(v["precio_final"] * vendedor["comision_porcentaje"] / 100 for v in lista_ventas_vendedor)
        
        print(f"  Ventas realizadas: {len(lista_ventas_vendedor)}")

        for v in lista_ventas_vendedor:
            auto = next((a for a in lista_autos if str(a["id"]) == str(v["id_auto"])), None)
            desc = f"{auto['marca']} {auto['modelo']}" if auto else f"Auto #{v['id_auto']}"
            comision_venta = v["precio_final"] * vendedor["comision_porcentaje"] / 100

            print(f"    • Venta #{v['id']} — {desc} — ${v['precio_final']:,} → Comisión: ${comision_venta:,.0f}")
        
        print(f"  TOTAL COMISIONES: ${total_comision:,.0f}")
    else:
        print("  No se encontró ningún vendedor con ese dato.")
    
    input("\n  Presioná Enter para continuar...")

def menu_actualizar_comision():
    mostrar_encabezado("ACTUALIZAR COMISIÓN")

    texto = input("  DNI, nombre o número interno: ").strip()
    vendedor = buscar_vendedor(texto)
    
    if not vendedor:
        print("  Vendedor no encontrado.")
        input("\n  Presioná Enter para continuar...")
        return
    
    print("─" * 55)
    print(f"  ID: {vendedor['id']}  |  DNI: {vendedor['dni']}  |  Estado: {vendedor['estado']}")
    print(f"  Nombre: {vendedor['nombre_completo']}")
    print(f"  Tel: {vendedor['telefono']}  |  Email: {vendedor['email']}")
    print(f"  Comisión: {vendedor['comision_porcentaje']}%  |  Ingreso: {vendedor['fecha_ingreso']}")

    nueva = pedir_decimal("\n  Nuevo porcentaje de comisión: ")
    vendedor["comision_porcentaje"] = nueva
    persistir_lista_a_json(lista_vendedores, RUTA_ARCHIVO_VENDEDORES)
    
    print(f"  ✔  Comisión actualizada a {nueva}%.")
    
    input("\n  Presioná Enter para continuar...")

def menu_dar_baja_vendedor():
    mostrar_encabezado("DAR DE BAJA VENDEDOR")

    texto = input("  DNI, nombre o número interno: ").strip()
    vendedor = buscar_vendedor(texto)

    if not vendedor:
        print("  Vendedor no encontrado.")
        input("\n  Presioná Enter para continuar...")
        return
    
    print("─" * 55)
    print(f"  ID: {vendedor['id']}  |  DNI: {vendedor['dni']}  |  Estado: {vendedor['estado']}")
    print(f"  Nombre: {vendedor['nombre_completo']}")
    print(f"  Tel: {vendedor['telefono']}  |  Email: {vendedor['email']}")
    print(f"  Comisión: {vendedor['comision_porcentaje']}%  |  Ingreso: {vendedor['fecha_ingreso']}")

    if pedir_confirmacion("\n  ¿Confirmás la baja? (s/n): "):
        vendedor["estado"] = "inactivo"
        persistir_lista_a_json(lista_vendedores, RUTA_ARCHIVO_VENDEDORES)
        print("  ✔  Vendedor marcado como inactivo.")
    else:
        print("  Baja cancelada.")

    input("\n  Presioná Enter para continuar...")

def buscar_vendedor(texto):
    texto = texto.strip().lower()

    for vendedor in lista_vendedores:
        if vendedor["dni"] == texto or texto in vendedor["nombre_completo"].lower() or str(vendedor["id"]) == texto:
            return vendedor
        
    return None

