"""
Modulo 02 - Herramientas externas
Archivo: trabajando_con_apis.py

Tematica: Vivero "La Encantada"

En este archivo: como hacer una peticion HTTP simple con el paquete
"requests" y como leer una respuesta en formato JSON.

Caso de uso: el vivero quiere saber si va a llover hoy en la ciudad
donde esta ubicado, para decidir si es necesario regar las plantas de
exterior o si la lluvia se va a encargar de eso.

Usamos la API publica y gratuita de Open-Meteo (https://open-meteo.com),
que no requiere registro ni llave de acceso (API key), lo cual la hace
ideal para practicar.
"""

import requests

# Coordenadas aproximadas de Bogota, la ciudad donde esta ubicado
# nuestro vivero "La Encantada".
LATITUD_VIVERO = 4.71
LONGITUD_VIVERO = -74.07

URL_API_CLIMA = "https://api.open-meteo.com/v1/forecast"


def consultar_clima_actual(latitud, longitud):
    """
    Hace una peticion GET a la API de Open-Meteo y devuelve un
    diccionario de Python con la informacion del clima actual,
    o None si la peticion no pudo completarse.

    Nota: el manejo de errores en detalle (try/except) se explica a
    fondo en el modulo 04. Aqui usamos una version basica solo para
    que el programa no se detenga si no hay conexion a internet.
    """
    parametros = {
        "latitude": latitud,
        "longitude": longitud,
        "current": "precipitation,temperature_2m",
    }

    try:
        respuesta = requests.get(URL_API_CLIMA, params=parametros, timeout=10)
        respuesta.raise_for_status()  # lanza un error si el status no es 200 OK
    except requests.exceptions.RequestException as error:
        print(f"No se pudo consultar el clima (usaremos un valor de respaldo): {error}")
        return None

    # .json() convierte el texto de la respuesta (en formato JSON) en
    # estructuras nativas de Python: diccionarios y listas.
    datos_clima = respuesta.json()
    return datos_clima


def decidir_si_regar_plantas(datos_clima):
    # Leemos el diccionario JSON como cualquier diccionario de Python:
    # accedemos a sus llaves anidadas con corchetes.
    if datos_clima is None:
        print("Sin datos de clima disponibles: se recomienda regar manualmente por precaucion.")
        return True

    precipitacion_mm = datos_clima["current"]["precipitation"]
    temperatura = datos_clima["current"]["temperature_2m"]

    print(f"Temperatura actual: {temperatura} grados C")
    print(f"Precipitacion actual: {precipitacion_mm} mm")

    if precipitacion_mm > 0:
        print("Esta lloviendo: no es necesario regar las plantas de exterior hoy.")
        return False
    else:
        print("No esta lloviendo: hay que regar las plantas de exterior hoy.")
        return True


if __name__ == "__main__":
    datos_clima = consultar_clima_actual(LATITUD_VIVERO, LONGITUD_VIVERO)
    hay_que_regar = decidir_si_regar_plantas(datos_clima)
    print(f"Resultado final -> hay que regar hoy: {hay_que_regar}")
