import turtle

v = turtle.wild()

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



