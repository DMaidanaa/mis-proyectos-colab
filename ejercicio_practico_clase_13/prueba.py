# prueba = float(input("Precio: "))

# print(prueba)
#===================================================================================================#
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
            print("[ERROR] ¡El precio del producto ingresado no puede ser un valor negativo o cero!")

    except ValueError:
        print("[ERROR] ¡Valores del tipo texto o espacios no son admitidos en el campo precio!")