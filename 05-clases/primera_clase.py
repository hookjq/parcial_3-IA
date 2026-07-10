"""
Modulo 05 - Clases
Archivo: primera_clase.py

Tematica: Vivero "La Encantada"

En este archivo: definir una clase simple, el metodo __init__,
atributos, y un metodo de instancia.
"""


# -----------------------------------------------------------------------
# Que es una clase?
# -----------------------------------------------------------------------
# Una clase es un "molde" para crear objetos. Define que datos
# (atributos) y que comportamientos (metodos) va a tener cada objeto
# que se cree a partir de ella. Cada objeto creado a partir de una
# clase se llama una "instancia".
#
# En nuestro vivero, tiene sentido modelar cada planta como un objeto,
# porque todas las plantas comparten la misma "forma" de datos
# (nombre, tipo, precio) pero cada una tiene sus propios valores.

class Planta:
    def __init__(self, nombre, tipo, precio):
        # __init__ es un metodo especial que Python llama
        # automaticamente cada vez que creamos una instancia nueva de
        # la clase. Aqui es donde inicializamos los atributos del
        # objeto.
        #
        # "self" representa a la instancia que se esta creando; por
        # eso guardamos los datos como self.nombre, self.tipo, etc.
        self.nombre = nombre
        self.tipo = tipo
        self.precio = precio

    def mostrar_info(self):
        # Un metodo es una funcion que pertenece a la clase y que
        # puede usar los atributos de la instancia a traves de self.
        print(f"{self.nombre} ({self.tipo}) - ${self.precio}")


if __name__ == "__main__":
    # Creamos dos instancias (dos objetos) a partir de la misma clase.
    # Cada una tiene sus propios valores para nombre, tipo y precio.
    planta_1 = Planta("Ficus lira", "interior", 35000)
    planta_2 = Planta("Lavanda", "exterior", 12000)

    planta_1.mostrar_info()
    planta_2.mostrar_info()

    # Tambien podemos acceder a los atributos directamente desde
    # afuera de la clase.
    print(f"El precio de {planta_1.nombre} es ${planta_1.precio}")
