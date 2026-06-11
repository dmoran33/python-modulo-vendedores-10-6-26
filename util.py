"""
  util.py - archivo de funciones reutilizables
  alumna: Daniela Morán
"""
import json
import os
from typing import Set

def calcular_siguiente_id(lista_datos, clave_id: str = "id") -> int:
    """
    Si la lista está vacía, devuelve 1.
    Si tiene elementos, busca el ID más alto y le suma 1.
    """
    # Si la lista no tiene diccionarios, empezamos en 1
    if not lista_datos:
        return 1
    
    # Buscamos el valor máximo
    try:
        id_maximo = max(int(elemento[clave_id]) for elemento in lista_datos)
        return id_maximo + 1
    except (ValueError, KeyError):
        # Si no existe la clave, contamos los elementos
        return len(lista_datos) + 1

def pedir_decimal(mensaje):
    while True:
        valor = input(mensaje).strip().replace(",", ".")

        try:
            numero = float(valor)
            if numero < 0.0:
                print(f"  ⚠  El valor mínimo es 0.0.")
                continue
            return numero
        except ValueError:
            print("  ⚠  Ingresá un número válido (ej: 3.5).")

def pedir_email(mensaje):
    while True:
        valor = input(mensaje).strip()

        if "@" in valor and "." in valor:
            return valor
        
        print("  ⚠  El email debe contener '@' y un dominio (ej: nombre@mail.com).")

def pedir_opcion(opciones_validas: Set[str]) -> str:
    while True:
        opcion = input("\n¿Qué querés hacer? ").strip()
        if opcion in opciones_validas:
            return opcion
        print("  ⚠  Opción no válida. Intentá de nuevo.")

def pedir_confirmacion(mensaje="¿Estás seguro? (s/n): ") -> bool:
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("  ⚠  Respondé 's' o 'n'.")

def mostrar_encabezado(titulo: str):
    print()
    print("═" * 55)
    print(f"  {titulo}")
    print("═" * 55)

def cargar_json_a_lista(ruta_archivo: str):
    """Lee el JSON y devuelve una lista de diccionarios. 
    Si el archivo no existe, devuelve una lista"""
    
    if not os.path.exists(ruta_archivo):
        print("entre al if de no existe")
        return []
    
    try:
        # intento leer la ruta del archivo
        with open(ruta_archivo, encoding="utf-8") as archivo:
            return json.load(archivo)
    except json.JSONDecodeError:
        print("Error: El archivo JSON no puede leerse. Por favor crear \"vendedores.json\" en la raiz del proyecto")
        return []
    
def persistir_lista_a_json(lista_actualizada, ruta_archivo: str) -> bool:
    """Sobrescribe el archivo JSON con la lista actualizada"""
    try:
        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            # indent=4 lo hace legible; ensure_ascii=False mantiene tildes y la Ñ
            json.dump(lista_actualizada, archivo, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"[Error] No se pudo persistir el archivo: {e}")
        return False