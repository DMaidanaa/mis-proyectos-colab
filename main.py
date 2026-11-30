# Importar el módulo SQLite3.
import sqlite3

# Importación del módulo Colorama.
from colorama import Fore, Back, Style, init
init(autoreset=True)

# Establecer la conexión con la DB.
conexion = sqlite3.connect("productos.db")

# Establecimiento del objeto cursor para ser utilizado en las diferentes consultas SQL.
cursor = conexion.cursor()
#===========================================================================================================

# Creación de la tabla productos con sus atributos o columnas.
cursor.execute('''
    CREATE TABLE IF NOT EXISTS productos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL
    )
''')

#===========================================================================================================
# Funciones agregar, mostrar y eliminar productos.
#===========================================================================================================
# Función para agregar productos.
def agregar_productos():
    # Pedir los datos de entrada.
    nombre = input("Ingresá el nombre del producto: ").strip().capitalize()

    # Validación del nombre antes de ser agregado al DB.
    while nombre == "":
        print(Fore.WHITE + Back.RED + "[ERROR] ¡El campo nombre no puede estar vacío!")
        nombre = input("Ingrese nuevamente el nombre del producto: ").strip().capitalize()

    # Validación del precio antes de ser agregado al DB.
    while True:
        ''' Repite el pedido del precio si verifica que es un numero negativo o igual a cero '''
        try:
            precio = float(input("Ingresá el precio del producto: ").strip())
            
            if precio > 0:
                break
            else:
                print(Fore.WHITE + Back.RED + "[ERROR] ¡El precio del producto ingresado no puede ser un valor negativo o cero.")
        except ValueError:
            print(Fore.WHITE + Back.RED + "[ERROR] ¡Valores del tipo texto, espacios o campo vacío no son admitidos!")

    try:
        cursor.execute('INSERT INTO productos (nombre, precio) VALUES(?, ?)', (nombre, precio))
        conexion.commit()
        print(Fore.BLACK + Back.GREEN + "El producto y su precio fueron agregados correctamente")
    except sqlite3.Error as e:
        conexion.rollback()
        print(Fore.BLACK + Back.RED + f"[ERROR] ¡La inserción del producto no se ejecutó debido al siguiente error: {e}!")
    # except KeyboardInterrupt:
    #     conexion.rollback()
    #     print(Fore.BLACK + Back.RED + "[ERROR] ¡La inserción del producto no se ejecutó!")
#===========================================================================================================

# Función para mostrar los productos ingresados al DB.
def mostrar_productos():
    cursor.execute(
        'SELECT * FROM productos'
    )

    # Organizar los registros con fetchall()
    productos = cursor.fetchall() # devuelve todas las filas que encontró la consulta.

    print("\nLista de productos:")
    for producto in productos:
        print(Fore.WHITE + Back.BLUE + f'ID: {producto[0]}, Nombre: {producto[1]}, Precio: {producto[2]}')
#===========================================================================================================

# Función para eliminar un producto de la DB.
def eliminar_producto():
    while True:
        try:
            id = int(input("Ingrese el ID del producto a eliminar: ").strip())

            respuesta = input('Si esta seguro de eliminar el producto ingrese "Si" de lo contrario ingrese "No": ').strip().capitalize()

            if respuesta == "Si":
                try:
                    cursor.execute(
                        'SELECT * FROM productos WHERE id = ?',
                        (id,)
                    )

                    producto_a_eliminar = cursor.fetchone() # devuelve una sola fila, la primera que encontró.
                    
                    if producto_a_eliminar == None:
                        print(Fore.WHITE + Back.RED + f'El ID {id} no se encuentra en la base de datos.')         
                        
                    else:
                        cursor.execute(
                            'DELETE FROM productos WHERE id = ?',
                            (id,)
                        )
                        # Guardar los cambios.
                        conexion.commit()
                        print(Fore.BLACK + Back.GREEN + "Producto eliminado correctamente.")
                        break

                except sqlite3.Error as e:
                    conexion.rollback()
                    print(Fore.WHITE + Back.RED + f"[ERROR] ¡La eliminación del producto no se ejecutó debido al siguiente error: {e}!")

                # except KeyboardInterrupt:
                #         conexion.rollback()
                #         print(Fore.BLACK + Back.RED + "[ERROR] ¡La eliminación del producto no se ejecutó!")

            elif respuesta == "No":
                print(Fore.WHITE + Back.RED + "¡Operación cancelada!")
                return None

            else:
                print(Fore.WHITE + Back.RED + 'Respuesta incorrecta debe ingresar "Si" o "No".')
                
        except ValueError:
            print(Fore.WHITE + Back.RED + "[ERROR] ¡Valores del tipo texto, espacios o campo vacío no son admitidos!")
#===========================================================================================================

# Menú interactivo.
try:
    while True:
        print("\nGestión de Productos\n")
        print(Fore.WHITE + Back.BLUE + "1. Agregar productos.")
        print(Fore.WHITE + Back.BLUE + "2. Mostrar productos.")
        print(Fore.WHITE + Back.BLUE + "3. Eliminar producto")
        print(Fore.WHITE + Back.BLUE + "4. Salir\n")

        opcion = input("Selecciona un opción: ")

        if opcion == "1":
            agregar_productos()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            eliminar_producto()
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print(Fore.WHITE + Back.RED + "Opción inválida. Intentá nuevamente.")

finally:
    #===========================================================================================================
    #Cierre de la conexión con la DB.
    conexion.close()