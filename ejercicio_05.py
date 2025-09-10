import pandas as pd

def crear_empleados():
    lista_empleados = [
        {'empleado': 'Ana', 'salario': 50000, 'departamento': 'Ventas'},
        {'empleado': 'Luis', 'salario': 60000, 'departamento': 'Marketing'},
        {'empleado': 'Sofía', 'salario': 55000, 'departamento': 'Ventas'},
        {'empleado': 'Pedro', 'salario': 75000, 'departamento': 'TI'}
    ]
    df_empleados = pd.DataFrame(lista_empleados)
    print("DataFrame de Empleados:")
    print(df_empleados)
    print("\n" + "-" * 30 + "\n")
    print("Fila del primer empleado:")
    print(df_empleados.iloc[0])
    print("\n" + "-" * 30 + "\n")
    print("Filas del primer y tercer empleado:")
    print(df_empleados.iloc[[0, 2]])

crear_empleados()