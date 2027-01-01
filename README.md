# Proyectos en Python

Selección en desarrollo activo donde voy organizando, puliendo, documentando y publicando proyectos propios en Python junto con retos de aprendizaje y problemas de algoritmos (LeetCode) resueltos por cuenta propia.

> **Nota:** Este repositorio no recoge todo mi trabajo en programación, sino únicamente una parte que voy limpiando y subiendo poco a poco. Fuera de aquí también trabajo con **SQL (`PostgreSQL`, `MySQL`)**, **C**, **Bash**, **Git/GitHub** y librerías de análisis como **`NumPy`** y **`Matplotlib`**.

## Proyectos propios (`proyectos-propios/`)

Proyectos diseñados y planteados por iniciativa propia:

- **`proyectos-propios/centro-mascotas/` *(en desarrollo)*:** Aplicación modular de consola para gestionar un centro de mascotas (perros y gatos). Incluye tienda de productos con control de stock y ventas, y gestión de citas de peluquería y veterinario con persistencia en archivos locales (`pathlib` y JSON en `datos/`).

## Proyectos de aprendizaje (`Proyectos-aprendizaje/`)

Soluciones implementadas por cuenta propia a partir de los retos planteados al cierre de cada día en *Python Total* (Udemy):

| Día | Proyecto | Conceptos clave | Archivo |
| :--- | :--- | :--- | :--- |
| 01 | Creador de nombres | Entrada/salida, manejo básico de cadenas y formateo | `dia-01-creador-nombres/proyecto_creador_nombres.py` |
| 02 | Calculador de comisiones | Tipos numéricos, *casting*, operadores, redondeo y *f-strings* | `dia-02-calculador-comisiones/proyecto_calculador_comisiones.py` |
| 03 | Analizador de texto | Indexación, *slicing*, métodos de cadenas, listas, diccionarios, tuplas, sets y booleanos | `dia-03-analizador-de-texto/proyecto_analizador_texto.py` |
| 04 | Control de flujo (Adivina el número) | Operadores lógicos, condicionales (`if`/`elif`/`else`, `match`), bucles, comprensión de listas y `random` | `dia-04-control-de-flujo/proyecto_adivina_el_numero.py` |
| 05 | Funciones (Ahorcado) | `def`, parámetros, `return`, *scope*, `*args`/`**kwargs`, interacción entre funciones y `random.choice` | `dia-05-funciones-ahorcado/proyecto_ahorcado.py` |
## Algoritmos y estructuras de datos (`LeetCode-programas/`)

Soluciones propias a problemas de LeetCode en Python, organizadas por patrón algorítmico para trabajar estructuras de datos y análisis de complejidad temporal y espacial.

### `01_sets_y_dicts/`

| # | Problema | Enfoque / Estructura | Complejidad (tiempo / espacio) | Archivo |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Two Sum | Diccionario (`{valor: índice}`) + `enumerate` | `O(n)` / `O(n)` | `1_two_sum.py` |
| 49 | Group Anagrams | `dict` con clave ordenada (`"".join(sorted(palabra))`) | `O(n · L log L)` / `O(n · L)` | `49_group_anagrams.py` |
| 125 | Valid Palindrome | Limpieza con `.isalnum()` + *slicing* / dos índices | `O(n)` / `O(n)` *(o `O(1)` con dos índices)* | `125_valid_palindrome.py` |
| 136 | Single Number | `set` / `dict` (control de apariciones) | `O(n)` / `O(n)` | `136_single_number.py` |
| 217 | Contains Duplicate | `set` (detección de duplicados) | `O(n)` / `O(n)` | `217_contains_duplicate.py` |
| 242 | Valid Anagram | `dict` (comparación de frecuencias) | `O(n)` / `O(k)` | `242_valid_anagram.py` |
| 268 | Missing Number | `set` (búsqueda del elemento faltante) | `O(n)` / `O(n)` | `268_missing_number.py` |
| 349 | Intersection of Two Arrays | `set` (intersección de conjuntos) | `O(n + m)` / `O(n + m)` | `349_intersection_of_two_arrays.py` |
| 383 | Ransom Note | `dict` (frecuencias en dos diccionarios) | `O(m + n)` / `O(k)` | `383_ransom_note.py` |
| 387 | First Unique Character in a String | `dict` (frecuencias) + `enumerate` | `O(n)` / `O(k)` | `387_first_unique_character_in_a_string.py` |

*(En la tabla, `k` representa el número de caracteres distintos y `L` la longitud máxima de cada palabra en #49).*

## Próximas subidas al repositorio

Bloques y proyectos pendientes de pulir, documentar y publicar aquí: POO, excepciones y *testing*, librería estándar, nuevos bloques de LeetCode (dos punteros, pilas, etc.), análisis de datos, Machine Learning, visión artificial, *Web Scraping*, aplicaciones web en Streamlit, Pygame e integración con APIs e IA generativa.

## Stack tecnológico

- **En este repositorio:** Python 3, `pathlib`, JSON · PyCharm, Visual Studio Code · Git, GitHub
- **Otras tecnologías habituales (fuera de este repo):** SQL (`PostgreSQL`, `MySQL`), C, Bash, `NumPy`, `Matplotlib`
- **Próximas librerías y herramientas por publicar:** Jupyter Notebooks, `pandas`, `scikit-learn`, `requests`, `BeautifulSoup`, Streamlit, Pygame, DeepFace, API de Gemini

## Contexto

Los retos numerados (`dia-01` a `dia-05`, etc.) corresponden a los planteamientos de *Python Total* (Federico Garay, Udemy) y los ejercicios de `LeetCode-programas/` a enunciados de LeetCode; en ambos casos el código es de elaboración propia. En los proyectos personales, tanto el planteamiento como el código son propios. Se ha utilizado IA únicamente como apoyo de edición para revisar la redacción, el formato Markdown y la legibilidad de las anotaciones y la documentación.
