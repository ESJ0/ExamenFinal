#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio Integrador #1
# 15/03/2024
#==========================================================

from turtle import *
import random

#Configuracion
v = Screen()
v.setup(600,400)
Mahogara = Turtle()
Mahogara.hideturtle()

#Complementos
listado = ["precaucion", "riesgo para la salud", "superficie caliente", "alto voltaje", "bajas temperaturas", "radiacion UV", "riesgo radiactivo", "irritantes peligrosos", "carcinogeno", "veneno"]
aciertos = 0
errores = 0


#Menu Principal
opcion = "Whatever"

while opcion != "salir":
    opcion = input("Ingrese que actividad quiere realizar o escriba 'salir' para cerrar el programa: ")

    if opcion == "salir":
        print("Adios, hasta luego.")

    #Repasar clasificacion
    
    elif opcion == "repasar clasificacion":
         for i in range(10):
            advertencia = random.choice(listado)

            if (aciertos)+(errores)<10:

            
                #1
                if advertencia == "precaucion":
                    print ("precaucion")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "advertencia general":
                        aciertos += 1
                    else:
                        errores += 1
                #2
                elif advertencia == "riesgo para la salud":
                    print ("riesgo para la salud")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "advertencia general":
                        aciertos += 1
                    else:
                        errores += 1
                #3
                elif advertencia == "superficie caliente":
                    print ("superficie caliente")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "riesgo fisico":
                        aciertos += 1
                    else:
                        errores += 1
                #4
                elif advertencia == "alto voltaje":
                    print ("alto voltaje")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "riesgo fisico":
                        aciertos += 1
                    else:
                        errores += 1
                #5
                elif advertencia == "bajas temperaturas":
                    print ("bajas remperaturas")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "riesgo fisico":
                        aciertos += 1
                    else:
                        errores += 1
                #6
                elif advertencia == "radiacion UV":
                    print ("radiacion UV")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "riesgo fisico":
                        aciertos += 1
                    else:
                        errores += 1
                #7
                elif advertencia == "riesgo radiactivo":
                    print ("riesgo radiactivo")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "riesgo fisico":
                        aciertos += 1
                    else:
                        errores += 1   
                #8
                elif advertencia == "irritantes peligrosos":
                    print ("irritantes peligrosos")
                    clasificacion = str(input("La clasifiacion es: "))

                    if clasificacion == "riesgo quimico":
                        aciertos += 1
                    else:
                        errores +=1
                #9
                elif advertencia == "carcinogeno":
                    print ("carcinogeno")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "riesgo quimico":
                        aciertos += 1
                    else:
                        errores +=1
                #10
                elif advertencia == "veneno":
                    print ("veneno")
                    clasificacion = str(input("La clasifiacion es: "))
                    if clasificacion == "riesgo quimico":
                        aciertos += 1
                    else:
                        errores += 1

                print('Respuestas correctas: ', aciertos, 'Respuestas incorrectas: ', errores)

    #Repasar señales
    
    elif opcion == "repasar señales":
        señal = input("Escoja la advertencia que desea para dibujar la señal: ")
        #1
        if señal == "precaucion":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.penup()
            Mahogara.goto(45, 25)
            Mahogara.pendown()
            Mahogara.write("!", font=("Arial", 24, "normal"))
            Mahogara.end_fill()
        #2
        elif señal == "riesgo para la salud":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.penup()
            Mahogara.goto(40, 25)
            Mahogara.pendown()
            Mahogara.write("+", font=("Arial", 24, "normal"))
            Mahogara.end_fill()
        #3
        elif señal == "superficie caliente":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.penup()
            Mahogara.goto(50, 15)
            Mahogara.pendown()
            Mahogara.circle(7.5)
            Mahogara.penup()
            Mahogara.goto(50,25)
            Mahogara.write("I")
            Mahogara.pendown()
            Mahogara.goto(50,30)
            Mahogara.write("^")
            Mahogara.pendown()
            Mahogara.end_fill()
        #4
        elif señal == "alto voltaje":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.penup()
            Mahogara.goto(45, -10)
            Mahogara.pendown()
            Mahogara.write("-\n-\n-", font=("Arial", 24, "normal"))
            Mahogara.end_fill()
        #5
        elif señal == "bajas temperaturas":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.penup()
            Mahogara.goto(45, 10)
            Mahogara.pendown()
            Mahogara.write("*", font=("Arial", 24, "normal"))
            Mahogara.end_fill()
        #6
        elif señal == "radiacion UV":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            for i in range(6):
                Mahogara.penup()
                Mahogara.goto(50, 30)
                Mahogara.pendown()
                Mahogara.forward(30)
                Mahogara.backward(30)
                Mahogara.left(60)
            Mahogara.end_fill()
        #7
        elif señal == "riesgo radiactivo":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.end_fill()
            Mahogara.penup()
            Mahogara.goto(50, 25)
            Mahogara.pendown()
            Mahogara.circle(7.5)
            Mahogara.penup()
            Mahogara.goto(20,25)
            Mahogara.pendown()
            for i in range(3):
                Mahogara.forward(20)
                Mahogara.left(120)
                Mahogara.penup()
            Mahogara.goto(60,25)
            Mahogara.pendown()
            for i in range(3):
                Mahogara.forward(20)
                Mahogara.left(120)
                Mahogara.penup()
            Mahogara.goto(40,5)
            Mahogara.pendown()
            for i in range(3):
                Mahogara.forward(20)
                Mahogara.left(120)
        #8
        elif señal == "irritantes peligrosos":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.penup()
            Mahogara.goto(40, 10)
            Mahogara.pendown()
            Mahogara.write("X", font=("Arial", 24, "normal"))
            Mahogara.end_fill()
        #9
        elif señal == "carcinogeno":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.penup()
            Mahogara.goto(40, 10)
            Mahogara.pendown()
            Mahogara.write("C", font=("Arial", 24, "normal"))
            Mahogara.end_fill()
        #10
        elif señal == "veneno":
            v.reset()
            Mahogara.fillcolor("yellow")
            Mahogara.begin_fill()
            for i in range(3):
                Mahogara.forward(100)
                Mahogara.left(120)
            Mahogara.end_fill()
            Mahogara.penup()
            Mahogara.goto(50, 25)
            Mahogara.pendown()
            Mahogara.circle(7.5)
            Mahogara.penup()
            Mahogara.goto(40, 15)
            Mahogara.pendown()
            Mahogara.write("X", font=("Arial", 24, "normal"))
#Final
v.exitonclick()
Terminator()

#Throughout Heaven and Earth, I Alone Am The Honored One
            
            
    
            
            
            
            
            
        
            
