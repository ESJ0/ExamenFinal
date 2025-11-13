import turtle

pantalla = turtle.Screen()
tortuga = turtle.Turtle()


def angulo(lados):
    if lados == 0:
        a = 0 
    else:
        a = 360 / lados

    return a

def poligono(lados, tortuga, largo):
    a = angulo(lados)

    for i in range(lados):
        tortuga.forward(largo)
        tortuga.left(a)

poligono (5, tortuga, 50)

pantalla.exitonclick()
turtle.done()
