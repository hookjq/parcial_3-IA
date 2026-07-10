"""
Modulo 03 - Python practico
Archivo: organizando_codigo.py

Tematica: Vivero "La Encantada"

En este archivo: como extraer funciones reutilizables a un archivo
aparte (auxiliares.py) y usarlas desde aqui mediante import.
"""

# Como auxiliares.py esta en la misma carpeta que este archivo, basta
# con importarlo por su nombre de modulo (sin ruta ni extension .py).
# Python lo encuentra automaticamente porque forma parte del mismo
# directorio desde el que se ejecuta este script.
import auxiliares


# -----------------------------------------------------------------------
# Por que separar el codigo en archivos distintos?
# -----------------------------------------------------------------------
# Si escribieramos formatear_precio, calcular_descuento, etc. dentro
# de CADA archivo que las necesita, tendriamos codigo duplicado: si un
# dia hay que corregir un error en calcular_descuento, habria que
# recordar corregirlo en todos los archivos donde se copio.
#
# Al extraer esas funciones a auxiliares.py, cualquier archivo del
# proyecto que las necesite simplemente las importa, y un cambio en
# auxiliares.py se refleja automaticamente en todos los que lo usan.

inventario_para_reporte = [
    {"nombre": "Ficus lira", "precio": 35000, "stock": 12},
    {"nombre": "Bonsai Ficus", "precio": 65000, "stock": 4},
    {"nombre": "Potus", "precio": 9500, "stock": 50},
]


def generar_reporte_con_descuento(inventario, porcentaje_descuento):
    print(f"Reporte de inventario (con {porcentaje_descuento}% de descuento aplicado):")
    for planta in inventario:
        precio_con_descuento = auxiliares.calcular_descuento(planta["precio"], porcentaje_descuento)
        valor_stock = auxiliares.calcular_valor_stock(precio_con_descuento, planta["stock"])
        nivel_stock = auxiliares.clasificar_nivel_stock(planta["stock"])

        print(
            f"  - {planta['nombre']}: precio {auxiliares.formatear_precio(precio_con_descuento)}, "
            f"valor en stock {auxiliares.formatear_precio(valor_stock)}, "
            f"nivel de stock: {nivel_stock}"
        )


if __name__ == "__main__":
    generar_reporte_con_descuento(inventario_para_reporte, porcentaje_descuento=15)
