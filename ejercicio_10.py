import pandas as pd
import requests

def consumir_api():
    url = "https://playground.mockoon.com/users"
    print("Realizando petición a la API...")
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print("Petición exitosa. Convirtiendo a DataFrame...")
            data = response.json()
            df_users = pd.DataFrame(data)
            print("\nPrimeras 5 filas del DataFrame:")
            print(df_users.head())
            print("-" * 30)
            print("\nInformación del DataFrame:")
            df_users.info()
        else:
            print(f"Error en la petición. Código de estado: {response.status_code}")
            print(f"Mensaje de error: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

consumir_api()