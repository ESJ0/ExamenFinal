#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio De Clase #2
# 01/03/2024
#==========================================================

#Importar los modulos
import turtle
from modulo_todo import*

#Configuracion de Turtle
v = turtle.Screen()
v.setup (1000, 750)
Modric = turtle.Turtle()
Modric.hideturtle
Modric.speed(5)

# Solicitar al usuario que ingrese el remitente y el destinatario
De = str(input("Por favor, ingresa el nombre del remitente: "))
Para = str(input("Por favor, ingresa el nombre del destinatario: "))

#Limitar la tarjeta
Modric.penup()
Modric.goto(-400, -275)
Modric.pendown()
rectangulo(Modric, 800,550)
Modric.goto(0, -275)
Modric.goto(0, 275)

#Creacion del cocoro
Modric.penup()
Modric.goto(-200, -90)
Modric.pendown()
Modric.pencolor('black')
Modric.fillcolor('red')
Modric.begin_fill()
cocoro(Modric, 120)
Modric.end_fill()

#Creacion de la primera estrella
Modric.penup()
Modric.goto(-300, -200)
Modric.pendown()
Modric.pencolor('blue')
Modric.fillcolor('skyblue')
Modric.begin_fill()
estrella(Modric, 60)
Modric.end_fill()

#Creacion de la segunda estrella
Modric.penup()
Modric.goto(-30, -200)
Modric.pendown()
Modric.pencolor('blue')
Modric.fillcolor('skyblue')
Modric.begin_fill()
estrella(Modric, 60)
Modric.end_fill()

#Creacion del primer sol
Modric.penup()
Modric.goto(-300, 200)
Modric.pendown()
Modric.pencolor('orange')
Modric.fillcolor('yellow')
Modric.begin_fill()
sol(Modric, 60)
Modric.end_fill()

#Creacion del segundo sol
Modric.penup()
Modric.goto(-30, 200)
Modric.pendown()
Modric.pencolor('orange')
Modric.fillcolor('yellow')
Modric.begin_fill()
sol(Modric, 60)
Modric.end_fill()

#Dibujar de la primera flor
Modric.penup()
Modric.goto(-30, 50)
Modric.pendown()
Modric.color('green')
Modric.width(5)
Modric.goto(-30, 80)
Modric.penup()
Modric.pendown()
Modric.color('red')
for _ in range(6):
    Modric.begin_fill()
    Modric.circle(10, 60)
    Modric.left(120)
    Modric.circle(10, 60)
    Modric.left(120)
    Modric.left(60)
    Modric.end_fill()

#Dibujar de la segunda flor
Modric.penup()
Modric.goto(-350, 50)
Modric.pendown()
Modric.color('green')
Modric.width(5)
Modric.goto(-350, 80)
Modric.penup()
Modric.pendown()
Modric.color('red')
for _ in range(6):
    Modric.begin_fill()
    Modric.circle(10, 60)
    Modric.left(120)
    Modric.circle(10, 60)
    Modric.left(120)
    Modric.left(60)
    Modric.end_fill()

# Escribir el texto en la ventana de Turtle
Modric.pencolor("black")
Modric.penup()
Modric.goto(80, 120)
Modric.pendown()
Modric.write("De: "+ De)
Modric.penup()
Modric.goto(80, 110)
Modric.pendown()
Modric.write("Para: "+ Para)
Modric.penup()

Modric.goto(80, -100)
Modric.pendown()
Modric.write("En el lenguaje del amor, tú eres mi código más preciado. \nCada sonrisa tuya es un 'if' que desencadena mi felicidad, \ncada abrazo un bucle que nunca quiero que termine. \nEres el algoritmo perfecto que hace que mi corazón se acelere. \nEn este Día de San Valentín, permíteme ser tu variable constante, \ntu ancla en un mundo de variables cambiantes. \nJuntos, podemos compilar un futuro lleno de amor y ternura. \n¡Feliz Día de San Valentín!")

#Last step
v.exitonclick()
turtle.Terminator()










