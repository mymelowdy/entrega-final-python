from colorama import Fore, Style, just_fix_windows_console
import funciones_sql

# Permite ver colores también en la terminal de Windows
just_fix_windows_console()

# Colores: el rosa pastel (#ffafd7) y el verde pastel (#c7f090) se escriben con su valor RGB
VERDE_PASTEL = "\033[38;2;199;240;144m"
ROSA = "\033[38;2;255;175;215m"
VERDE = Fore.GREEN
ROJO = Fore.RED


# Muestra un texto en el color elegido y después vuelve al color normal
def imprimir(texto, color):
    print(color + texto + Style.RESET_ALL)


# Pide un texto hasta que no esté vacío
def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        imprimir("Este dato no puede estar vacío", ROJO)


# Pide un número entero, cero o mayor
def pedir_entero(mensaje):
    while True:
        try:
            numero = int(input(mensaje))
            if numero >= 0:
                return numero
            imprimir("El valor ingresado no puede ser negativo", ROJO)
        except ValueError:
            imprimir("Debe ingresar un número entero", ROJO)


# Pide un precio mayor a cero (acepta decimales)
def pedir_precio(mensaje):
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            precio = float(texto)
            if precio > 0:
                return precio
            imprimir("El precio debe ser mayor a cero", ROJO)
        except ValueError:
            imprimir("Debe ingresar un número", ROJO)


# Muestra en pantalla una lista de productos
def mostrar(productos):
    if len(productos) == 0:
        imprimir("No se encontraron productos", ROJO)
        return

    imprimir("\n-- PRODUCTOS --", ROSA)
    for id_producto, nombre, descripcion, cantidad, precio, categoria in productos:
        imprimir(f"ID: {id_producto}. Nombre: {nombre}", ROSA)
        print(f"   Descripción: {descripcion}")
        print(f"   Categoría: {categoria}")
        print(f"   Cantidad: {cantidad}")
        print(f"   Precio: ${precio:.2f}")
        print()

# Registra un producto pidiendo los datos al usuario
def registrar_producto():
    nombre = pedir_texto("Ingrese el nombre del producto: ")
    descripcion = pedir_texto("Ingrese una descripción breve: ")
    cantidad = pedir_entero("Ingrese la cantidad: ")
    precio = pedir_precio("Ingrese el precio (sin puntos de miles): ")
    categoria = pedir_texto("Ingrese la categoría: ")
    if funciones_sql.registrar(nombre, descripcion, cantidad, precio, categoria):
        imprimir(f"El producto {nombre} ha sido agregado correctamente.", VERDE)

# Muestra todos los productos registrados
def ver_productos():
    mostrar(funciones_sql.obtener_todos())

# Busca un producto por ID, nombre o categoría y lo muestra en pantalla
def buscar_producto():
    print("Buscar por: 1. ID  2. Nombre  3. Categoría")
    opcion = input("Seleccione una opción: ").strip()

    match opcion:
        case "1":
            id_producto = pedir_entero("Ingrese el ID del producto: ")
            mostrar(funciones_sql.obtener_por_id(id_producto))
        case "2":
            nombre = pedir_texto("Ingrese el nombre del producto: ")
            mostrar(funciones_sql.obtener_por_nombre(nombre))
        case "3":
            categoria = pedir_texto("Ingrese la categoría: ")
            mostrar(funciones_sql.obtener_por_categoria(categoria))
        case _:
            imprimir("La opción ingresada no es válida, intente de nuevo", ROJO)

# Muestra el producto por su ID y permite actualizar un dato
def actualizar_producto():
    id_producto = pedir_entero("Ingrese el ID del producto a actualizar: ")
    resultado = funciones_sql.obtener_por_id(id_producto)
    mostrar(resultado)
    if len(resultado) == 0:
        return

    print("Campos para actualizar:")
    print("1. Actualizar nombre")
    print("2. Actualizar descripción")
    print("3. Actualizar categoría")
    print("4. Actualizar cantidad")
    print("5. Actualizar precio")
    opcion = input("Seleccione la opción deseada: ").strip()

    match opcion:
        case "1":
            nombre = pedir_texto("Ingrese el nuevo nombre: ")
            if funciones_sql.actualizar_nombre(id_producto, nombre):
                imprimir("El nombre del producto ha sido actualizado", VERDE)
        case "2":
            descripcion = pedir_texto("Ingrese la nueva descripción: ")
            if funciones_sql.actualizar_descripcion(id_producto, descripcion):
                imprimir("La descripción del producto ha sido actualizada", VERDE)
        case "3":
            categoria = pedir_texto("Ingrese la nueva categoría: ")
            if funciones_sql.actualizar_categoria(id_producto, categoria):
                imprimir("La categoría del producto ha sido actualizada", VERDE)
        case "4":
            cantidad = pedir_entero("Ingrese la nueva cantidad: ")
            if funciones_sql.actualizar_cantidad(id_producto, cantidad):
                imprimir("La cantidad del producto ha sido actualizada", VERDE)
        case "5":
            precio = pedir_precio("Ingrese el nuevo precio (sin puntos de miles): ")
            if funciones_sql.actualizar_precio(id_producto, precio):
                imprimir("El precio del producto ha sido actualizado", VERDE)
        case _:
            imprimir("La opción ingresada no es válida, intente de nuevo", ROJO)

# Pide al usuario el ID, muestra el producto y lo elimina si confirma
def eliminar_producto():
    id_producto = pedir_entero("Ingrese el ID del producto a eliminar: ")
    resultado = funciones_sql.obtener_por_id(id_producto)
    if len(resultado) == 0:
        imprimir("No existe un producto de maquillaje con ese ID", ROJO)
        return

    # Muestra el producto y pide confirmación antes de borrarlo
    mostrar(resultado)
    respuesta = input("¿Seguro que desea eliminarlo? (s/n): ").strip().lower()
    if respuesta == "s":
        if funciones_sql.eliminar(id_producto):
            imprimir(f"El producto {resultado[0][1]} ha sido eliminado", VERDE)
    else:
        print("Eliminación cancelada")

# Pide un límite y muestra los productos que tienen esa cantidad o menos
def reporte_stock():
    limite = pedir_entero("Mostrar productos con cantidad igual o menor a: ")
    productos = funciones_sql.obtener_bajo_stock(limite)
    if len(productos) == 0:
        print(f"No hay productos con cantidad igual o menor a {limite}")
    else:
        imprimir(f"REPORTE DE STOCK (CANTIDAD <= {limite})", ROSA)
        mostrar(productos)
