import turtle

# Solicitar al usuario que ingrese el remitente y el destinatario
remitente = input("Por favor, ingresa el nombre del remitente: ")
destinatario = input("Por favor, ingresa el nombre del destinatario: ")

pantalla = turtle.Screen()

# Escribir el texto en la ventana de Turtle
turtle.penup()
turtle.goto(-250, 0)  # Posición inicial para escribir el texto
mensaje = f"Querido {destinatario},\n\n{remitente} te envía este mensaje en el Día de San Valentín:\n\n'En este Día de San Valentín, quiero ser tu función favorita,\nel 'return' que siempre te devuelve felicidad.\nTú eres mi 'booleano' del amor, siempre verdadero.\n¡Feliz San Valentín!'"
turtle.write(mensaje, align="left", font=("Arial", 16, "normal"))

# Configuración inicial

turtle.speed(10)

# Dibujar corazón
turtle.penup()
turtle.goto(75, 62.5)
turtle.pendown()
turtle.color('red', 'pink')
turtle.begin_fill()
turtle.left(140)
turtle.forward(100)
turtle.circle(-50, 200)
turtle.left(120)
turtle.circle(-50, 200)
turtle.forward(100)
turtle.end_fill()
turtle.penup()

# Dibujar sol
turtle.goto(-25, -62.5)
turtle.pendown()
turtle.color('yellow')
turtle.begin_fill()
for _ in range(12):
    turtle.forward(30)
    turtle.right(150)
turtle.end_fill()

# Dibujar el tallo de la flor
turtle.penup()
turtle.goto(75, -75)
turtle.pendown()
turtle.color('green')
turtle.width(5)
turtle.goto(75, -50)

# Dibujar los pétalos de la flor
turtle.penup()
turtle.pendown()
turtle.color('red')

for _ in range(6):
    turtle.begin_fill()
    turtle.circle(10, 60)
    turtle.left(120)
    turtle.circle(10, 60)
    turtle.left(120)
    turtle.left(60)
    turtle.end_fill()


# Mantener la ventana abierta
turtle.hideturtle()
pantalla.exitonclick()
turtle.done()









