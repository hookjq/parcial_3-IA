# Parcial 3 - IA: Fundamentos de Python con el Vivero "La Encantada"

Este proyecto es un parcial universitario que repasa los fundamentos
de Python (funciones, herramientas externas, buenas practicas,
manejo de errores y clases) a traves de una sola tematica consistente:
el sistema de gestion de un vivero de plantas llamado **"La
Encantada"**.

Todos los ejemplos, datos y comentarios fueron escritos especificamente
para este proyecto y giran en torno al mismo negocio imaginario: un
vivero que vende plantas de interior y exterior, gestiona su
inventario, consulta el clima para decidir el riego, y registra sus
ventas.

## Como ejecutar los archivos

Cada archivo `.py` es independiente y se puede ejecutar directamente:

```bash
python 01-funciones/definiendo_funciones.py
```

Requisitos:

- Python 3.10 o superior.
- El paquete externo `requests`, usado unicamente en
  `02-herramientas-externas/trabajando_con_apis.py`:

  ```bash
  pip install requests
  ```

El resto de los archivos solo usan la libreria estandar de Python
(`math`, `random`, `datetime`, `csv`, `json`, `os`, `pathlib`, `sys`).

## Estructura del proyecto

### 01-funciones/

Introduccion a las funciones en Python.

- `definiendo_funciones.py`: que es una funcion, sintaxis basica,
  buenas practicas de nombres, variables locales vs globales, y por
  que evitar la palabra clave `global`.
- `parametros.py`: funciones con y sin parametros, multiples
  parametros, valores por defecto, argumentos con nombre (keyword
  arguments) y errores comunes al llamarlas.
- `valores_de_retorno.py`: diferencia entre `print` y `return`, como
  usar un valor retornado, como retornar multiples valores, funciones
  sin `return`, y errores comunes relacionados.

### 02-herramientas-externas/

Como usar modulos, paquetes externos, APIs y datos tabulares.

- `importar_paquetes.py`: como importar modulos de la libreria
  estandar y paquetes externos, instalacion con `pip`, y alias de
  import (`import ... as ...`).
- `trabajando_con_apis.py`: peticion HTTP real con `requests` a la API
  publica y gratuita de Open-Meteo, para consultar el clima y decidir
  si hay que regar las plantas de exterior del vivero.
- `trabajando_con_datos.py`: procesamiento de datos tabulares usando
  una lista de diccionarios (sin dependencias externas), con
  operaciones como filtrar, ordenar y calcular totales/promedios sobre
  el inventario de plantas.

### 03-python-practico/

Buenas practicas para organizar un proyecto real.

- `estructura_proyecto.py`: comentarios sobre como organizar las
  carpetas de un proyecto de Python (`datos/`, `output/`, script
  principal, modulos).
- `rutas_python.py`: rutas relativas vs absolutas, como Python busca
  archivos, y la diferencia entre rutas para imports y rutas para
  abrir archivos.
- `trabajando_con_archivos.py`: lee `datos/plantas.csv`, calcula un
  reporte del inventario y guarda el resultado como JSON.
- `organizando_codigo.py`: ejemplo de como extraer funciones
  reutilizables a un archivo aparte e importarlas.
- `auxiliares.py`: funciones auxiliares (formateo de precios,
  descuentos, clasificacion de stock) usadas por
  `organizando_codigo.py`.
- `datos/plantas.csv`: datos de ejemplo (inventados) del inventario de
  plantas del vivero.

### 04-manejo-de-errores/

Manejo de errores con `try`/`except`.

- `try_except.py`: sintaxis basica de `try`/`except` y captura de
  excepciones especificas.
- `errores_comunes.py`: ejemplos de errores tipicos
  (`ZeroDivisionError`, `KeyError`, `ValueError`, `IndexError`,
  `TypeError`) y como manejarlos.
- `manejo_de_errores.py`: uso de `else`/`finally`, y como lanzar
  excepciones propias con `raise` (incluye una excepcion personalizada,
  `StockInsuficienteError`).

### 05-clases/

Programacion orientada a objetos basica.

- `primera_clase.py`: definicion de una clase simple (`Planta`), el
  metodo `__init__`, atributos y un metodo de instancia.
- `metodos_atributos.py`: metodos de instancia que modifican el estado
  del objeto, y atributos con valores por defecto.
- `herencia.py`: una clase base (`Planta`) y una clase hija
  (`PlantaFloreciente`) que hereda de ella y sobreescribe un metodo.
- `cuando_usar.py`: comentarios y ejemplos sobre cuando conviene usar
  una clase y cuando basta con funciones sueltas.
