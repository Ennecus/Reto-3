import json
from datetime import datetime


# ---------- CARGA Y GUARDADO DE DATOS ----------

def fn_CargarDatos_lst(archivo_str):
    # Carga una lista desde un archivo JSON.
    try:
        with open(archivo_str, "r", encoding="utf-8") as fichero_file:
            datos_lst = json.load(fichero_file)

            if isinstance(datos_lst, list):
                return datos_lst

            print("El archivo no contiene una lista.")
            return []

    except FileNotFoundError:
        print("No existe " + archivo_str + ". Se empieza con una lista vacia.")
        return []
    except json.JSONDecodeError:
        print("El archivo JSON esta danado o tiene un formato incorrecto.")
        return []