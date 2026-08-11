# Pide al usuario su nombre y su edad. 
# Si es mayor o igual a 18 años, concatena su nombre con un mensaje que diga que es mayor 
# de edad y tiene acceso total. De lo contrario, 
# concatena un mensaje indicando que es menor de edad y tiene acceso restringido.

#Pedir el nombre
nombre = input ("Inregar el nomnbre deñ usario: ")

#Pedir la edad
edad = int(input("Ingresar edad del usuario: "))

if edad >=18:
    mensaje = nombre + " El usuario es mayor de edad y tiene acceso total"
else:
    mensaje = nombre + " El usuario es menor de edad y tiene acceso restringido"

#Imprimir el mensaje
print(mensaje)