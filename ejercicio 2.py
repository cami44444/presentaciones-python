#crea un programa que simule un carrito e compras. 
# Utiliza un bucle while para pedir continuamente al usuario que ingrese el nombre de un 
# producto. Si el usuario escribe "salir", el bucle se detiene. 
# Si el usuario presiona Enter sin escribir nada, 
# muestra un mensaje de advertencia usando if/else. 
# Todos los productos validos deben irse concatenando en una lista de texto final.

#Crear lista de productos
productos = []

#bucle while para productos
while True:
    # Pedir al usuario que ingrese un producto
    producto = input("Ingrese el nombre del producto: ")
    
    # Verificar si  el usuario desea salir
    if producto.lower() == "salir":
        break
    
    # Verificar si el usuario presiono Enter 
    if producto == "":
        print("Advertencia: No se ha ingresado ningun producto.")
    else:
        # Agregar el producto a la lista
        productos.append(producto)
    
    # Mostrar la lista de productos
    print("Productos ingresados hasta ahora: ", productos)
    print(productos)
    