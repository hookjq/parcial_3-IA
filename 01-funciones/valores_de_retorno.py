"""
Modulo 01 - Funciones
Archivo: valores_de_retorno.py

Tematica: Vivero "La Encantada"

En este archivo: diferencia entre print y return, como usar valores
retornados, como retornar multiples valores, funciones sin return y
errores comunes relacionados con el uso de return.
"""


# -----------------------------------------------------------------------
# 1. Diferencia entre print y return
# -----------------------------------------------------------------------
# print() solo MUESTRA algo en pantalla, pero la funcion no le entrega
# ningun valor a quien la llamo.
#
# return SI le entrega (devuelve) un valor a quien llamo la funcion, y
# ese valor se puede guardar en una variable, usar en un calculo, etc.

def imprimir_precio_planta(precio):
    # Esta funcion solo imprime, no devuelve nada util para seguir
    # calculando con ese precio.
    print(f"El precio de la planta es ${precio}")


def obtener_precio_planta(precio_base, margen_ganancia_porcentaje):
    # Esta funcion SI devuelve un valor que podemos seguir usando.
    ganancia = precio_base * (margen_ganancia_porcentaje / 100)
    precio_final = precio_base + ganancia
    return precio_final


# -----------------------------------------------------------------------
# 2. Usar el valor retornado
# -----------------------------------------------------------------------
def calcular_total_carrito(precios):
    # "precios" es una lista de numeros. Sumamos todos y retornamos
    # el total: quien llame a esta funcion puede usar ese numero para
    # lo que necesite (mostrarlo, guardarlo, seguir calculando, etc.).
    total = 0
    for precio in precios:
        total = total + precio
    return total


# -----------------------------------------------------------------------
# 3. Retornar multiples valores
# -----------------------------------------------------------------------
def calcular_resumen_venta(precio_unitario, cantidad):
    # En Python una funcion puede retornar varios valores separados por
    # comas. Internamente Python los agrupa en una tupla, y quien llama
    # a la funcion puede "desempacarlos" en varias variables a la vez.
    subtotal = precio_unitario * cantidad
    iva = subtotal * 0.19
    total = subtotal + iva
    return subtotal, iva, total


# -----------------------------------------------------------------------
# 4. Funciones sin return (retornan None)
# -----------------------------------------------------------------------
def mostrar_bienvenida_vivero():
    # Esta funcion no tiene ninguna sentencia "return", asi que si
    # guardamos su resultado en una variable, esa variable valdra None.
    print("Vivero La Encantada: cultivamos naturaleza, cuidamos vida.")


# -----------------------------------------------------------------------
# 5. Errores comunes con return
# -----------------------------------------------------------------------
# Error comun 1: usar el resultado de una funcion que no retorna nada.
#
#   resultado = mostrar_bienvenida_vivero()
#   print(resultado + 10)
#   -> TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
#   (porque "resultado" vale None, ya que la funcion nunca hizo return)
#
# Error comun 2: pensar que print() "entrega" un valor utilizable.
#
#   valor = imprimir_precio_planta(20000)
#   print(valor * 2)
#   -> TypeError, por la misma razon: imprimir_precio_planta no retorna
#      nada, solo imprime.
#
# Error comun 3: return dentro de un bucle que corta la funcion antes
# de tiempo.
#
#   def sumar_precios_mal(precios):
#       for precio in precios:
#           return precio  # ¡esto termina la funcion en la 1a vuelta!
#
#   Esta funcion solo devolveria el primer precio de la lista, porque
#   "return" termina la ejecucion de la funcion inmediatamente. La suma
#   completa hay que acumularla en una variable y hacer el return
#   DESPUES del bucle for (como en calcular_total_carrito, arriba).


if __name__ == "__main__":
    imprimir_precio_planta(15000)  # solo imprime, no guarda nada util

    precio_final = obtener_precio_planta(15000, 30)
    print(f"Precio con margen de ganancia: ${precio_final:.2f}")

    precios_carrito = [15000, 35000, 8000, 22000]
    total_carrito = calcular_total_carrito(precios_carrito)
    print(f"Total del carrito: ${total_carrito}")

    # Desempacamos los tres valores retornados en tres variables:
    subtotal, iva, total = calcular_resumen_venta(50000, 2)
    print(f"Subtotal: ${subtotal}, IVA: ${iva:.2f}, Total: ${total:.2f}")

    resultado_bienvenida = mostrar_bienvenida_vivero()
    print(f"Lo que retorna mostrar_bienvenida_vivero(): {resultado_bienvenida}")
