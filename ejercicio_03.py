import pandas as pd
import numpy as np

def operaciones_series():
    precios = pd.Series([100, 150, 200])
    descuentos = pd.Series([10, 20, 15])
    print("Precios originales:")
    print(precios)
    print("\nDescuentos:")
    print(descuentos)
    print("-" * 30)
    precios_con_descuento = precios - descuentos
    print("Precios después de aplicar descuentos (precios - descuentos):")
    print(precios_con_descuento)
    print("-" * 30)
    precios_con_iva = precios * 1.16
    print("Precios con IVA (precios * 1.16):")
    print(precios_con_iva)
    print("-" * 30)
    print("Operaciones elemento por elemento:")
    print(f"precios[0] - descuentos[0] = {precios[0] - descuentos[0]}")
    print(f"precios[1] - descuentos[1] = {precios[1] - descuentos[1]}")
    print(f"precios[2] - descuentos[2] = {precios[2] - descuentos[2]}")
    print("\n")
    print(f"precios[0] * 1.16 = {precios[0] * 1.16}")
    print(f"precios[1] * 1.16 = {precios[1] * 1.16}")
    print(f"precios[2] * 1.16 = {precios[2] * 1.16}")

operaciones_series()