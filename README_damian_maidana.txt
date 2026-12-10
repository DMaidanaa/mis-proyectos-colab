INVENTARIO DE PRODUCTOS - Trabajo Final Integrador

1. DESCRIPCIÓN
Aplicación de consola en Python para gestionar el inventario de productos
de un negocio. Guarda los datos de forma permanente en una base de datos
SQLite y permite registrar, consultar, actualizar y eliminar productos,
además de generar un reporte de productos con bajo stock.

2. EJECUCIÓN
- Archivo principal: main.py
- Comando: python main.py
- La primera vez que se ejecuta, el programa crea automáticamente el
  archivo inventario.db con la tabla "productos" (id, nombre, precio,
  categoria, cantidad, descripcion) en la misma carpeta.

3. FUNCIONALIDADES
- Registrar producto: pide nombre, precio, categoría, cantidad y,
  opcionalmente, una descripción. Valida cada dato y vuelve a pedir el
  que esté mal. El ID lo genera la base de datos.
- Visualizar productos: permite listar todos los productos o buscar uno
  por su ID.
- Actualizar producto: se busca por ID y permite modificar nombre,
  precio, categoría, cantidad o descripción, con validación de cada dato.
- Eliminar producto: se busca por ID, muestra el producto y pide
  confirmación (S/N) antes de borrarlo.
- Reporte de bajo stock: pide un límite de cantidad y muestra los
  productos con cantidad menor o igual a ese límite (el 0 es válido).
- Salir: cierra el programa.

4. REQUISITOS
- Python 3 instalado.
- No requiere instalar librerías adicionales (usa solo el módulo
  estándar sqlite3).