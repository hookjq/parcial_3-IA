"""
Modulo 03 - Python practico
Archivo: trabajando_con_archivos.py

Tematica: Vivero "La Encantada"

En este archivo: leer un CSV, calcular algo con esos datos, y guardar
el resultado como JSON.
"""

import csv
import json
from pathlib import Path

# Construimos las rutas a partir de la ubicacion de este archivo (ver
# rutas_python.py para la explicacion de por que hacemos esto y no
# usamos una ruta relativa "a secas").
CARPETA_ACTUAL = Path(__file__).resolve().parent
RUTA_CSV_PLANTAS = CARPETA_ACTUAL / "datos" / "plantas.csv"
RUTA_JSON_RESULTADO = CARPETA_ACTUAL / "datos" / "reporte_inventario.json"


def leer_plantas_desde_csv(ruta_csv):
    # csv.DictReader lee cada fila del archivo y la convierte en un
    # diccionario, usando la primera fila (encabezados) como llaves.
    plantas = []
    with open(ruta_csv, mode="r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            plantas.append({
                "nombre": fila["nombre"],
                "tipo": fila["tipo"],
                # Los valores del CSV llegan siempre como texto (str),
                # asi que hay que convertirlos al tipo numerico que
                # necesitamos para poder calcular con ellos.
                "precio": int(fila["precio"]),
                "stock": int(fila["stock"]),
            })
    return plantas


def calcular_reporte_inventario(plantas):
    # A partir de la lista de plantas calculamos un pequeno reporte
    # con estadisticas utiles para el dueno del vivero.
    valor_total = sum(planta["precio"] * planta["stock"] for planta in plantas)
    total_unidades = sum(planta["stock"] for planta in plantas)
    cantidad_referencias = len(plantas)
    planta_mas_costosa = max(plantas, key=lambda planta: planta["precio"])

    reporte = {
        "cantidad_referencias": cantidad_referencias,
        "total_unidades_en_stock": total_unidades,
        "valor_total_inventario": valor_total,
        "planta_mas_costosa": planta_mas_costosa["nombre"],
        "precio_planta_mas_costosa": planta_mas_costosa["precio"],
    }
    return reporte


def guardar_reporte_como_json(reporte, ruta_json):
    # json.dump escribe un diccionario de Python directamente como
    # texto en formato JSON dentro de un archivo.
    with open(ruta_json, mode="w", encoding="utf-8") as archivo:
        json.dump(reporte, archivo, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    plantas = leer_plantas_desde_csv(RUTA_CSV_PLANTAS)
    print(f"Se leyeron {len(plantas)} plantas desde el CSV.")

    reporte = calcular_reporte_inventario(plantas)
    print("Reporte de inventario calculado:")
    for llave, valor in reporte.items():
        print(f"  {llave}: {valor}")

    guardar_reporte_como_json(reporte, RUTA_JSON_RESULTADO)
    print(f"Reporte guardado en: {RUTA_JSON_RESULTADO}")
