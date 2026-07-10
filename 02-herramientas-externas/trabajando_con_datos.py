"""
Modulo 02 - Herramientas externas
Archivo: trabajando_con_datos.py

Tematica: Vivero "La Encantada"

En este archivo: como leer y procesar datos usando una lista de
diccionarios (una alternativa sin dependencias externas a usar
pandas). Cada diccionario representa una planta del inventario del
vivero, con la misma forma en la que llegarian si los leyeramos de un
archivo CSV.
"""

# -----------------------------------------------------------------------
# Nota sobre pandas vs csv
# -----------------------------------------------------------------------
# Para procesar datos tabulares en Python es muy comun usar el paquete
# externo "pandas" (pip install pandas), que ofrece la estructura
# DataFrame con muchas operaciones ya construidas.
#
# En este archivo optamos por NO depender de pandas y trabajar con una
# lista de diccionarios, usando solo la libreria estandar de Python.
# Es una alternativa perfectamente valida para conjuntos de datos
# pequenos, y no requiere instalar nada extra.

inventario_plantas = [
    {"nombre": "Ficus lira", "tipo": "interior", "precio": 35000, "stock": 12},
    {"nombre": "Suculenta Echeveria", "tipo": "interior", "precio": 8000, "stock": 40},
    {"nombre": "Orquidea Phalaenopsis", "tipo": "interior", "precio": 42000, "stock": 7},
    {"nombre": "Rosal", "tipo": "exterior", "precio": 18000, "stock": 25},
    {"nombre": "Lavanda", "tipo": "exterior", "precio": 12000, "stock": 30},
    {"nombre": "Bonsai Ficus", "tipo": "interior", "precio": 65000, "stock": 4},
    {"nombre": "Helecho de jardin", "tipo": "exterior", "precio": 15000, "stock": 18},
]


def calcular_valor_total_inventario(inventario):
    # Recorremos cada diccionario de la lista y acumulamos precio * stock.
    valor_total = 0
    for planta in inventario:
        valor_total += planta["precio"] * planta["stock"]
    return valor_total


def filtrar_por_tipo(inventario, tipo_buscado):
    # Devuelve una nueva lista solo con las plantas que coinciden con
    # el tipo indicado ("interior" o "exterior").
    return [planta for planta in inventario if planta["tipo"] == tipo_buscado]


def calcular_precio_promedio(inventario):
    if len(inventario) == 0:
        return 0
    suma_precios = sum(planta["precio"] for planta in inventario)
    return suma_precios / len(inventario)


def encontrar_planta_con_menos_stock(inventario):
    # Usamos min() con una funcion "key" para decidir con que criterio
    # comparar los diccionarios (aqui, por su campo "stock").
    return min(inventario, key=lambda planta: planta["stock"])


def ordenar_por_precio(inventario, de_mayor_a_menor=False):
    return sorted(inventario, key=lambda planta: planta["precio"], reverse=de_mayor_a_menor)


if __name__ == "__main__":
    valor_total = calcular_valor_total_inventario(inventario_plantas)
    print(f"Valor total del inventario: ${valor_total}")

    plantas_interior = filtrar_por_tipo(inventario_plantas, "interior")
    print(f"Plantas de interior disponibles: {len(plantas_interior)}")
    for planta in plantas_interior:
        print(f"  - {planta['nombre']} (stock: {planta['stock']})")

    precio_promedio = calcular_precio_promedio(inventario_plantas)
    print(f"Precio promedio de las plantas: ${precio_promedio:.2f}")

    planta_critica = encontrar_planta_con_menos_stock(inventario_plantas)
    print(f"Planta con menos stock: {planta_critica['nombre']} ({planta_critica['stock']} unidades)")

    print("Plantas ordenadas de la mas cara a la mas barata:")
    for planta in ordenar_por_precio(inventario_plantas, de_mayor_a_menor=True):
        print(f"  - {planta['nombre']}: ${planta['precio']}")
