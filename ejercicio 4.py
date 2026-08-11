#Crea un programa para una tienda en linea. Usa un bucle while para mostrar un menu al usuario y pedirle que elija una opccion:
# 1. agregar un articulo. 
# 2. ver resumen del pedido. 
# 3. salir. 
# Si elige la opccion 1, pide el nombre del producto y su precio. 
# Concatena el producto y su precio a una lista guardada como texto (ejemplo: "camisa ($20)"). 
# si el precio es menor o igual a 0, usar if/else para mostrar un mensaje de error y no agregar el producto. 
# Si elige la opcion 2, usa un bucle for para recorrer los caracteres o renglones del historial, 
# o procesa los productos registrados hasta el momento y concatena una etiqueta que diga "Pedido actual:" seguido de los items. 
# Si elige la opccion 3, despiedete con un mensaje y termina el programa.

#crear una lista de productos
productos = []

#bucle while para mostrar el menu
while True:
    #mostrar el menu
    print("Menu:")
    print("1. Agregar un articulo")
    print("2. Ver resumen del pedido")
    print("3. Salir")
    
    #Pedir al usuario que elija una opccion
    opccion = input("Elija una opccion: ")
    
    #Opccion 1: Agregar un articulo
    if opccion == "1":
        
        #Pedir el nombre del producto
        producto = input("Ingrese el nombre del producto; ")
        #Pedir el precio del producto
        precio = float(input("Ingrese el precio del producto: "))
        
        #verificar si el precio es valido
        if precio <= 0:
            print("Error: El precio debe ser mayor a 0.")
        else:
            #concatenar el producto y su precio a la lista
            item = producto + " ($" + str(precio) + ")"
            
            #agregar el item a la lista de productos
            productos.append(item)
            
            print("Producto agregado:", item)
            
    #Opccion 2: Ver resumer del pedido
    elif opccion == "2":
        
        #crear el encabezado del resumen
        resumen = "Pedido actual:\n"
        
        #recorrer la lisya de productos y concatenar los items
        for item in productos:
            resumen += item + "\n"
        
        #mostrar el resumen del pedido
        print(resumen)
        
    #Opccion 3: Salir
    elif opccion == "3":
        print("Gracias por su compra. Vuelva pronto!")
        break
    
    #opccion invalida
    else:
        print("Opccion invalida. Por favor Intente de nuevo.")
        