import pandas as pd
import numpy as np

def datos_productos():
    datos_productos = {
        'Producto': ['Laptop', 'Smartphone', 'Tablet'],
        'Precio': [1200, 800, 450],
        'Categoria': ['Electrónicos', 'Electrónicos', 'Electrónicos']
    }
    df_productos = pd.DataFrame(datos_productos)
    print("DataFrame de Productos:")
    print(df_productos)
    print("-" * 30)
    print("Columna 'Precio':")
    print(df_productos['Precio'])
    print("-" * 30)
    print("Información del DataFrame:")
    df_productos.info()

datos_productos()