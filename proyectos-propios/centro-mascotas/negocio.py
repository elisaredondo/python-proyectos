import archivo
#importamos cda arhcivo con los diccionarios
ARCHIVO_PRODUCTOS = "productos.json"
ARCHIVO_VENTAS = "ventas.json"
ARCHIVO_CITAS = "citas.json"

#Obtener productos
def obtener_productos():
    return archivo.cargar_datos(ARCHIVO_PRODUCTOS)


def filtrar_productos(categoria=None, especie=None, tamano=None, edad=None, color=None, pelaje=None):
    productos = obtener_productos()
    resultado = []

    for producto in productos:
        if categoria is not None and producto["categoria"] != categoria.lower():
            #si la categoria del diccionario es distinta a la categoría del usuario, el bucle sigue iterando
            continue
        if especie is not None and producto["especie"] not in (especie.lower(), "ambos"):
            continue
        if tamano is not None and producto["tamano"] != tamano.lower():
            continue
        if edad is not None and producto["edad"] != edad.lower():
            continue
        if color is not None and producto["color"] != color.lower():
            continue
        if pelaje is not None and producto["pelaje"] != pelaje.lower():
            continue

        resultado.append(producto)

    return resultado