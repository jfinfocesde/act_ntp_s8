import pandas as pd
import numpy as np

def generar_ventas():
    ventas = pd.Series([150, 200, 180, 220, 175, 190, 165], 
                      index=['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo'])
    print("Ventas diarias:")
    print(ventas)
    print("-" * 30)

    print("Ventas índice 3:")
    print(ventas[3])
    print("-" * 30)

    promedio_ventas = ventas.mean()
    print("Promedio de ventas diarias:")
    print(f"${promedio_ventas:.2f}")
    print("-" * 30)

    ventas_ordenadas = ventas.sort_values()
    print("Ventas ordenadas de menor a mayor:")
    print(ventas_ordenadas)
    print("-" * 30)

generar_ventas()