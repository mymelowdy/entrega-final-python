# ==============================================================================
# SISTEMA DE GESTIÓN DE PRODUCTOS DE MAQUILLAJE
# Proyecto Final Integrador - Programación con Python
# Talento Tech - Comisión #26209 - Curso 2026
# Alumna: Carolina Montaño Mercado
# Instructor: José Montezuma
# Tutora: Agustina Bianchi
# ==============================================================================

import funciones
from conexion import crear_tabla

crear_tabla()
opcion = ""

# Menú principal: se repite hasta elegir salir
while opcion != "7":

    funciones.imprimir("\nSISTEMA DE GESTIÓN DE PRODUCTOS DE MAQUILLAJE", funciones.ROSA)
    funciones.imprimir("1. Registrar producto", funciones.VERDE_PASTEL)
    funciones.imprimir("2. Mostrar productos", funciones.VERDE_PASTEL)
    funciones.imprimir("3. Buscar producto", funciones.VERDE_PASTEL)
    funciones.imprimir("4. Actualizar producto", funciones.VERDE_PASTEL)
    funciones.imprimir("5. Eliminar producto", funciones.VERDE_PASTEL)
    funciones.imprimir("6. Reporte de bajo stock", funciones.VERDE_PASTEL)
    funciones.imprimir("7. Salir", funciones.VERDE_PASTEL)

    opcion = input("Seleccione una opción: ").strip()

    match opcion:
        case "1":
            funciones.registrar_producto()
        case "2":
            funciones.ver_productos()
        case "3":
            funciones.buscar_producto()
        case "4":
            funciones.actualizar_producto()
        case "5":
            funciones.eliminar_producto()
        case "6":
            funciones.reporte_stock()
        case "7":
            funciones.imprimir("¡Gracias por usar el inventario de maquillaje! :)", funciones.ROSA)
        case _:
            funciones.imprimir("La opción ingresada no es válida, intente de nuevo", funciones.ROJO)
