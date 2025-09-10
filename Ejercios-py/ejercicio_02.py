import pandas as pd
import numpy as np

def crear_calificaciones():
    calificaciones = pd.Series([85, 92, 78], index=['Matemáticas', 'Ciencias', 'Historia'])
    print("Serie con índices personalizados:")
    print(calificaciones)
    print("-" * 30)
    print("Calificación de 'Ciencias':")
    print(calificaciones['Ciencias'])
    print("-" * 30)
    print("Información de la Serie:")
    print(f"Tipo de datos: {calificaciones.dtype}")
    print(f"Cantidad de elementos: {calificaciones.size}")
    print("-" * 30)
    suma_calificaciones = calificaciones.sum()
    promedio_calificaciones = calificaciones.mean()
    print("Estadísticas básicas:")
    print(f"Suma total de calificaciones: {suma_calificaciones}")
    print(f"Promedio de calificaciones: {promedio_calificaciones:.2f}")
    print("-" * 30)

crear_calificaciones()