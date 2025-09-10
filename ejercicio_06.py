import pandas as pd
import numpy as np

def crear_libros():
    datos_libros = [
        ['Cien años de soledad', 'Gabriel García Márquez', 1967],
        ['1984', 'George Orwell', 1949],
        ['Don Quijote de la Mancha', 'Miguel de Cervantes', 1605],
        ['El principito', 'Antoine de Saint-Exupéry', 1943]
    ]
    nombres_columnas = ['Titulo', 'Autor', 'Año']
    df_libros = pd.DataFrame(datos_libros, columns=nombres_columnas)
    print("DataFrame de Libros:")
    print(df_libros)
    print("\n" + "-" * 30 + "\n")
    print("Dimensiones del DataFrame (filas, columnas):")
    print(df_libros.shape)

crear_libros()