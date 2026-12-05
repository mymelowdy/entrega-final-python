<p align="center">⋆ ˚｡⋆୨୧˚ ─────────── ˚୨୧⋆｡˚ ⋆</p>

## ｡˚ ⋆🪞 Sistema de gestión de productos de maquillaje 🪞⋆ ˚｡

**Proyecto Final Integrador - Programación con Python**  
Talento Tech - Comisión #26209 - Curso 2026

- **Alumna:** Carolina Montaño Mercado
- **Instructor:** José Montezuma
- **Tutora:** Agustina Bianchi

## 🌸 Descripción ୨୧
Aplicación de terminal para administrar el inventario de una tienda de maquillaje.
Los productos se guardan en una base de datos SQLite.

## 🌸 Propósito ୨୧
Llevar el control de los productos de maquillaje: saber qué hay, cuánto queda,
cuánto sale cada uno y cuáles hay que reponer.

## 🌸 Vista del programa ୨୧

### 🍓 Menú principal

<img src="menu.png" alt="Menú principal" width="500">

<br>

### 🍓 Reporte de bajo stock

<img src="reporte.png" alt="Reporte de bajo stock" width="500">

## 🌸 Tecnologías utilizadas ୨୧
- **Python 3**
- **SQLite** (módulo `sqlite3`) para guardar los productos.
- **colorama** para los colores en la terminal.

## 🌸 Funcionalidades ୨୧
1. Registrar un producto (nombre, descripción, cantidad, precio y categoría).
2. Mostrar todos los productos.
3. Buscar productos por ID, nombre o categoría.
4. Actualizar un dato de un producto por su ID, desde un submenú.
5. Eliminar un producto por su ID (pide confirmación).
6. Ver un reporte de productos con cantidad igual o menor a un límite, ordenados por cantidad.
7. Salir.

## 🌸 Estructura del proyecto ୨୧
| Archivo | Para qué sirve |
|---|---|
| `main.py` | Menú principal |
| `funciones.py` | Pide los datos, los valida y muestra los resultados |
| `funciones_sql.py` | Consultas a la base de datos |
| `conexion.py` | Conexión con la base de datos |
| `inventario.db` | Base de datos con productos de prueba |
| `requirements.txt` | Librerías necesarias |

## 🌸 Cómo ejecutar ୨୧
1. Tener instalado Python 3.10 o superior.
2. Descargar todos los archivos en una misma carpeta.
3. Abrir una terminal en esa carpeta.
4. Instalar la librería de colores: `pip install -r requirements.txt`
5. Escribir: `python main.py`

## 🌸 Validaciones ୨୧
- Los datos de un producto nuevo no pueden estar vacíos.
- Si falla la base de datos, se muestra un aviso.
- La cantidad debe ser un número entero, cero o mayor.
- El precio debe ser mayor a cero (sin puntos de miles).

## 🌸 Nota ୨୧
Las descripciones y cantidades cargadas son datos de ejemplo.

<p align="center">⋆ ˚｡⋆୨୧˚ ─────────── ˚୨୧⋆｡˚ ⋆</p>
