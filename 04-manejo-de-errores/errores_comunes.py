"""
Modulo 04 - Manejo de errores
Archivo: errores_comunes.py

Tematica: Vivero "La Encantada"

En este archivo: ejemplos de errores tipicos (ZeroDivisionError,
KeyError, ValueError, IndexError, TypeError) y como manejarlos, todos
en el contexto del sistema del vivero.
"""

inventario_vivero = [
    {"nombre": "Ficus lira", "precio": 35000, "stock": 12},
    {"nombre": "Suculenta Echeveria", "precio": 8000, "stock": 40},
    {"nombre": "Orquidea", "precio": 42000, "stock": 7},
]


def ejemplo_zero_division_error():
    # Ocurre al dividir entre cero, por ejemplo al calcular un
    # promedio de ventas sobre una cantidad de dias igual a 0.
    ventas_totales = 150000
    dias_transcurridos = 0
    try:
        promedio_diario = ventas_totales / dias_transcurridos
        print(f"Promedio diario: {promedio_diario}")
    except ZeroDivisionError:
        print("Error: no se puede calcular el promedio con 0 dias transcurridos.")


def ejemplo_key_error():
    # Ocurre al intentar acceder a una llave que no existe en un
    # diccionario, por ejemplo un campo que no viene en un registro.
    planta = {"nombre": "Rosal", "precio": 18000}
    try:
        print(f"Stock disponible: {planta['stock']}")
    except KeyError:
        print("Error: el registro de esta planta no tiene informacion de stock.")


def ejemplo_value_error():
    # Ocurre al intentar convertir un texto a un tipo de dato con el
    # que no es compatible, por ejemplo convertir "doce" a un entero.
    cantidad_ingresada = "doce"
    try:
        cantidad = int(cantidad_ingresada)
        print(f"Cantidad ingresada: {cantidad}")
    except ValueError:
        print(f"Error: '{cantidad_ingresada}' no puede convertirse en un numero entero.")


def ejemplo_index_error():
    # Ocurre al intentar acceder a una posicion de una lista que no
    # existe, por ejemplo pedir la planta numero 10 cuando solo hay 3.
    try:
        quinta_planta = inventario_vivero[4]
        print(quinta_planta)
    except IndexError:
        print(f"Error: el inventario solo tiene {len(inventario_vivero)} plantas registradas.")


def ejemplo_type_error():
    # Ocurre al intentar operar entre tipos de datos incompatibles,
    # por ejemplo sumar un numero (el precio) con un texto (que
    # deberia haber sido un numero, pero llego mal capturado).
    precio_planta = 18000
    descuento_mal_capturado = "10"  # esto deberia ser el numero 10, no el texto "10"
    try:
        total = precio_planta + descuento_mal_capturado
        print(total)
    except TypeError:
        print("Error: no se puede sumar un numero con un texto directamente.")


if __name__ == "__main__":
    ejemplo_zero_division_error()
    ejemplo_key_error()
    ejemplo_value_error()
    ejemplo_index_error()
    ejemplo_type_error()
