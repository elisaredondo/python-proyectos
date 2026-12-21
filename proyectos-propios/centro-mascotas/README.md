
# Centro de Mascotas

Proyecto personal en Python *(en desarrollo)* para gestionar un centro de mascotas (perros y gatos): tienda de productos con control de stock y ventas, y citas de peluquería y veterinario con persistencia local en JSON.

## Estado actual

**Hecho / empezado**
- Archivos de datos creados en `datos/`: `productos.json` (catálogo inicial de 40 productos), `ventas.json` y `citas.json`.
- `archivo.py` *(empezado)*: base para leer y guardar archivos JSON usando `pathlib`.
- `negocio.py` *(empezado)*: carga del catálogo y primera versión del filtrado de productos por atributos (`categoria`, `especie`, `tamano`, `edad`, `color` y `pelaje`).

**Pendiente**
- [ ] Terminar de probar la persistencia (lectura y escritura) en `archivo.py`
- [ ] Gestión de compras y actualización de stock (`ventas.json`)
- [ ] Gestión de citas de peluquería y veterinario (`citas.json`)
- [ ] Menú en consola (`main.py`)

## Estructura actual

```text
centro-mascotas/
├── archivo.py          # Lectura y escritura de JSON (en desarrollo)
├── negocio.py          # Lógica de catálogo y filtros (en desarrollo)
├── README.md
└── datos/
    ├── productos.json  # Catálogo de 40 productos
    ├── ventas.json     # En preparación
    └── citas.json      # En preparación
```

## Requisitos

Python 3 (de momento solo utiliza la librería estándar: `json` y `pathlib`).