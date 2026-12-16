# Control de componentes de fábrica

Programa de consola en Python para consultar componentes de una fábrica, buscar registros, cambiar el estado de una estación y consultar el historial de cambios. También permite exportar un informe de componentes a texto.

## Requisitos

- Python 3.10 o posterior.
- No necesita instalar paquetes: solo utiliza módulos incluidos en Python (`json` y `datetime`).

## Cómo ejecutarlo

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
python reto3.py
```

El programa muestra un menú con estas opciones:

1. **Mostrar componentes e inventario:** muestra el código, nombre, cantidad, calidad y estación de cada componente.
2. **Buscar componente:** busca por código completo o por una parte del nombre.
3. **Cambiar estado de una estación:** actualiza el estado de un componente, solicita el nombre del operador y la fecha y hora, y añade el cambio al historial.
4. **Mostrar historial de producción:** muestra los movimientos guardados.
5. **Exportar informe TXT:** crea `informe_componentes.txt` en la carpeta desde la que se ejecuta el programa.
6. **Guardar y salir:** guarda los datos y termina la aplicación.

Los estados de estación disponibles son **Operativa**, **Funcionamiento precario** y **Fuera de línea**. La fecha y hora deben introducirse con el formato `DD-MM-YYYY HH:MM`.

## Archivos de datos

El programa lee y guarda los datos en dos archivos JSON situados en la carpeta desde la que se ejecuta:

- `componentes.json`: lista de componentes.
- `historial_produccion.json`: lista de movimientos y cambios de estado.

Si un archivo no existe o no contiene una lista JSON válida, el programa avisa y empieza con una lista vacía. Los cambios se guardan al actualizar correctamente el estado de una estación y al elegir **Guardar y salir**.

Cada componente debe contener las claves que utiliza el programa, por ejemplo:

```json
[
    {
        "codigo": "C001",
        "nombre": "Motor",
        "cantidad": 12,
        "calidad": "A",
        "estacion": "Montaje",
        "estado_estacion": "Operativa",
        "operador": "Ane",
        "fecha": "16-12-2026 12:30",
        "observaciones": ""
    }
]
```

Los movimientos del historial contienen `codigo`, `accion`, `cantidad`, `operador`, `fecha` y `calidad`. Al cambiar el estado de una estación, el valor anterior y el nuevo se registran en `calidad`, por ejemplo: `"Operativa -> Fuera de linea"`.

## Organización del código

Todo el programa está en [`reto3.py`](reto3.py):

- **Carga, guardado y exportación:** `fn_CargarDatos_lst` lee listas JSON; `fn_GuardarDatos_vo` las guarda; `fn_ExportarInforme_vo` genera el informe TXT.
- **Búsqueda y validación:** `fn_BuscarComponente_dict` localiza por código; `fn_FechaValida_bo` comprueba la fecha y `fn_PedirFecha_str` vuelve a pedirla hasta que sea válida.
- **Consultas:** `fn_MostrarComponentes_vo`, `fn_BuscarComponente_vo` y `fn_MostrarHistorial_vo` muestran datos en la consola.
- **Actualización:** `fn_CambiarEstadoEstacion_bo` valida los datos, actualiza el estado y añade el movimiento al historial.
- **Inicio y menú:** `fn_Main_vo` carga los archivos, presenta las opciones y coordina las acciones. La condición `if __name__ == "__main__":` inicia el programa cuando se ejecuta directamente el archivo.

El programa permite consultar las cantidades registradas, pero no incluye opciones para aumentarlas o reducirlas.
