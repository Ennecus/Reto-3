import json
from datetime import datetime


# Carga y guardado de datos

def fn_CargarDatos_lst(archivo_str):
    """Carga una lista desde un archivo JSON.

    Args:
        archivo_str: Ruta del archivo JSON.

    Returns:
        Lista con los datos o una lista vacia si hay error.

    Raises:
        Ninguna.
    """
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

def fn_GuardarDatos_vo(lista_lst, archivo_str):
    """Guarda una lista en un archivo JSON.

    Args:
        lista_lst: Lista de datos a guardar.
        archivo_str: Ruta del archivo JSON.

    Returns:
        None.

    Raises:
        Ninguna.
    """
    try:
        with open(archivo_str, "w", encoding="utf-8") as fichero_file:
            json.dump(lista_lst, fichero_file, indent=4, ensure_ascii=False)
    except OSError as error:
        print("No se han podido guardar los datos: " + str(error))

def fn_ExportarInforme_vo(componentes_lst):
    """Exporta los componentes a un archivo de texto.

    Args:
        componentes_lst: Lista de componentes.

    Returns:
        None.

    Raises:
        KeyError: Si falta alguna clave en un componente.
    """
    try:
        with open("informe_componentes.txt", "w", encoding="utf-8") as fichero_file:
            fichero_file.write("INFORME DE COMPONENTES DE FABRICA\n")
            fichero_file.write("=" * 50 + "\n\n")

            if len(componentes_lst) == 0:
                fichero_file.write("No hay componentes registrados.\n")
            else:
                for componente_dict in componentes_lst:
                    fichero_file.write(
                        "Codigo: " + componente_dict["codigo"] + "\n"
                        + "Nombre: " + componente_dict["nombre"] + "\n"
                        + "Cantidad: " + str(componente_dict["cantidad"]) + "\n"
                        + "Calidad: " + componente_dict["calidad"] + "\n"
                        + "Estacion: " + componente_dict["estacion"] + "\n"
                        + "Estado de estacion: " + componente_dict["estado_estacion"] + "\n"
                        + "Operador: " + componente_dict["operador"] + "\n"
                        + "Fecha: " + componente_dict["fecha"] + "\n"
                        + "-" * 50 + "\n"
                    )

        print("Informe guardado en informe_componentes.txt.")
    except OSError as error:
        print("No se ha podido crear el informe: " + str(error))

# Busqueda y validaciones

def fn_BuscarComponente_dict(componentes_lst, codigo_str):
    """Busca un componente por su codigo.

    Args:
        componentes_lst: Lista de componentes.
        codigo_str: Codigo del componente a buscar.

    Returns:
        Diccionario del componente o None si no existe.

    Raises:
        KeyError: Si falta la clave codigo.
    """
    for componente_dict in componentes_lst:
        if componente_dict["codigo"].lower() == codigo_str.lower():
            return componente_dict
    return None

def fn_FechaValida_bo(fecha_str):
    """Comprueba si la fecha tiene el formato DD-MM-YYYY HH:MM.

    Args:
        fecha_str: Cadena con la fecha y hora.

    Returns:
        True si es valida, False si no lo es.

    Raises:
        TypeError: Si fecha_str no es una cadena.
    """
    try:
        datetime.strptime(fecha_str, "%d-%m-%Y %H:%M")
        return True
    except ValueError:
        return False


def fn_PedirFecha_str():
    """Pide una fecha por consola hasta que sea valida.

    Args:
        Ninguno.

    Returns:
        Fecha valida en formato DD-MM-YYYY HH:MM.

    Raises:
        Ninguna.
    """
    while True:
        fecha_str = input("Fecha y hora (DD-MM-YYYY HH:MM): ").strip()
        if fn_FechaValida_bo(fecha_str):
            return fecha_str
        print("Fecha no valida. Usa DD-MM-YYYY HH:MM.")


#Consultar componentes
def fn_MostrarComponentes_vo(componentes_lst):
    """Muestra los componentes registrados por consola.

    Args:
        componentes_lst: Lista de componentes.

    Returns:
        None.

    Raises:
        KeyError: Si falta alguna clave en un componente.
    """
    if len(componentes_lst) == 0:
        print("No hay componentes registrados.")
        return

    for componente_dict in componentes_lst:
        print(
            componente_dict["codigo"] + " | "
            + componente_dict["nombre"] + " | "
            + "Cantidad: " + str(componente_dict["cantidad"]) + " | "
            + componente_dict["calidad"] + " | "
            + componente_dict["estacion"]
        )

def fn_BuscarComponente_vo(componentes_lst):
    """Busca y muestra componentes por codigo o parte del nombre.

    Args:
        componentes_lst: Lista de componentes.

    Returns:
        None.

    Raises:
        KeyError: Si falta alguna clave en un componente.
    """
    consulta_str = input("Introduce un codigo o parte del nombre: ").strip().lower()

    if consulta_str == "":
        print("La busqueda no puede estar vacia.")
        return

    encontrado_bo = False

    for componente_dict in componentes_lst:
        if (consulta_str == componente_dict["codigo"].lower()
                or consulta_str in componente_dict["nombre"].lower()):
            print("\nCodigo: " + componente_dict["codigo"])
            print("Nombre: " + componente_dict["nombre"])
            print("Cantidad: " + str(componente_dict["cantidad"]))
            print("Calidad: " + componente_dict["calidad"])
            print("Estacion: " + componente_dict["estacion"])
            print("Estado de estacion: " + componente_dict["estado_estacion"])
            print("Operador: " + componente_dict["operador"])
            print("Fecha: " + componente_dict["fecha"])
            print("Observaciones: " + componente_dict["observaciones"])
            encontrado_bo = True

    if not encontrado_bo:
        print("No se ha encontrado ningun componente.")



def fn_CambiarEstadoEstacion_bo(componentes_lst, historial_lst):
    """Cambia el estado de la estacion de un componente y lo anota en el historial.

    Args:
        componentes_lst: Lista de componentes.
        historial_lst: Lista del historial de movimientos.

    Returns:
        True si se actualizo el estado, False si no.

    Raises:
        KeyError: Si falta alguna clave necesaria.
    """
    codigo_str = input("Codigo del componente: ").strip()
    componente_dict = fn_BuscarComponente_dict(componentes_lst, codigo_str)

    if componente_dict is None:
        print("No existe ningun componente con ese codigo.")
        return False

    print("\nNuevo estado de la estacion:")
    print("1) Operativa")
    print("2) Funcionamiento precario")
    print("3) Fuera de linea")
    opcion_str = input("Elige una opcion: ").strip()

    match opcion_str:
        case "1":
            nuevo_estado_str = "Operativa"
        case "2":
            nuevo_estado_str = "Funcionamiento precario"
        case "3":
            nuevo_estado_str = "Fuera de linea"
        case _:
            print("Opcion no valida.")
            return False

    operador_str = input("Nombre del operador: ").strip()
    if operador_str == "":
        print("El operador no puede estar vacio.")
        return False

    fecha_str = fn_PedirFecha_str()
    estado_anterior_str = componente_dict["estado_estacion"]
    componente_dict["estado_estacion"] = nuevo_estado_str

    historial_lst.append({
        "codigo": componente_dict["codigo"],
        "accion": "Cambio de estado de estacion",
        "cantidad": 0,
        "operador": operador_str,
        "fecha": fecha_str,
        "calidad": estado_anterior_str + " -> " + nuevo_estado_str
    })

    print("Estado de la estacion actualizado.")
    return True


def fn_MostrarHistorial_vo(historial_lst):
    """Muestra el historial de movimientos por consola.

    Args:
        historial_lst: Lista del historial de movimientos.

    Returns:
        None.

    Raises:
        KeyError: Si falta alguna clave en un movimiento.
    """
    if len(historial_lst) == 0:
        print("No hay movimientos registrados.")
        return

    for movimiento_dict in historial_lst:
        print(
            movimiento_dict["fecha"] + " | "
            + movimiento_dict["codigo"] + " | "
            + movimiento_dict["accion"] + " | "
            + "Cantidad: " + str(movimiento_dict["cantidad"]) + " | "
            + movimiento_dict["operador"] + " | "
            + movimiento_dict["calidad"]
        )

def fn_RegistrarComponente_bo(componentes_lst):
    print("\n===== REGISTRAR COMPONENTE =====")

    codigo_str = input("Codigo del componente: ").strip()

    if codigo_str == "":
        print("El codigo no puede estar vacio.")
        return False

    if fn_BuscarComponente_dict(componentes_lst, codigo_str) is not None:
        print("Ya existe un componente con ese codigo.")
        return False

    nombre_str = input("Nombre del componente: ").strip()

    if nombre_str == "":
        print("El nombre no puede estar vacio.")
        return False

    while True:
        cantidad_str = input("Cantidad: ").strip()
        try:
            cantidad_int = int(cantidad_str)
            if cantidad_int < 0:
                print("La cantidad no puede ser negativa.")
            else:
                break
        except ValueError:
            print("Introduce una cantidad numerica.")

    calidad_str = input("Calidad del componente: ").strip()
    estacion_str = input("Estacion: ").strip()

    print("\nEstado de la estacion:")
    print("1) Operativa")
    print("2) Funcionamiento precario")
    print("3) Fuera de linea")

    opcion_str = input("Elige una opcion: ").strip()

    match opcion_str:
        case "1":
            estado_estacion_str = "Operativa"
        case "2":
            estado_estacion_str = "Funcionamiento precario"
        case "3":
            estado_estacion_str = "Fuera de linea"
        case _:
            print("Opcion no valida.")
            return False

    operador_str = input("Nombre del operador: ").strip()

    if operador_str == "":
        print("El operador no puede estar vacio.")
        return False

    fecha_str = fn_PedirFecha_str()
    observaciones_str = input("Observaciones: ").strip()

    componente_dict = {
        "codigo": codigo_str,
        "nombre": nombre_str,
        "cantidad": cantidad_int,
        "calidad": calidad_str,
        "estacion": estacion_str,
        "estado_estacion": estado_estacion_str,
        "operador": operador_str,
        "fecha": fecha_str,
        "observaciones": observaciones_str
    }

    componentes_lst.append(componente_dict)

    print("Componente registrado correctamente.")
    return True

def fn_Main_vo():
    """Ejecuta el menu principal del programa.

    Args:
        Ninguno.

    Returns:
        None.

    Raises:
        Ninguna.
    """
    archivo_componentes_str = "componentes.json"
    archivo_historial_str = "historial_produccion.json"

    componentes_lst = fn_CargarDatos_lst(archivo_componentes_str)
    historial_lst = fn_CargarDatos_lst(archivo_historial_str)

    while True:
        print("\n===== CONTROL DE COMPONENTES DE FABRICA =====")
        print("1) Mostrar componentes e inventario")
        print("2) Buscar componente")
        print("3) Registrar componentes")
        print("4) Cambiar estado de una estacion")
        print("5) Mostrar historial de produccion")
        print("6) Exportar informe TXT")
        print("7) Guardar y salir")

        opcion_str = input("Elige una opcion: ").strip()

        match opcion_str:
            case "1":
                fn_MostrarComponentes_vo(componentes_lst)

            case "2":
                fn_BuscarComponente_vo(componentes_lst)

            case "3":
                registrado_bo = fn_RegistrarComponente_bo(componentes_lst)
                if registrado_bo:
                    fn_GuardarDatos_vo(componentes_lst, archivo_componentes_str)

            case "4":
                cambiado_bo = fn_CambiarEstadoEstacion_bo(
                    componentes_lst, historial_lst
                )
                if cambiado_bo:
                    fn_GuardarDatos_vo(componentes_lst, archivo_componentes_str)
                    fn_GuardarDatos_vo(historial_lst, archivo_historial_str)

            case "5":
                fn_MostrarHistorial_vo(historial_lst)

            case "6":
                fn_ExportarInforme_vo(componentes_lst)

            case "7":
                fn_GuardarDatos_vo(componentes_lst, archivo_componentes_str)
                fn_GuardarDatos_vo(historial_lst, archivo_historial_str)
                print("Datos guardados. Hasta luego.")
                break

            case _:
                print("Opcion no valida. Elige una opcion del menu.")


# Esta llamada inicia el programa.
if __name__ == "__main__":
    fn_Main_vo()