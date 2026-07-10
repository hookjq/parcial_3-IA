"""
Modulo 01 - Funciones
Archivo: definiendo_funciones.py

Tematica del proyecto: Vivero "La Encantada"
Todo el proyecto simula el sistema de gestion de un vivero (una tienda
donde se venden plantas). A lo largo de los 5 modulos vamos a ir
construyendo distintas piezas de ese sistema.

En este archivo: que es una funcion, sintaxis basica, buenas practicas
de nombres, variables locales vs globales y por que evitar 'global'.
"""

# -----------------------------------------------------------------------
# 1. Que es una funcion?
# -----------------------------------------------------------------------
# Una funcion es un bloque de codigo con un nombre, que se puede volver
# a ejecutar (llamar) cuantas veces queramos sin tener que reescribirlo.
# Sirve para organizar el codigo en piezas pequenas y reutilizables.
#
# Sintaxis basica:
#
#   def nombre_de_la_funcion():
#       # cuerpo de la funcion (indentado)
#       ...
#
# La palabra clave "def" le dice a Python "aqui empieza una funcion".


def saludar_cliente():
    # Esta es la version mas simple posible: no recibe nada y no
    # devuelve nada, solo imprime un mensaje en pantalla.
    print("Bienvenido al vivero La Encantada, hoy tenemos plantas frescas.")


# -----------------------------------------------------------------------
# 2. Buenas practicas de nombres
# -----------------------------------------------------------------------
# En Python se acostumbra nombrar las funciones en snake_case (minusculas
# separadas por guion bajo) y usar verbos, porque una funcion "hace algo":
#
#   bien:  calcular_precio_total()
#   bien:  mostrar_inventario()
#   mal:   x()
#   mal:   Calcularpreciototal()   (eso es estilo de clases, no de funciones)
#
# El nombre debe explicar QUE hace la funcion sin necesidad de leer su
# codigo por dentro.


def calcular_area_maceta(radio_cm):
    # Nombre claro: se entiende que calcula el area de una maceta circular.
    area = 3.1416 * (radio_cm ** 2)
    return area


# -----------------------------------------------------------------------
# 3. Variables locales vs variables globales
# -----------------------------------------------------------------------
# Una variable LOCAL es aquella que se crea DENTRO de una funcion. Solo
# existe mientras la funcion se esta ejecutando y desaparece al terminar.
#
# Una variable GLOBAL es aquella que se crea FUERA de cualquier funcion,
# a nivel del archivo. Puede leerse desde cualquier funcion.

nombre_del_vivero = "La Encantada"  # esto es una variable GLOBAL


def mostrar_nombre_vivero():
    # Podemos LEER una variable global sin problema dentro de una funcion.
    print(f"Este vivero se llama {nombre_del_vivero}.")


def calcular_precio_con_iva(precio_base):
    # "iva" es una variable LOCAL: solo existe dentro de esta funcion.
    iva = precio_base * 0.19
    precio_final = precio_base + iva
    return precio_final
    # Si intentaramos usar "iva" o "precio_final" fuera de esta funcion,
    # Python lanzaria un error porque esas variables ya no existen alli.


# -----------------------------------------------------------------------
# 4. Por que evitar la palabra clave 'global'
# -----------------------------------------------------------------------
# Python permite modificar una variable global desde dentro de una
# funcion usando la palabra clave "global", pero esto NO es una buena
# practica:
#
#   total_ventas = 0
#
#   def registrar_venta_mal(monto):
#       global total_ventas
#       total_ventas = total_ventas + monto
#
# El problema es que esta funcion depende de un estado externo que
# cualquier otra parte del programa puede cambiar sin avisar. Esto hace
# que el codigo sea dificil de seguir y de probar, porque el resultado
# de la funcion ya no depende solo de sus argumentos.
#
# La alternativa recomendada es que la funcion reciba lo que necesita
# como parametro y DEVUELVA (return) el nuevo valor, en lugar de
# modificar una variable externa por su cuenta:

total_ventas_del_dia = 0  # variable global, la mantenemos "de solo lectura" para las funciones


def registrar_venta_bien(total_actual, monto_nueva_venta):
    # Recibe el total actual como parametro y devuelve el nuevo total.
    # Quien llama a la funcion decide que hacer con ese resultado.
    nuevo_total = total_actual + monto_nueva_venta
    return nuevo_total


# -----------------------------------------------------------------------
# Zona de pruebas: ejecutamos las funciones para ver que todo funciona
# -----------------------------------------------------------------------
if __name__ == "__main__":
    saludar_cliente()
    mostrar_nombre_vivero()

    area = calcular_area_maceta(radio_cm=8)
    print(f"El area de la maceta es de {area:.2f} cm2.")

    precio_final = calcular_precio_con_iva(20000)
    print(f"Precio final con IVA incluido: {precio_final:.2f}")

    # Forma correcta de "actualizar" un total, sin usar global:
    total_ventas_del_dia = registrar_venta_bien(total_ventas_del_dia, 45000)
    total_ventas_del_dia = registrar_venta_bien(total_ventas_del_dia, 15000)
    print(f"Total de ventas del dia: {total_ventas_del_dia}")
