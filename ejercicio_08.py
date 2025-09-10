import pandas as pd
import json
import os

def vehiculos_json():
    nombre_archivo = 'vehiculos.json'
    datos_vehiculos = [
        {"marca": "Toyota", "modelo": "Corolla", "año": 2020},
        {"marca": "Honda", "modelo": "Civic", "año": 2021},
        {"marca": "Ford", "modelo": "Mustang", "año": 2022},
        {"marca": "Tesla", "modelo": "Model 3", "año": 2023}
    ]
    try:
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo_json:
            json.dump(datos_vehiculos, archivo_json, indent=4)
        print(f"Archivo '{nombre_archivo}' creado y guardado con éxito.\n")
    except IOError as e:
        print(f"Error al escribir en el archivo JSON: {e}")
        return
    try:
        df_vehiculos = pd.read_json(nombre_archivo)
        print("DataFrame de Vehículos:")
        print(df_vehiculos)
        print("\n" + "-" * 30 + "\n")
        print("Tipos de datos del DataFrame:")
        print(df_vehiculos.dtypes)
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no se encontró.")
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")

vehiculos_json()