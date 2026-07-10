"""
Modulo 04 - Manejo de errores
Archivo: try_except.py

Tematica: Vivero "La Encantada"

En este archivo: sintaxis basica de try/except y como capturar
excepciones especificas.
"""

# -----------------------------------------------------------------------
# 1. Sintaxis basica de try/except
# -----------------------------------------------------------------------
# El bloque "try" contiene codigo que podria fallar. Si ocurre un
# error dentro de el, Python deja de ejecutar ese bloque y salta
# directamente al bloque "except" correspondiente, en lugar de
# detener todo el programa con un traceback.

def calcular_precio_promedio_por_unidad(precio_total, cantidad_unidades):
    try:
        promedio = precio_total / cantidad_unidades
        return promedio
    except ZeroDivisionError:
        # Este bloque solo se ejecuta si el error que ocurrio fue,
        # especificamente, una division por cero.
        print("No se puede calcular el promedio: la cantidad de unidades es 0.")
        return None


# -----------------------------------------------------------------------
# 2. Capturar excepciones especificas (no todas por igual)
# -----------------------------------------------------------------------
# Es buena practica capturar el tipo de error MAS ESPECIFICO posible,
# en vez de usar un "except:" generico que atrapa cualquier cosa. Asi
# el programa sigue avisando sobre errores inesperados que si
# deberiamos revisar, en lugar de esconderlos silenciosamente.

inventario_vivero = {
    "Ficus lira": 35000,
    "Suculenta Echeveria": 8000,
    "Orquidea": 42000,
}


def consultar_precio_planta(nombre_planta):
    try:
        precio = inventario_vivero[nombre_planta]
        return precio
    except KeyError:
        # KeyError ocurre cuando buscamos una llave que no existe en
        # el diccionario.
        print(f"La planta '{nombre_planta}' no esta registrada en el inventario.")
        return None


def convertir_cantidad_ingresada(texto_cantidad):
    try:
        cantidad = int(texto_cantidad)
        return cantidad
    except ValueError:
        # ValueError ocurre cuando el texto no se puede convertir al
        # tipo de dato solicitado (aqui, a un numero entero).
        print(f"'{texto_cantidad}' no es una cantidad valida, debe ser un numero entero.")
        return None


if __name__ == "__main__":
    print(calcular_precio_promedio_por_unidad(90000, 3))
    print(calcular_precio_promedio_por_unidad(90000, 0))

    print(consultar_precio_planta("Ficus lira"))
    print(consultar_precio_planta("Cactus inexistente"))

    print(convertir_cantidad_ingresada("5"))
    print(convertir_cantidad_ingresada("cinco"))
