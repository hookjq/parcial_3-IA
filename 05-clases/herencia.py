"""
Modulo 05 - Clases
Archivo: herencia.py

Tematica: Vivero "La Encantada"

En este archivo: una clase base (Planta) y una clase hija
(PlantaFloreciente) que hereda de ella y sobreescribe un metodo.
"""


class Planta:
    # Esta es la clase BASE: contiene los atributos y comportamientos
    # que TODAS las plantas del vivero tienen en comun.
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def describir(self):
        return f"{self.nombre}: una planta del vivero, precio ${self.precio}."

    def cuidados(self):
        return "Cuidados generales: luz indirecta y riego moderado."


class PlantaFloreciente(Planta):
    # Esta es la clase HIJA: hereda todo lo que tiene Planta (nombre,
    # precio, y los metodos describir/cuidados) y ademas agrega su
    # propio atributo (color_flor) y sobreescribe el metodo cuidados,
    # porque las plantas que florecen necesitan indicaciones distintas.
    def __init__(self, nombre, precio, color_flor):
        # super().__init__(...) llama al __init__ de la clase base,
        # para no tener que repetir la logica de guardar nombre y
        # precio: se la delegamos a Planta.
        super().__init__(nombre, precio)
        self.color_flor = color_flor

    def cuidados(self):
        # Sobreescribimos (hacemos "override") del metodo cuidados()
        # de la clase base, porque las plantas florecientes necesitan
        # un consejo mas especifico.
        return (
            f"Cuidados especiales: mucha luz solar directa para conservar "
            f"el color {self.color_flor} de sus flores, y riego frecuente."
        )


if __name__ == "__main__":
    planta_generica = Planta("Potus", 9500)
    rosal = PlantaFloreciente("Rosal", 18000, color_flor="rojo")

    print(planta_generica.describir())
    print(planta_generica.cuidados())
    print()

    # describir() no fue sobreescrito en PlantaFloreciente, asi que
    # rosal usa la version heredada directamente de Planta.
    print(rosal.describir())
    # cuidados() SI fue sobreescrito, asi que rosal usa su propia
    # version en vez de la de Planta.
    print(rosal.cuidados())

    # isinstance() confirma que una PlantaFloreciente tambien ES una Planta.
    print(f"Es rosal una instancia de Planta? {isinstance(rosal, Planta)}")
