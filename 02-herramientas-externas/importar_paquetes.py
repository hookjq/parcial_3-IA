"""
Modulo 02 - Herramientas externas
Archivo: importar_paquetes.py

Tematica: Vivero "La Encantada"

En este archivo: como importar modulos y paquetes (de la libreria
estandar y externos), instalacion con pip, y alias de import.
"""

# -----------------------------------------------------------------------
# 1. Que es un modulo / un paquete?
# -----------------------------------------------------------------------
# Un MODULO es simplemente un archivo .py con codigo (funciones, clases,
# variables) que podemos reutilizar en otro archivo.
# Un PAQUETE es una coleccion de modulos organizados en carpetas.
#
# Python ya trae muchos modulos incorporados (la "libreria estandar"),
# como math, random, datetime, csv, json, os. Para usarlos no hace
# falta instalar nada, solo importarlos con la palabra clave "import".

import math
import random
from datetime import date


# -----------------------------------------------------------------------
# 2. Modulos externos: instalacion con pip
# -----------------------------------------------------------------------
# Ademas de la libreria estandar, existen miles de paquetes creados por
# la comunidad que no vienen incluidos con Python. Para poder usarlos
# primero hay que instalarlos con "pip" (el gestor de paquetes de
# Python), desde la terminal:
#
#   pip install requests
#   pip install pandas
#
# Una vez instalados, se importan igual que los modulos de la libreria
# estandar. En este proyecto usamos el paquete externo "requests" en
# el archivo trabajando_con_apis.py, para hacer peticiones HTTP.
import requests


# -----------------------------------------------------------------------
# 3. Alias de import (import ... as ...)
# -----------------------------------------------------------------------
# Se puede importar un modulo y darle un nombre mas corto (un "alias")
# con la palabra clave "as". Esto es muy comun con paquetes que tienen
# nombres largos, por ejemplo "import pandas as pd".
import random as aleatorio  # mismo modulo "random", con otro nombre


def generar_codigo_planta():
    # Usamos el modulo "random" para generar un identificador simple
    # para una nueva planta que llega al vivero.
    numero = random.randint(1000, 9999)
    return f"PLANTA-{numero}"


def generar_codigo_planta_con_alias():
    # Exactamente lo mismo, pero usando el alias "aleatorio" en vez
    # de "random". Ambos apuntan al mismo modulo.
    numero = aleatorio.randint(1000, 9999)
    return f"PLANTA-{numero}"


def calcular_diagonal_terreno(largo_metros, ancho_metros):
    # Usamos el modulo "math" para calcular la diagonal de un terreno
    # rectangular donde se van a sembrar plantas (teorema de Pitagoras).
    return math.sqrt(largo_metros ** 2 + ancho_metros ** 2)


def calcular_dias_desde_siembra(fecha_siembra):
    # Usamos "date" (importado directamente con "from datetime import date")
    # para saber cuantos dias han pasado desde que se sembro una planta.
    hoy = date.today()
    dias_transcurridos = (hoy - fecha_siembra).days
    return dias_transcurridos


if __name__ == "__main__":
    print("Codigo generado:", generar_codigo_planta())
    print("Codigo generado (con alias):", generar_codigo_planta_con_alias())

    diagonal = calcular_diagonal_terreno(6, 4)
    print(f"Diagonal del terreno de siembra: {diagonal:.2f} metros")

    fecha_de_siembra = date(2026, 5, 1)
    dias = calcular_dias_desde_siembra(fecha_de_siembra)
    print(f"Dias desde la siembra: {dias}")

    # Confirmamos que el paquete externo "requests" quedo bien instalado
    # y disponible (lo usaremos de verdad en trabajando_con_apis.py).
    print(f"Paquete externo 'requests' importado correctamente, version {requests.__version__}")
