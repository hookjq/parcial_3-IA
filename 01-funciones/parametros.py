"""
Modulo 01 - Funciones
Archivo: parametros.py

Tematica: Vivero "La Encantada"

En este archivo: funciones con y sin parametros, multiples parametros,
valores por defecto, argumentos con nombre (keyword arguments) y
errores comunes al llamar funciones.
"""


# -----------------------------------------------------------------------
# 1. Funcion sin parametros
# -----------------------------------------------------------------------
def mostrar_horario_atencion():
    # No necesita ningun dato de entrada para hacer su trabajo.
    print("Atendemos de lunes a sabado, de 8:00am a 5:00pm.")


# -----------------------------------------------------------------------
# 2. Funcion con un parametro
# -----------------------------------------------------------------------
def saludar_por_nombre(nombre_cliente):
    # "nombre_cliente" es un parametro: un dato que la funcion espera
    # recibir cada vez que se le llama.
    print(f"Hola {nombre_cliente}, gracias por visitar el vivero.")


# -----------------------------------------------------------------------
# 3. Funcion con multiples parametros
# -----------------------------------------------------------------------
def calcular_precio_planta(nombre_planta, precio_unitario, cantidad):
    # Cuando una funcion necesita varios datos, se separan por comas.
    # El orden en que se pasan los argumentos debe coincidir con el
    # orden en que se declararon los parametros (a menos que se usen
    # argumentos con nombre, ver mas abajo).
    total = precio_unitario * cantidad
    print(f"{cantidad} unidad(es) de {nombre_planta}: ${total}")
    return total


# -----------------------------------------------------------------------
# 4. Valores por defecto
# -----------------------------------------------------------------------
def calcular_precio_con_descuento(precio_unitario, cantidad, descuento_porcentaje=0):
    # "descuento_porcentaje" tiene un valor por defecto de 0.
    # Esto significa que si quien llama a la funcion no lo especifica,
    # se asume que no hay descuento. Los parametros con valor por
    # defecto siempre deben ir DESPUES de los que no lo tienen.
    subtotal = precio_unitario * cantidad
    descuento = subtotal * (descuento_porcentaje / 100)
    total = subtotal - descuento
    return total


# -----------------------------------------------------------------------
# 5. Argumentos con nombre (keyword arguments)
# -----------------------------------------------------------------------
def registrar_pedido(cliente, planta, cantidad, entrega_a_domicilio=False):
    # Cuando llamamos a una funcion usando "nombre_parametro=valor",
    # ya no importa el orden en el que escribamos los argumentos,
    # porque cada valor queda explicitamente asociado a su parametro.
    tipo_entrega = "a domicilio" if entrega_a_domicilio else "en tienda"
    print(f"Pedido de {cliente}: {cantidad} x {planta} ({tipo_entrega})")


# -----------------------------------------------------------------------
# 6. Errores comunes al llamar funciones (explicados, no ejecutados)
# -----------------------------------------------------------------------
# A continuacion se muestran, SOLO como comentario, llamados que
# provocarian un error si se ejecutaran. Los dejamos comentados para que
# el archivo se pueda correr de principio a fin sin fallar.
#
# Error 1: faltan argumentos obligatorios.
#   calcular_precio_planta("Suculenta")
#   -> TypeError: calcular_precio_planta() missing 2 required positional
#      arguments: 'precio_unitario' and 'cantidad'
#
# Error 2: se pasan mas argumentos de los que la funcion espera.
#   mostrar_horario_atencion("lunes")
#   -> TypeError: mostrar_horario_atencion() takes 0 positional arguments
#      but 1 was given
#
# Error 3: un argumento posicional despues de uno con nombre.
#   registrar_pedido(cliente="Ana", "Ficus", 2)
#   -> SyntaxError: positional argument follows keyword argument
#      (los argumentos posicionales siempre deben ir primero)
#
# La leccion practica es: si Python se queja por la cantidad o el orden
# de los argumentos, casi siempre hay que revisar la firma (definicion)
# de la funcion para ver que parametros espera y en que orden.


if __name__ == "__main__":
    mostrar_horario_atencion()
    saludar_por_nombre("Camila")

    calcular_precio_planta("Ficus lira", 35000, 2)

    total_con_descuento = calcular_precio_con_descuento(20000, 3, descuento_porcentaje=10)
    print(f"Total con descuento: ${total_con_descuento:.2f}")

    # Usando el valor por defecto (sin descuento):
    total_sin_descuento = calcular_precio_con_descuento(20000, 3)
    print(f"Total sin descuento: ${total_sin_descuento:.2f}")

    # Llamando con argumentos con nombre, en un orden distinto al de
    # la definicion de la funcion:
    registrar_pedido(planta="Orquidea", cantidad=1, cliente="Luis", entrega_a_domicilio=True)
