#"Las claves maestreas" (Mi dolor de cabeza)


#Delimitar la carta (Hacer el rectangulo)
def rectangulo (Modric, largo, alto):
    for i in range(2):
        Modric.forward(largo)
        Modric.left(90)
        Modric.forward(alto)
        Modric.left(90)

#Dibujar el cocoro
def cocoro (Modric, largo):
    Modric.left(140)
    Modric.forward(largo)
    Modric.circle(largo/-2, 200)
    Modric.left(120)
    Modric.circle(largo/-2, 200)
    Modric.forward(largo)
        

#Dibujar la primera estrella de decoracion
def estrella(Modric, largo):
    for i in range(8):
        Modric.forward(largo)
        Modric.right(135)

#Dibujar el primer sol de decoracion
def sol(Modric, largo):
    for i in range(12):
        Modric.forward(largo)
        Modric.right(150)
    