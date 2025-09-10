import pandas as pd
import csv
import os

def cursos_csv():
    nombre_archivo = 'cursos.csv'
    datos_cursos = [
        ['Python para Datos', 'Ana Gómez', '40 horas'],
        ['Machine Learning', 'Luis Pérez', '60 horas'],
        ['Análisis de Datos', 'Sofía Ramírez', '30 horas']
    ]
    try:
        with open(nombre_archivo, 'w', newline='', encoding='utf-8') as archivo_csv:
            writer = csv.writer(archivo_csv)
            writer.writerow(['curso', 'instructor', 'duracion'])
            writer.writerows(datos_cursos)
        print(f"Archivo '{nombre_archivo}' creado y llenado con éxito.\n")
    except IOError as e:
        print(f"Error al escribir en el archivo: {e}")
        return
    try:
        df_cursos = pd.read_csv(nombre_archivo)
        print("DataFrame de Cursos:")
        print(df_cursos)
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no se encontró.")
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")

cursos_csv()