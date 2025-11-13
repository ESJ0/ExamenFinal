#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio individual 3
# 31/01/24
#==========================================================

import turtle

v = turtle.Screen()

Mahogara = turtle.Turtle()

def Rectangulo(Mahogara, alto, ancho, red):
    Mahogara.fillcolor(red)
    Mahogara.begin_fill()

    Mahogara.forward(ancho)
    Mahogara.right(90)
    Mahogara.forward(alto)
    Mahogara.right(90)
    Mahogara.forward(ancho)
    Mahogara.right(90)
    Mahogara.forward(alto)
    Mahogara.right(90)

    Mahogara.end_fill()

def Triangulo(Mahogara, largo, blue): 
    Mahogara.penup()
    Mahogara.goto(100,150)
    Mahogara.pendown() 
    Mahogara.fillcolor(blue)
    Mahogara.begin_fill()

    Mahogara.forward(largo)
    Mahogara.right(120)
    Mahogara.forward(largo)
    Mahogara.right(120)
    Mahogara.forward(largo)
    Mahogara.right(120)

    Mahogara.end_fill()

def Rombo(Mahogara, largo1, largo2, yellow):
    Mahogara.penup()
    Mahogara.goto(-100,-150)
    Mahogara.pendown() 
    Mahogara.fillcolor(yellow)
    Mahogara.begin_fill()

    Mahogara.forward(largo1)
    Mahogara.right(120)
    Mahogara.forward(largo2)
    Mahogara.right(60)
    Mahogara.forward(largo1)
    Mahogara.right(120)
    Mahogara.forward(largo2)
    Mahogara.right(60)

    Mahogara.end_fill()

def Deltoide(Mahogara, largo1, largo2):
    Mahogara.penup()
    Mahogara.goto(100,-100)
    Mahogara.pendown() 
    Mahogara.forward(largo1)
    Mahogara.right(60)
    Mahogara.forward(largo2)
    Mahogara.right(120)
    Mahogara.forward(largo1)
    Mahogara.right(60)
    Mahogara.forward(largo2)
    Mahogara.right(120)

    Mahogara.end_fill()

def Octagono(Mahogara, largo):
    Mahogara.penup()
    Mahogara.goto(-70,-250)
    Mahogara.pendown() 
    Mahogara.forward(largo)
    Mahogara.right(45)
    Mahogara.forward(largo)
    Mahogara.right(45)
    Mahogara.forward(largo)
    Mahogara.right(45)
    Mahogara.forward(largo)
    Mahogara.right(45)
    Mahogara.forward(largo)
    Mahogara.right(45)
    Mahogara.forward(largo)
    Mahogara.right(45)
    Mahogara.forward(largo)
    Mahogara.right(45)
    Mahogara.forward(largo)
    Mahogara.right(45)

    Mahogara.end_fill()

def Trapecio(Mahogara, lado1, lado2, lado3,):
    Mahogara.penup()
    Mahogara.goto(-70,100)
    Mahogara.pendown() 
    Mahogara.forward(lado1)
    Mahogara.right(135)
    Mahogara.forward(lado2)
    Mahogara.right(45)
    Mahogara.forward(lado3)
    Mahogara.right(45)
    Mahogara.forward(lado2)
    Mahogara.right(135)

    Mahogara.end_fill()

Rectangulo(Mahogara,100,50,"red")
Triangulo(Mahogara,80,"blue")
Rombo(Mahogara,60,60,"yellow")
Deltoide(Mahogara,60,100)
Octagono(Mahogara,50)
Trapecio(Mahogara,162,80,50)

v.exitonclick()
turtle.done()

#===Hecho por el mejor programador del mundo, ESJO===#






    



