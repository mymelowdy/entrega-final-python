import os
import sqlite3

# La base de datos queda en la misma carpeta que este archivo
RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventario.db")


def conectar():
    return sqlite3.connect(RUTA)


# Crea la tabla si todavía no existe
def crear_tabla():
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            )
        """)
        conexion.commit()
    except sqlite3.Error as error:
        print(f"Error al crear la tabla: {error}")
    finally:
        if conexion:
            conexion.close()
