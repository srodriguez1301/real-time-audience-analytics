import json
import os
import datetime

INFO_ANUNCIOS = "vistos_anuncios.json"


def guardar_json_vistos(data):
    with open(INFO_ANUNCIOS, "w") as f:
        json.dump(data, f, default=str)

def cargar_json_vistos():
    if os.path.exists(INFO_ANUNCIOS):
        with open(INFO_ANUNCIOS, "r") as f:
            data = json.load(f)
            print("Cargado:", data)
            return data
    # Estructura inicial si no existe el archivo
    return {
        "vistos_anuncios": [],
        "vistos_ejecucion": [],
    }
def mostar_json_info(dato, fecha_ejecucion=None):
    data = cargar_json_vistos()
    if "total" in dato:
        return data.get("vistos_anuncios", 0)
    elif "ejecucion" in dato and fecha_ejecucion:
        for ejec in data["vistos_ejecucion"]:
            if ejec["inicio"] == fecha_ejecucion:
                return ejec.get("contador", 0)

def iniciar_ejecucion(data):
    # Nueva ejecución: agregar registro
    nueva_ejecucion = {
        "contador": 0,
        "inicio": datetime.datetime.now().isoformat(),
        "ultimo": None
    }
    data["vistos_ejecucion"].append(nueva_ejecucion)
    guardar_json_vistos(data)
    return nueva_ejecucion["inicio"]

def guardar_visto_anuncio(data, inicio_ejecucion):
    # Incrementar total
    if "vistos_anuncios" in data and isinstance(data["vistos_anuncios"], int):
        data["vistos_anuncios"] += 1
    else:
        data["vistos_anuncios"] = 1

    # Buscar ejecución actual por inicio
    ejecucion_actual = None
    for ejec in data["vistos_ejecucion"]:
        if ejec["inicio"] == inicio_ejecucion:
            ejecucion_actual = ejec
            break

    if ejecucion_actual:
        ejecucion_actual["contador"] += 1
        ejecucion_actual["ultimo"] = datetime.datetime.now().isoformat()
    else:
        # Si no existe, crear nueva ejecución
        nueva_ejecucion = {
            "contador": 1,
            "inicio": inicio_ejecucion,
            "ultimo": datetime.datetime.now().isoformat()
        }
        data["vistos_ejecucion"].append(nueva_ejecucion)

    with open(INFO_ANUNCIOS, "w") as f:
        json.dump(data, f, default=str)

