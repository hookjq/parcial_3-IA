"""
Modulo 03 - Python practico
Archivo: rutas_python.py

Tematica: Vivero "La Encantada"

En este archivo: rutas relativas vs absolutas, como Python busca
archivos, y la diferencia entre rutas usadas para imports y rutas
usadas para abrir archivos.
"""

import os
from pathlib import Path


# -----------------------------------------------------------------------
# 1. Ruta absoluta vs ruta relativa
# -----------------------------------------------------------------------
# Una ruta ABSOLUTA describe la ubicacion completa de un archivo desde
# la raiz del sistema de archivos, por ejemplo:
#   C:\Users\Victor\parcial_3-IA\03-python-practico\datos\plantas.csv
#
# Una ruta RELATIVA describe la ubicacion de un archivo tomando como
# referencia el directorio "actual" desde donde se ejecuta el
# programa, por ejemplo:
#   datos/plantas.csv
#
# El problema de las rutas relativas es que dependen de desde DONDE se
# ejecute el script. Si alguien corre el programa desde una carpeta
# distinta, una ruta relativa como "datos/plantas.csv" puede dejar de
# encontrarse, aunque el archivo no se haya movido de lugar.


def mostrar_directorio_actual():
    # os.getcwd() devuelve el directorio de trabajo actual: la carpeta
    # desde la cual se invoco el interprete de Python, que no siempre
    # coincide con la carpeta donde vive este archivo .py.
    directorio_actual = os.getcwd()
    print(f"Directorio de trabajo actual (cwd): {directorio_actual}")
    return directorio_actual


def mostrar_ubicacion_de_este_archivo():
    # __file__ es una variable especial que contiene la ruta del
    # archivo .py que se esta ejecutando. Path(__file__).resolve()
    # la convierte en una ruta absoluta, sin importar desde donde se
    # haya lanzado el programa.
    ruta_este_archivo = Path(__file__).resolve()
    print(f"Ubicacion absoluta de este script: {ruta_este_archivo}")
    return ruta_este_archivo


def construir_ruta_confiable_a_datos():
    # La forma mas segura de referirse a un archivo dentro del
    # proyecto es construir la ruta a partir de __file__, en lugar de
    # asumir cual es el directorio de trabajo actual. Asi el script
    # funciona sin importar desde donde se ejecute.
    carpeta_de_este_archivo = Path(__file__).resolve().parent
    ruta_csv = carpeta_de_este_archivo / "datos" / "plantas.csv"
    print(f"Ruta confiable al CSV de plantas: {ruta_csv}")
    print(f"Existe ese archivo?: {ruta_csv.exists()}")
    return ruta_csv


# -----------------------------------------------------------------------
# 2. Rutas para imports vs rutas para abrir archivos
# -----------------------------------------------------------------------
# Estos dos conceptos usan "rutas", pero son cosas distintas:
#
# a) Rutas para IMPORTS (import mi_paquete.mi_modulo): Python las
#    busca recorriendo una lista de carpetas llamada sys.path (que
#    incluye la carpeta del script principal, la carpeta de la
#    libreria estandar, y las carpetas donde pip instala paquetes).
#    Los imports usan puntos como separador (paquete.submodulo), NO
#    barras, y nunca llevan extension ".py" al escribirlos.
#
# b) Rutas para ABRIR ARCHIVOS (open("datos/plantas.csv")): estas SI
#    son rutas de sistema de archivos "normales", con barras (/ o \) y
#    con extension, y se resuelven segun el directorio de trabajo
#    actual o segun una ruta absoluta que nosotros construyamos.
#
# Es un error comun mezclar estos dos mundos, por ejemplo intentar
# usar puntos en una ruta de archivo, o esperar que open() busque en
# las mismas carpetas donde Python busca modulos para importar.

import sys


def mostrar_algunas_rutas_de_busqueda_de_modulos():
    print("Algunas carpetas donde Python busca modulos para importar (sys.path):")
    for carpeta in sys.path[:3]:
        print(f"  - {carpeta if carpeta else '(carpeta del script actual)'}")


if __name__ == "__main__":
    mostrar_directorio_actual()
    mostrar_ubicacion_de_este_archivo()
    construir_ruta_confiable_a_datos()
    mostrar_algunas_rutas_de_busqueda_de_modulos()
