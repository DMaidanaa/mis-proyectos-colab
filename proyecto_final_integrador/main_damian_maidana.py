# Importación del módulo SQLite3.
import sqlite3

# Importar módulos específicos de colorama.
from colorama import Fore, Back, Style, init
init(autoreset=True)


# Establecer la conexión con la base de datos.
conexion = sqlite3.connect("inventario.db")

# Crear un objeto cursor.
cursor = conexion.cursor()

# Crear una tabla productos.
cursor.execute('''
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        categoria TEXT NOT NULL,
        cantidad INTEGER NOT NULL,
        descripcion TEXT
    )
''')

print(Fore.WHITE + Back.GREEN + "Base de datos y tabla 'productos' creadas exitosamente.")

# Confirmar los cambios y cerrar la conexión.
conexion.commit()
conexion.close()

#==============================================================================#
# Función para registrar productos.
def registrar_producto():
    '''
    Solicita los datos del producto y los guarda en la base de datos validando la entrada.
    '''

    # Conectar a la base de datos.
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    try:
        print(Fore.BLACK + Back.YELLOW + "\n=== Registrar Nuevo Producto ===")

        # Pedidos y validaciones de los atributos de cada producto ingresado.
        # Pedido y validación del nombre.
        nombre = input("Ingresá el nombre del producto: ").strip().capitalize()
        while not nombre:
            print(Fore.WHITE + Back.RED + "[ERROR] El campo nombre no puede estar vacío.")
            nombre = input("Ingresá nuevamente el nombre del producto: ").strip().capitalize()

        # Pedido y validación del precio.
        while True:
            try:
                precio = float(input("Ingresá el precio del producto en valores decimales : ").strip())

                if precio <= 0:
                    print(Fore.WHITE + Back.RED + "[ERROR] El valor no puede ser cero ni negativo.")
                    continue

                if type(precio):
                    print(Fore.WHITE + Back.GREEN + "[ÉXITO] Dato válido.")
                    break

            except ValueError:
                print(Fore.WHITE + Back.RED + "[ERROR] Dato inválido.")

        # Pedido y validación de categoría.
        categoria = input("Ingresá la categoria del producto: ").strip().capitalize()
        while not categoria:
            print(Fore.WHITE + Back.RED + "[ERROR] El campo categoría del producto no puede estar vacío.")
            categoria = input("Ingresá nuevamente la categoría del producto: ").strip().capitalize()

        # Pedido y validación de cantidad.
        while True:
            try:
                cantidad = int(input("Ingresá la cantidad del producto: ").strip())

                if cantidad < 0:
                    print(Fore.WHITE + Back.RED + "[ERROR] El valor no puede ser negativo.")
                    continue
                
                print(Fore.WHITE + Back.GREEN + "[ÉXITO] Dato válido.")
                break

            except ValueError:
                print(Fore.WHITE + Back.RED + "[ERROR] Dato inválido.")

        # Pedido y validación de descripción.
        while True:
            descripcion = input('Sí desea agregar una descripción del producto ingrese "S", de lo contrario ingrese "N": ').strip().upper()

            if descripcion == "S":
                descripcion = input("Ingresá una breve descripción del producto: ").strip().lower()
                print(Fore.WHITE + Back.GREEN + "Descripción cargada correctamente.")
                break

            elif descripcion == "N":
                print("Eligio no cargar la descripción del producto.")
                descripcion = "Sin descripción"
                break

            else:
                print('Respuestas vacías o que no sean "S" o "N" no son aceptadas.')

        # Insertar en la base de datos.
        cursor.execute(
            'INSERT INTO productos (nombre, precio, categoria, cantidad, descripcion) VALUES (?, ?, ?, ?, ?)',
            (nombre, precio, categoria, cantidad, descripcion)
        )

        # Confirmar la transacción.
        conexion.commit()

        print(Fore.WHITE + Back.GREEN + "[ÉXITO] Producto registrado correctamente.")


    except sqlite3.Error as e:
        print(Fore.WHITE + Back.RED + f'[ERROR] En la base de datos: {e}')
    
    finally:
        conexion.close()

#==============================================================================#
# Función para visualizar productos de manera general o específica por su ID.
def visualizar_productos():
    '''
    Permite consultar la lista de productos registrados en el inventario.
    Ofrece la opción de ver todos los productos o buscar por su ID.
    '''

    # Conectar con la base de datos.
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    try:
        print(Fore.BLACK + Back.YELLOW + "\n=== Consultar Productos ===")
        print("1. Mostrar todos los productos.")
        print("2. Buscar producto por su ID.")

        while True:
            opcion = input("\nSeleccioná una opción: ").strip()
            
            if not opcion.isdigit():
                print(Fore.WHITE + Back.RED + '[ERROR] Debés ingresar valores numéricos "1" o "2".')
                print("\n1. Mostrar todos los productos.")
                print("2. Buscar producto por su ID.")
                continue

            # Convertir el tipo de dato ingresado.
            opcion = int(opcion)

            # Si se ingresó 1 o 2.
            if opcion in (1, 2):
                print(Fore.WHITE + Back.GREEN + "[ÉXITO] Dato ingresado correctamente.")

                # Si la opción es 1.
                if opcion == 1:
                    # Mostrar todos los productos.
                    cursor.execute(
                        'SELECT id, nombre, precio, categoria, cantidad, descripcion FROM productos'
                    )
                    productos = cursor.fetchall()

                    # Validaciones.
                    # Si no hay productos registrados.
                    if not productos:
                        print(Fore.BLACK + Back.YELLOW + "[INFO] No hay productos registrados en la base de datos.")
                        return

                    # Listado de todos los productos.
                    print(Fore.WHITE + Back.GREEN + "\n=== Lista de Productos ===")
                    for producto in productos:
                        print(f'ID: {producto[0]}, Nombre: {producto[1]}, Precio: ${producto[2]:.2f}, Categoría: {producto[3]}, Cantidad: {producto[4]} Un., Descripción: {producto[5]}.')
                    
                    break

                # Si la opción es 2.
                elif opcion == 2:
                    while True:
                        try:
                            # Buscar producto por su ID.
                            id_producto = input("Ingresá el ID del producto a buscar: ").strip()

                            # Validaciones del input id_producto.
                            if not id_producto:
                                print(Fore.WHITE + Back.RED + "[ERROR] El campo ID no puede estar vacío.")
                                continue

                            id_producto = int(id_producto)

                            if id_producto <= 0:
                                print(Fore.WHITE + Back.RED + "[ERROR] No se permiten valores negativos ni cero.")
                                continue

                            print(Fore.WHITE + Back.GREEN + "[ÉXITO] Dato correcto.")

                            # Ejecución de la consulta por el ID del producto.
                            cursor.execute(
                                'SELECT id, nombre, precio, categoria, cantidad, descripcion FROM productos WHERE id = ?',
                                (id_producto,)
                            )
                            producto_buscado = cursor.fetchone()

                            if not producto_buscado:
                                print(Fore.BLACK + Back.YELLOW + "[INFO] No existe el registro de un producto con ese ID.")
                                return

                            # Visualización del producto.
                            print(Fore.WHITE + Back.GREEN + f'\n=== Producto con el ID: " {id_producto} " ===')
                            print(f'ID: {producto_buscado[0]}, Nombre: {producto_buscado[1]}, Precio: ${producto_buscado[2]:.2f}, Categoría: {producto_buscado[3]}, Cantidad: {producto_buscado[4]} Un., Descripción: {producto_buscado[5]}.')
                            
                            break

                        except ValueError:
                            print(Fore.WHITE + Back.RED + "[ERROR] Dato inválido.")

                    break

            print(Fore.WHITE + Back.RED + "[ERROR] Solo se aceptan los valores 1 o 2.")        

    except sqlite3.Error as e:
        print(Fore.WHITE + Back.RED + f'[ERROR] Ocurrió un problema al consultar la base de datos: {e}')

    finally:
        conexion.close()

#==============================================================================#
# Función para actualizar productos mediante su ID.
def actualizar_producto():
    '''
    Permite modificar registros existentes de productos específicos mediante su ID.
    '''

    # Conectar con la base de datos.
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    try:
        print(Fore.BLACK + Back.YELLOW + "\n=== Actualizar Producto ===")
        while True:
            try:
                id_producto = input("Ingresá el ID del producto a ser actualizado: ").strip()

                # Validaciones.
                if not id_producto:
                    print(Fore.WHITE + Back.RED + "[ERROR] El campo ID no puede estar vacío.")
                    continue # Va a ir continue para que el dato vuelva a ser pedido.

                # Conversión del tipo de dato de id_producto.
                id_producto = int(id_producto)

                if id_producto <= 0:
                    print(Fore.WHITE + Back.RED + "[ERROR] No se permiten valores negativos ni cero.")
                    continue

                print(Fore.WHITE + Back.GREEN + "[ÉXITO] Dato ingresado de forma correcta.")

                # Verificación del ID en la tabla productos.
                cursor.execute(
                    'SELECT id, nombre, precio, categoria, cantidad, descripcion FROM productos WHERE id = ?',
                    (id_producto,)
                )
                producto_encontrado = cursor.fetchone()

                if not producto_encontrado:
                    print(Fore.BLACK + Back.YELLOW + "[INFO] No existe el registro de un producto con ese ID.")
                    return

                print(Fore.WHITE + Back.GREEN + f"\n=== Producto con el ID {id_producto} encontrado ===")
                print(f'ID: {producto_encontrado[0]}, Nombre: {producto_encontrado[1]}, Precio: {producto_encontrado[2]:.2f}, Categoría: {producto_encontrado[3]}, Cantidad: {producto_encontrado[4]}, Descripción: {producto_encontrado[5]}.')

                # Submenú de opciones para actualizar atributos específicos de un producto.
                print(Fore.BLACK + Back.YELLOW + f"\n=== Submenú de opciones ===")
                print("1. Actualizar nombre.")
                print("2. Actualizar precio.")
                print("3. Actualizar categoría.")
                print("4. Actualizar cantidad.")
                print("5. Actualizar descripción.")

                while True:
                    opcion = input("Ingresá la opción a modificar: ").strip()
                    
                    # Validaciones del input opcion.
                    if not opcion.isdigit():
                        print(Fore.WHITE + Back.RED + "[ERROR] Valor inválido.")
                        continue

                    opcion = int(opcion)

                    if opcion <= 0:
                        print(Fore.WHITE + Back.RED + "[ERROR] No se admiten valores negativos ni cero.")
                        continue

                    # Flujo de ejecución según las opciones elegidas en el Submenú de opciones.
                    if opcion == 1:
                        # Actualizar nombre.
                        nuevo_nombre = input("Ingresá el nuevo nombre del producto: ").strip().capitalize()

                        # Validación del nuevo nombre.
                        while not nuevo_nombre:
                            print(Fore.WHITE + Back.RED + "[ERROR] No se admiten valores vacíos.")
                            nuevo_nombre = input("Ingresá nuevamente el nombre del producto: ").strip().capitalize()

                        # Ejecución de actualización en la tabla productos.
                        cursor.execute(
                            'UPDATE productos SET nombre = ? WHERE id = ?',
                            (nuevo_nombre, id_producto)
                        )

                        # Confirmar cambios.
                        conexion.commit()

                        print(Fore.WHITE + Back.GREEN + f'Producto con ID {id_producto} actualizado correctamente.')

                        # Verificar los cambios.
                        cursor.execute(
                            'SELECT * FROM productos WHERE id = ?',
                            (id_producto,)
                        )
                        nombre_actualizado = cursor.fetchone()

                        print(Fore.WHITE + Back.GREEN + "\n=== Producto Actualizado ===")
                        print(f'ID: {nombre_actualizado[0]}, Nombre: {nombre_actualizado[1]}, Precio: {nombre_actualizado[2]:.2f}, Categoría: {nombre_actualizado[3]}, Cantidad: {nombre_actualizado[4]}, Descripción: {nombre_actualizado[5]}.')
                        break

                    elif opcion == 2:
                        # Actualizar precio.
                        while True:
                            try:
                                nuevo_precio = float(input("Ingresá el nuevo precio del producto en valores decimales: ").strip())

                                # Validaciones del nuevo precio.
                                if nuevo_precio <= 0:
                                    print(Fore.WHITE + Back.RED + "[ERROR] El valor no puede ser cero ni negativo.")
                                    continue
                
                                if type(nuevo_precio):
                                    print(Fore.WHITE + Back.GREEN + "[ÉXITO] Dato válido.")
                                    break
                
                            except ValueError:
                                print(Fore.WHITE + Back.RED + "[ERROR] Dato inválido.")

                        # Ejecución de actualización en la tabla productos.
                        cursor.execute(
                            'UPDATE productos SET precio = ? WHERE id = ?',
                            (nuevo_precio, id_producto)
                        )

                        # Confirmar cambios.
                        conexion.commit()

                        print(Fore.WHITE + Back.GREEN + f'Producto con ID {id_producto} actualizado correctamente.')

                        #Verificar los cambios.
                        cursor.execute(
                            'SELECT * FROM productos WHERE id = ?',
                            (id_producto,)
                        )
                        precio_actualizado = cursor.fetchone()

                        print(Fore.WHITE + Back.GREEN + "\n=== Producto Actualizado ===")
                        print(f'ID: {precio_actualizado[0]}, Nombre: {precio_actualizado[1]}, Precio: {precio_actualizado[2]:.2f}, Categoría: {precio_actualizado[3]}, Cantidad: {precio_actualizado[4]}, Descripción: {precio_actualizado[5]}.')
                        break

                    elif opcion == 3:
                        # Actualizar categoría.
                        nueva_categoria = input("Ingresá la nueva categoría del producto: ").strip().capitalize()

                        # Validación de la nueva categoría.
                        while not nueva_categoria:
                            print(Fore.WHITE + Back.RED + "[ERROR] No se admiten valores vacíos.")
                            nueva_categoria = input("Ingresá nuevamente la categoría del producto: ").strip().capitalize()

                        # Ejecución de actualización en la tabla productos.
                        cursor.execute(
                            'UPDATE productos SET categoria = ? WHERE id = ?',
                            (nueva_categoria, id_producto)
                        )

                        # Confirmar cambios.
                        conexion.commit()

                        print(Fore.WHITE + Back.GREEN + f'Producto con ID {id_producto} actualizado correctamente.')

                        # Verificar los cambios.
                        cursor.execute(
                            'SELECT * FROM productos WHERE id = ?',
                            (id_producto,)
                        )
                        categoria_actualizado = cursor.fetchone()

                        print(Fore.WHITE + Back.GREEN + "\n=== Producto Actualizado ===")
                        print(f'ID: {categoria_actualizado[0]}, Nombre: {categoria_actualizado[1]}, Precio: {categoria_actualizado[2]:.2f}, Categoría: {categoria_actualizado[3]}, Cantidad: {categoria_actualizado[4]}, Descripción: {categoria_actualizado[5]}.')
                        break

                    elif opcion == 4:
                        # Actualizar cantidad.
                        while True:
                            try:
                                nueva_cantidad = int(input("Ingresá la nueva cantidad del producto: ").strip())

                                # Validación de la nueva cantidad.
                                if nueva_cantidad < 0:
                                    print(Fore.WHITE + Back.RED + "[ERROR] El valor no puede ser negativo.")
                                    continue
                                
                                print(Fore.WHITE + Back.GREEN + "[ÉXITO] Dato válido.")
                                break
                
                            except ValueError:
                                print(Fore.WHITE + Back.RED + "[ERROR] Dato inválido.")

                        # Ejecución de actualización en la tabla productos.
                        cursor.execute(
                            'UPDATE productos SET cantidad = ? WHERE id = ?',
                            (nueva_cantidad, id_producto)
                        )

                        #Confirmar los cambios.
                        conexion.commit()

                        print(Fore.WHITE + Back.GREEN + f'Producto con el ID {id_producto} actualizado correctamente.')

                        # Verificar los cambios.
                        cursor.execute(
                            'SELECT * FROM productos WHERE id = ?',
                            (id_producto,)
                        )
                        cantidad_actualizada = cursor.fetchone()

                        print(Fore.WHITE + Back.GREEN + "\n=== Producto Actualizado ===")
                        print(f'ID: {cantidad_actualizada[0]}, Nombre: {cantidad_actualizada[1]}, Precio: {cantidad_actualizada[2]:.2f}, Categoría: {cantidad_actualizada[3]}, Cantidad: {cantidad_actualizada[4]}, Descripción: {cantidad_actualizada[5]}.')
                        break

                    elif opcion == 5:
                        # Actualizar descripción.
                        nueva_descripcion = input("Ingresá la nueva descripción del producto: ").strip().lower()

                        # Validación de la nueva descripción.
                        while not nueva_descripcion:
                            print(Fore.WHITE + Back.RED + "[ERROR] No se admiten valores vacíos.")
                            nueva_descripcion = input("Ingresá nuevamente la descripción del producto: ").strip().lower()

                        # Ejecución de actualización en la tabla productos.
                        cursor.execute(
                            'UPDATE productos SET descripcion = ? WHERE id = ?',
                            (nueva_descripcion, id_producto)
                        )

                        # Confirmar los cambios.
                        conexion.commit()

                        print(Fore.WHITE + Back.GREEN + f'Producto con el ID {id_producto} actualizado correctamente.')

                        # Verificar los cambios.
                        cursor.execute(
                            'SELECT * FROM productos WHERE id = ?',
                            (id_producto,)
                        )
                        descripcion_actualizada = cursor.fetchone()

                        print(Fore.WHITE + Back.GREEN + "\n=== Producto Actualizado ===")
                        print(f'ID: {descripcion_actualizada[0]}, Nombre: {descripcion_actualizada[1]}, Precio: {descripcion_actualizada[2]:.2f}, Categoría: {descripcion_actualizada[3]}, Cantidad: {descripcion_actualizada[4]}, Descripción: {descripcion_actualizada[5]}.')
                        break

                    else:
                        print(Fore.WHITE + Back.RED + "[ERROR] Opción inválida.")
                
                # Corta el bucle externo.    
                break
            except ValueError:
                print(Fore.WHITE + Back.RED + f'[ERROR] Dato inválido.')

    except sqlite3.Error as e:
        print(Fore.WHITE + Back.RED + f'[ERROR] Ocurrió un problema al actualizar la base de datos: {e}.')

    finally:
        conexion.close()

#==============================================================================#
# Función para eliminar un producto por su ID.
def eliminar_producto():
    '''
    Permite eliminar de la base de datos, asegurando que el usuario confirme la acción antes de proceder.
    '''

    # Conectar a la base de datos.
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    try:
        print(Fore.BLACK + Back.YELLOW + "\n=== Eliminar Producto ===")
        while True:            
            try:
                # Solicitar el ID del producto a eliminar.
                id_producto = input("Ingresá el ID del producto a ser eliminado: ").strip()

                # Validaciones.
                if not id_producto:
                    print(Fore.WHITE + Back.RED + "[ERROR] El campo ID no puede estar vacío.")
                    continue # Va a ir continue para que el dato vuelva a ser pedido.

                # Conversión del tipo de dato de id_producto.
                id_producto = int(id_producto)

                if id_producto <= 0:
                    print(Fore.WHITE + Back.RED + "[ERROR] No se permiten valores negativos ni cero.")
                    continue

                print(Fore.WHITE + Back.GREEN + "[ÉXITO] Dato ingresado de forma correcta.")

                # Verificación del ID en la tabla productos.
                cursor.execute(
                    'SELECT id, nombre, precio, categoria, cantidad, descripcion FROM productos WHERE id = ?',
                    (id_producto,)
                )
                producto_encontrado = cursor.fetchone()

                if not producto_encontrado:
                    print(Fore.BLACK + Back.YELLOW + "[INFO] No existe el registro de un producto con ese ID.")
                    return

                print(Fore.WHITE + Back.GREEN + f"\n=== Producto con el ID {id_producto} encontrado ===")
                print(f'ID: {producto_encontrado[0]}, Nombre: {producto_encontrado[1]}, Precio: {producto_encontrado[2]:.2f}, Categoría: {producto_encontrado[3]}, Cantidad: {producto_encontrado[4]}, Descripción: {producto_encontrado[5]}.')

                while True:
                    # Confirmación antes de eliminar.
                    confirmacion = input(f'¿Estás seguro de eliminar el producto: ID ({producto_encontrado[0]}), Nombre ({producto_encontrado[1]})? Escriba "S" para continuar o "N" para cancelar: ').strip().upper()
                    
                    if confirmacion == "S":

                        # Ejecución de la eliminación del producto.
                        cursor.execute(
                            'DELETE FROM productos WHERE id = ?',
                            (id_producto,)
                        )

                        # Guardar los cambios.
                        conexion.commit()

                        print(Fore.WHITE + Back.GREEN + f'[ÉXITO] Producto con ID: ({producto_encontrado[0]}), Nombre: ({producto_encontrado[1]}) eliminado correctamente.')
                        break
        
                    elif confirmacion == "N":
                        print(Fore.WHITE + Back.RED + "[CANCELADO] La eliminación ha sido cancelada.")
                        conexion.rollback()
                        break
        
                    else:
                        print('Respuestas vacías o que no sean "S" o "N" no son aceptadas.')

                break

            except ValueError:
                print(Fore.WHITE + Back.RED + f'[ERROR] Dato inválido.')

    except sqlite3.Error as e:
        print(Fore.WHITE + Back.RED + f'[ERROR] Ocurrió un problema al eliminar en la base de datos: {e}')

    finally:
        conexion.close()

#==============================================================================#
# Función que muestra el reporte de bajo stock.
def reporte_bajo_stock():
    '''
    Permite mostrar el listado de productos con bajo stock según el limite en cantidad ingresado por el usuario.
    '''

    # Conectar a la base de datos.
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    
    try:
        print(Fore.BLACK + Back.YELLOW + "\n=== Reporte de bajo stock ===")
        while True:
            try:
                limite_bajo_stock = input("Ingresá la cantidad limíte que indica bajo stock: ").strip()

                if not limite_bajo_stock:
                    print(Fore.WHITE + Back.RED + "[ERROR] El campo no puede estar vacío.")
                    continue

                limite_bajo_stock = int(limite_bajo_stock)

                if limite_bajo_stock < 0:
                    print(Fore.WHITE + Back.RED + "[ERROR] No se aceptan valores negativos.")
                    continue

                # Ejecución de la consulta
                cursor.execute(
                    'SELECT * FROM productos WHERE cantidad <= ?',
                    (limite_bajo_stock,)
                )
                productos_bajo_stock = cursor.fetchall()

                if not productos_bajo_stock:
                    print(Fore.BLACK + Back.YELLOW + "[INFO] No existen registros con bajo stock.")
                    return

                print(Fore.WHITE + Back.GREEN + "\n=== Listado de productos con bajo stock ===")
                for producto in productos_bajo_stock:
                    print(f'ID: {producto[0]}, Nombre: {producto[1]}, Precio: ${producto[2]:.2f}, Categoria: {producto[3]}, Cantidad: {producto[4]}, Descripción: {producto[5]}.')

                break

            except ValueError:
                print(Fore.WHITE + Back.RED + "[ERROR] Dato Inválido.")

    except sqlite3.Error as e:
        print(Fore.WHITE + Back.RED + f'[ERROR] Ocurrío un problema en la base de datos: {e}')

    finally:
        conexion.close()

#==============================================================================#
# Menú interactivo.
def menu_principal():
    '''
    Muestra el menú principal y permite seleccionar las acciones a realizar en la base de datos.
    '''

    while True:
        print(Fore.BLACK + Back.YELLOW + "\n=== Menú de Gestión del inventario de productos ===")
        print("1. Registrar nuevo producto")
        print("2. Visualizar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Reporte de productos con bajo stock")
        print("6. Salir")

        opcion = input("Seleccioná una opción: ").strip()

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            visualizar_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            reporte_bajo_stock()
        elif opcion == "6":
            print("\nGracias por usar el sistema. ¡Hasta luego!")
            break
        else:
            print(Fore.WHITE + Back.RED + "[ERROR] Opción no válida. Intentá nuevamente.")

# Ejecutar el menú.
menu_principal()