import sqlite3
from conexion import conectar

# Guarda un producto en la base de datos
def registrar(nombre, descripcion, cantidad, precio, categoria):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) VALUES (?, ?, ?, ?, ?)", (nombre, descripcion, cantidad, precio, categoria))
        conexion.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Error al registrar el producto: {error}")
        return False
    finally:
        if conexion:
            conexion.close()

# Obtiene todos los productos de la base de datos
def obtener_todos():
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos")
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al obtener los productos: {error}")
        return []
    finally:
        if conexion:
            conexion.close()

# Busca un producto por su ID
def obtener_por_id(id_producto):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_producto,))
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al buscar el producto: {error}")
        return []
    finally:
        if conexion:
            conexion.close()


# LIKE con % encuentra el texto en cualquier parte del dato
def obtener_por_nombre(texto):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE nombre LIKE ?", (f"%{texto}%",))
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al buscar por nombre: {error}")
        return []
    finally:
        if conexion:
            conexion.close()


def obtener_por_categoria(texto):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE categoria LIKE ?", (f"%{texto}%",))
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al buscar por categoría: {error}")
        return []
    finally:
        if conexion:
            conexion.close()

# Actualiza el nombre de un producto por su ID
def actualizar_nombre(id_producto, nombre):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("UPDATE productos SET nombre = ? WHERE id = ?", (nombre, id_producto))
        conexion.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Error al actualizar el producto: {error}")
        return False
    finally:
        if conexion:
            conexion.close()

# Actualiza la descripción de un producto por su ID
def actualizar_descripcion(id_producto, descripcion):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("UPDATE productos SET descripcion = ? WHERE id = ?", (descripcion, id_producto))
        conexion.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Error al actualizar el producto: {error}")
        return False
    finally:
        if conexion:
            conexion.close()

# Actualiza la categoría de un producto por su ID
def actualizar_categoria(id_producto, categoria):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("UPDATE productos SET categoria = ? WHERE id = ?", (categoria, id_producto))
        conexion.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Error al actualizar el producto: {error}")
        return False
    finally:
        if conexion:
            conexion.close()

# Actualiza la cantidad de un producto por su ID
def actualizar_cantidad(id_producto, cantidad):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("UPDATE productos SET cantidad = ? WHERE id = ?", (cantidad, id_producto))
        conexion.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Error al actualizar el producto: {error}")
        return False
    finally:
        if conexion:
            conexion.close()

# Actualiza el precio de un producto por su ID
def actualizar_precio(id_producto, precio):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("UPDATE productos SET precio = ? WHERE id = ?", (precio, id_producto))
        conexion.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Error al actualizar el producto: {error}")
        return False
    finally:
        if conexion:
            conexion.close()

# Elimina un producto por su ID
def eliminar(id_producto):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
        conexion.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Error al eliminar el producto: {error}")
        return False
    finally:
        if conexion:
            conexion.close()

# Pide un límite y muestra los productos que tienen esa cantidad o menos
def obtener_bajo_stock(limite):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE cantidad <= ? ORDER BY cantidad, id", (limite,))
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error al generar el reporte: {error}")
        return []
    finally:
        if conexion:
            conexion.close()
