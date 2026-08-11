#Crea un sistema de control de acceso. el programa debe pedir una contraseña mediante un bucle while (maximo 3 intentos). 
# *Si la contraseña ingresada es "python123", el acceso es correcto. 
# *Una vez concedido el acceso, recorre con un bucle for los numeros del 1 al 10. 
# *Concatena en una cadena unicamente los numeros pares convertidos a texto, separados por un guion (-). 
# * Si agota los 3 intentos sin acertar, muestra un mensaje de acceso bloqueado mediante un else.

#Pedir contreseña
contraseña_correcta = "python123"

#contador de intentos
intentos = 0

#bucle while para pedir contraeña
while intentos < 3:
    #Pedir la contraseña al usuario
    contraseña = input("Ingrese la Contraseña: ")
    
    #Aumentar el contador  de intentos
    intentos += 1
    
    #Verificar si la contraseña es correcta
    if contraseña == contraseña_correcta:
        print("Acceso correcto")
        break
    else:
        print("Contraseña incorrecta.")
    
    #si se agotan los intentos, mostrar mensaje de acceso bloqueado
else:
    print("Acceso bloqueado. Se han agotado los 3 intentos.")

#si el acceso es correcto, recorrer los numeros del 1 al 10 
if contraseña == contraseña_correcta:
    
    #crear una cadena de numeros pares
    pares = ""
    
    #bucle for para recorrer los numeros del 1 al 10
    for numero in range(1, 11):
        
        #verificar si el numero es par
        if numero % 2 == 0:
            
            #concatena el numero par a la cadena
            if pares == "":
                pares += str(numero)
        #concatenar el numero par a la cadena
        pares += str(numero)
        
    #mostrar la cadena de numeros pares
    print("Numeros pares del 1 al 10:", pares)
    
            
        