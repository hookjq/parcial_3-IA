"""
Modulo 05 - Clases
Archivo: cuando_usar.py

Tematica: Vivero "La Encantada"

Este archivo es principalmente explicativo: cuando conviene usar una
clase y cuando conviene usar simplemente funciones sueltas.
"""

# -----------------------------------------------------------------------
# Cuando usar funciones sueltas
# -----------------------------------------------------------------------
# Las funciones sueltas son suficientes cuando:
#
# 1. No hay un "estado" que se necesite recordar entre una llamada y
#    otra. Por ejemplo, calcular el precio con IVA de una compra es
#    una operacion aislada: recibe unos datos, hace un calculo, y
#    devuelve un resultado. No necesita "recordar" nada de una vez a
#    la siguiente.
#
# 2. La tarea es una transformacion simple de datos de entrada a datos
#    de salida (como las funciones que vimos en trabajando_con_datos.py
#    del modulo 02: calcular_valor_total_inventario, filtrar_por_tipo,
#    etc.). Esas listas de diccionarios ya representan bien los datos,
#    sin que haga falta envolverlos en objetos.


def calcular_precio_con_iva(precio_base):
    # Ejemplo de tarea sin estado: siempre que le demos el mismo
    # precio_base, esta funcion devolvera siempre el mismo resultado.
    return precio_base * 1.19


# -----------------------------------------------------------------------
# Cuando usar una clase
# -----------------------------------------------------------------------
# Una clase conviene cuando:
#
# 1. Hay un conjunto de datos que "pertenecen juntos" y se repiten en
#    muchos lugares del programa: por ejemplo, una planta siempre
#    tiene nombre, tipo, precio y stock. Una clase Planta agrupa esos
#    datos en un solo lugar con nombre, en vez de pasar 4 parametros
#    sueltos por todas partes.
#
# 2. El objeto necesita mantener un ESTADO que cambia con el tiempo a
#    traves de sus propios metodos, como vimos en metodos_atributos.py:
#    una planta puede crecer (altura_cm cambia) o venderse
#    (esta_vendida cambia), y esos cambios quedan "guardados" dentro
#    del objeto entre una llamada a un metodo y la siguiente.
#
# 3. Existen variantes de un mismo concepto que comparten
#    comportamiento pero difieren en algunos detalles, como vimos en
#    herencia.py: Planta y PlantaFloreciente comparten describir(),
#    pero PlantaFloreciente necesita su propia version de cuidados().
#    Modelar esto solo con funciones sueltas obligaria a usar muchos
#    "if tipo == 'floreciente'" repartidos por el codigo.


class Planta:
    def __init__(self, nombre, tipo, precio, stock):
        # Aqui SI conviene una clase: estos 4 datos pertenecen juntos
        # y el objeto puede ir cambiando de estado (por ejemplo, el
        # stock baja cada vez que se vende una unidad).
        self.nombre = nombre
        self.tipo = tipo
        self.precio = precio
        self.stock = stock

    def vender_una_unidad(self):
        if self.stock > 0:
            self.stock -= 1
            print(f"Se vendio una unidad de {self.nombre}. Stock restante: {self.stock}")
        else:
            print(f"No hay stock disponible de {self.nombre}.")


# -----------------------------------------------------------------------
# En resumen
# -----------------------------------------------------------------------
# - Si el codigo es "dato entra, resultado sale" y no hay nada que
#   recordar entre llamadas: una funcion suelta es mas simple y clara.
# - Si el codigo necesita agrupar varios datos relacionados y/o
#   mantener un estado que cambia a lo largo del tiempo mediante
#   comportamientos propios: una clase ordena mejor esa complejidad.
#
# Ninguna de las dos opciones es "mejor" en general: la eleccion
# depende de si el problema tiene datos + comportamiento que deban
# viajar juntos y mantener estado, o si basta con una transformacion
# simple de entrada a salida.

if __name__ == "__main__":
    print(f"Precio con IVA (funcion suelta): ${calcular_precio_con_iva(20000):.2f}")

    orquidea = Planta("Orquidea", "interior", 42000, stock=7)
    orquidea.vender_una_unidad()
    orquidea.vender_una_unidad()
