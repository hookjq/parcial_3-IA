"""
Modulo 03 - Python practico
Archivo: estructura_proyecto.py

Tematica: Vivero "La Encantada"

Este archivo es principalmente explicativo: comentarios sobre como
organizar las carpetas de un proyecto de Python "de verdad", tomando
como ejemplo el sistema de gestion del vivero.
"""

# -----------------------------------------------------------------------
# Por que organizar un proyecto en carpetas?
# -----------------------------------------------------------------------
# Cuando un proyecto crece mas alla de un par de archivos sueltos, es
# importante separar responsabilidades para que sea facil encontrar
# las cosas y para que el codigo no dependa de "donde estemos parados"
# al momento de ejecutarlo.
#
# Una estructura tipica para el sistema del vivero podria verse asi:
#
#   sistema_vivero/
#   |-- datos/                  <- archivos de entrada (CSV, JSON, etc.)
#   |     |-- plantas.csv
#   |     |-- clientes.csv
#   |
#   |-- output/                 <- resultados generados por el programa
#   |     |-- reporte_inventario.json
#   |
#   |-- vivero/                 <- codigo fuente del proyecto (modulos)
#   |     |-- auxiliares.py
#   |     |-- inventario.py
#   |     |-- ventas.py
#   |
#   |-- main.py                 <- script principal que orquesta todo
#   |-- README.md
#   |-- requirements.txt        <- lista de paquetes externos necesarios
#
# Ideas clave de esta organizacion:
#
# 1. "datos/" contiene los archivos de ENTRADA. Nunca deberiamos
#    modificar estos archivos desde el codigo: los leemos, pero no los
#    sobreescribimos, para poder volver a correr el programa las veces
#    que sea necesario con los mismos datos originales.
#
# 2. "output/" contiene los archivos de SALIDA que el programa genera
#    (reportes, resultados, graficos). Esta carpeta se puede borrar y
#    volver a generar sin perder nada importante, porque todo su
#    contenido se puede recrear ejecutando el programa de nuevo.
#
# 3. El codigo fuente se separa por responsabilidad: un archivo para
#    funciones auxiliares reutilizables, otro para la logica de
#    inventario, otro para la logica de ventas, etc. Esto evita tener
#    un unico archivo gigante con todo mezclado.
#
# 4. Un script principal (por ejemplo "main.py") es el punto de
#    entrada del programa: es el archivo que uno ejecuta, y que a su
#    vez importa y usa las funciones de los demas modulos.
#
# En este proyecto educativo, cada carpeta numerada (01-funciones,
# 02-herramientas-externas, etc.) cumple el rol de un "modulo" de
# aprendizaje independiente, y dentro del modulo 03 encontramos una
# mini version de esa estructura: la carpeta "datos/" con el archivo
# "plantas.csv" que usan trabajando_con_archivos.py y otros ejemplos.


def mostrar_estructura_recomendada():
    # Una funcion simple que imprime en pantalla el arbol de carpetas
    # descrito arriba, para dejar el archivo ejecutable de principio a
    # fin sin errores, ademas de servir como referencia rapida.
    estructura = [
        "sistema_vivero/",
        "  datos/",
        "    plantas.csv",
        "    clientes.csv",
        "  output/",
        "    reporte_inventario.json",
        "  vivero/",
        "    auxiliares.py",
        "    inventario.py",
        "    ventas.py",
        "  main.py",
        "  README.md",
        "  requirements.txt",
    ]
    for linea in estructura:
        print(linea)


if __name__ == "__main__":
    mostrar_estructura_recomendada()
