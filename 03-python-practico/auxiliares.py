"""
Modulo 03 - Python practico
Archivo: auxiliares.py

Tematica: Vivero "La Encantada"

Este archivo contiene funciones auxiliares (de apoyo) que no son el
"programa principal" de nada, sino piezas reutilizables que otros
archivos pueden importar. Lo usa organizando_codigo.py.
"""


def formatear_precio(precio):
    # Recibe un numero y devuelve un texto con formato de moneda,
    # por ejemplo 35000 -> "$35,000".
    return f"${precio:,.0f}"


def calcular_descuento(precio, porcentaje_descuento):
    # Devuelve el precio ya con el descuento aplicado.
    descuento = precio * (porcentaje_descuento / 100)
    return precio - descuento


def calcular_valor_stock(precio, stock):
    # Devuelve el valor total de un tipo de planta segun su stock.
    return precio * stock


def clasificar_nivel_stock(stock):
    # Devuelve una etiqueta segun que tan alto o bajo es el stock,
    # util para que el dueno del vivero sepa que reponer primero.
    if stock <= 5:
        return "critico"
    elif stock <= 15:
        return "bajo"
    else:
        return "saludable"
