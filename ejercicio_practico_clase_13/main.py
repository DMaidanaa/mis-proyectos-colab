# Importación del módulo SQLite3.
import sqlite3

# Importación de Colorama.
from colorama import Fore, Back, Style, init
init(autoreset=True)

#========= CONEXIÓN/CREACIÓN DE LA DB Y LA TABLA PRODUCTOS =========#
# Establecimiento de la conexión con la base de datos productos.db
conexion = sqlite3.connect("productos.db")

# Establecimiento con el objeto cursor() que va a ejecutar las operaciones con la base de datos.
cursor = conexion.cursor()

# Creación de la tabla productos.
# cursor.execute(''' 
#     CREATE TABLE IF NOT EXISTS productos (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     nombre TEXT NOT NULL,
#     precio REAL NOT NULL
#     )
# ''')

#============= PEDIDO Y VERIFICACIÓN DE DATOS DE ENTRADA =============#
# Pedido del nombre y precio de los productos.
nombre_producto = input("Ingresa el nombre del producto: ").capitalize().strip()

# Verificación del nombre del producto.
while nombre_producto == "":
    print(Fore.WHITE + Back.RED + "[ERROR] ¡El campo no puede estar vacío!")
    nombre_producto = input("Ingrese nuevamente el nombre del producto: ").capitalize().strip()

# Verificación del precio del producto.
while True:
    '''
    Repite el pedido del precio del producto si verifica que es un número negativo o igual a cero
    o que el tipo de valor ingresado es distinto a float y también si se ingresó solo espacios.
    '''

    try:
        precio_producto = float(input("Ingresa el precio del producto ingresado: ").strip())

        if precio_producto > 0:
            break
        else:
            print(Fore.WHITE + Back.RED + "[ERROR] ¡El precio del producto ingresado no puede ser un valor negativo o cero!")

    except ValueError:
        print(Fore.WHITE + Back.RED + "[ERROR] ¡Valores del tipo texto, espacios o campos vacíos no son admitidos!")

#============= INSERCIÓN DE DATOS =============#
# Inserción de registros ingresados a la DB.
cursor.execute(''' 
    INSERT INTO productos (nombre, precio)
    VALUES (?, ?)
''', (nombre_producto, precio_producto))

#============= CONSULTA DE DATOS CON SELECT =============#
# Muestra de todos los datos ingresados en la DB.
cursor.execute('SELECT * FROM productos')

# Organización de los registros recuperados en una lista de tuplas.
productos = cursor.fetchall()

print(Fore.BLACK + Back.YELLOW + "\n=== Lista de productos ===")

for producto in productos:
    print(Fore.BLACK + Back.GREEN + f'ID: {producto[0]}, Nombre: {producto[1]}, Precio: {producto[2]}')

# Cambios guardados.
conexion.commit()

# Cerrar la conexión.
conexion.close()