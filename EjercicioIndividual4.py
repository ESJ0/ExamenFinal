#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio en clase 4
# 01/03/2024
#==========================================================

import tabla_multiplicar

opcion = "Whatever do you want bro"
while opcion != "salir":
    
    opcion = input("Ingrese un numero para ver su tabla de multiplicar o escriba 'salir' para cerrar el programa")

    if opcion == "salir":
        print("Bye, Bye")

    elif opcion.isnumeric():
        numero = int(opcion)
        tabla_multiplicar.multiplicaiones(numero)

    else:
         print("Eror... destruir a la humanidad")

