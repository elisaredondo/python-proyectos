import json
from pathlib import Path

CARPETA_DATOS = Path(__file__).parent / "datos"

def cargar_datos(nombre_archivo):
    ruta = CARPETA_DATOS / nombre_archivo
    if ruta.exists():
        with open(ruta,"r",encoding="utf-8") as archivo:
            return json.load(archivo)

    else:
     return []


def guardar_datos(nombre_archivo, datos):
    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)
    ruta = CARPETA_DATOS / nombre_archivo
    with open(ruta,"w",encoding="utf-8") as archivo:
        json.dump(datos,archivo, indent=2, ensure_ascii=False)


if __name__ == "__main__":9
     productos = cargar_datos("productos.json")
     print(len(productos))
     if productos:
        print(productos[0])

