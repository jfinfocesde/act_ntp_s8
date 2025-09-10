import pandas as pd
import numpy as np

def dataframe_numpy():
    ventas_trimestrales = np.array([
        [150, 180, 210],
        [160, 195, 220],
        [170, 205, 235],
        [180, 215, 250]
    ])
    nombres_columnas = ['Q1', 'Q2', 'Q3']
    df_ventas = pd.DataFrame(ventas_trimestrales, columns=nombres_columnas)
    print("DataFrame de Ventas Trimestrales:")
    print(df_ventas)
    print("\n" + "-" * 30 + "\n")
    print("Tipos de datos del DataFrame:")
    print(df_ventas.dtypes)

dataframe_numpy()