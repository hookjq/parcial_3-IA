"""
Modulo 04 - Manejo de errores
Archivo: manejo_de_errores.py

Tematica: Vivero "La Encantada"

En este archivo: uso de else/finally junto con try/except, y como
lanzar excepciones propias con raise.
"""


# -----------------------------------------------------------------------
# 1. else y finally
# -----------------------------------------------------------------------
# - El bloque "else" se ejecuta SOLO si el bloque "try" termino sin
#   ningun error. Es util para separar "el codigo que puede fallar" de
#   "el codigo que solo debe correr si todo salio bien".
# - El bloque "finally" se ejecuta SIEMPRE, haya habido error o no. Es
#   util para tareas de "limpieza" que deben ocurrir de todas formas,
#   como cerrar un archivo o registrar que la operacion termino.

def procesar_venta(precio_unitario, cantidad):
    print(f"Procesando venta: {cantidad} unidades a ${precio_unitario} cada una...")
    try:
        total = precio_unitario * cantidad
        if cantidad <= 0:
            # Forzamos nosotros mismos un error si la cantidad no
            # tiene sentido para una venta.
            raise ValueError("la cantidad debe ser mayor que cero")
    except ValueError as error:
        print(f"No se pudo procesar la venta: {error}")
    else:
        # Solo llegamos aqui si NO hubo ningun error en el try.
        print(f"Venta procesada correctamente. Total: ${total}")
    finally:
        # Esto se imprime siempre, haya habido error o no.
        print("Fin del procesamiento de la venta.\n")


# -----------------------------------------------------------------------
# 2. Lanzar excepciones propias con raise
# -----------------------------------------------------------------------
# A veces el error no lo genera Python automaticamente, sino que
# nosotros detectamos una situacion invalida segun las reglas de
# nuestro propio programa (por ejemplo, vender mas plantas de las que
# hay en stock). En esos casos usamos "raise" para lanzar nosotros
# mismos una excepcion.

class StockInsuficienteError(Exception):
    # Podemos crear nuestras propias clases de excepcion heredando de
    # Exception, para que los errores del programa tengan nombres que
    # describan claramente el problema del negocio (en este caso, del
    # vivero), en vez de usar siempre las excepciones genericas de
    # Python.
    pass


def vender_planta(nombre_planta, stock_disponible, cantidad_a_vender):
    if cantidad_a_vender > stock_disponible:
        raise StockInsuficienteError(
            f"No hay suficiente stock de '{nombre_planta}': "
            f"se pidieron {cantidad_a_vender}, pero solo hay {stock_disponible}."
        )
    nuevo_stock = stock_disponible - cantidad_a_vender
    print(f"Venta realizada: {cantidad_a_vender} de '{nombre_planta}'. Stock restante: {nuevo_stock}")
    return nuevo_stock


if __name__ == "__main__":
    procesar_venta(15000, 3)
    procesar_venta(15000, 0)

    try:
        vender_planta("Orquidea", stock_disponible=5, cantidad_a_vender=2)
        vender_planta("Orquidea", stock_disponible=3, cantidad_a_vender=10)
    except StockInsuficienteError as error:
        print(f"No se pudo completar la venta: {error}")
