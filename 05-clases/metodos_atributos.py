"""
Modulo 05 - Clases
Archivo: metodos_atributos.py

Tematica: Vivero "La Encantada"

En este archivo: metodos de instancia que modifican el estado del
objeto, y atributos con valores por defecto.
"""


class Planta:
    def __init__(self, nombre, tipo, precio, altura_cm=10, esta_vendida=False):
        # Al igual que los parametros de una funcion, los parametros
        # de __init__ pueden tener valores por defecto. Aqui, si no se
        # indica una altura, asumimos que la planta acaba de llegar al
        # vivero y mide 10 cm; y si no se indica lo contrario,
        # asumimos que la planta todavia no ha sido vendida.
        self.nombre = nombre
        self.tipo = tipo
        self.precio = precio
        self.altura_cm = altura_cm
        self.esta_vendida = esta_vendida

    def crecer(self, centimetros):
        # Metodo de instancia: modifica un atributo del propio objeto.
        self.altura_cm += centimetros
        print(f"{self.nombre} crecio {centimetros} cm. Altura actual: {self.altura_cm} cm.")

    def regar(self):
        # Otro metodo de instancia, que en este caso solo informa algo
        # relacionado con el objeto, sin modificarlo.
        print(f"Regando {self.nombre}... listo.")

    def vender(self):
        if self.esta_vendida:
            print(f"{self.nombre} ya habia sido vendida anteriormente.")
        else:
            self.esta_vendida = True
            print(f"{self.nombre} fue vendida por ${self.precio}.")

    def mostrar_info(self):
        estado = "vendida" if self.esta_vendida else "disponible"
        print(f"{self.nombre} ({self.tipo}) - {self.altura_cm} cm - {estado}")


if __name__ == "__main__":
    # Esta planta usa los valores por defecto de altura_cm y esta_vendida.
    suculenta = Planta("Suculenta Echeveria", "interior", 8000)
    suculenta.mostrar_info()

    # Esta otra planta especifica una altura inicial distinta al valor
    # por defecto.
    bonsai = Planta("Bonsai Ficus", "interior", 65000, altura_cm=25)
    bonsai.mostrar_info()

    suculenta.regar()
    suculenta.crecer(3)
    suculenta.vender()
    suculenta.vender()  # intentamos venderla de nuevo, para ver el aviso

    suculenta.mostrar_info()
    bonsai.mostrar_info()
