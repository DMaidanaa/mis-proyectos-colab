# CONSIGNA DEL EJERCICIO

Necesitamos algo básico pero funcional: registrar productos con su nombre y precio, y luego
mostrarlos en pantalla para asegurarnos de que el registro funciona correctamente.

Necesitaras:
1. Crear una base de datos SQLite llamada productos.db.
2. Definir una tabla llamada productos con los campos id (clave primaria
autoincremental), nombre (texto, no nulo) y precio (real, no nulo).
3. Diseñar un programa que permita:
○ Registrar un producto ingresando su nombre y precio.
○ Mostrar todos los productos almacenados en la base de datos.

El sistema debe incluir validaciones básicas:
    ● El nombre no puede estar vacío.
    ● El precio debe ser un número mayor que cero.