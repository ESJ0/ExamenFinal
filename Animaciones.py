import matplotlib.pyplot as plt
import matplotlib.animation as animation

#Aca ponemos los datos de la graficar
x = [1, 2, 3, 4]
y = [10, 20, 25, 30]

#Esto basicamente se utiliza para crear la figura y el objeto de ejes
fig, ax = plt.subplots()

#Aqeui inicializamos la línea que se va a actualizar
line, = ax.plot([], [], 'b-')

#Configuraramos los límites del gráfico 
#Normalmente intenta poner 1 mas que el dato mayor que te dan, por ejemmplo en 4 seria 5 y en 30 al irse multiplo de 5 en 5 se pone 35
ax.set_xlim(0, 5)
ax.set_ylim(0, 35)

#Esto es que lo que debes poner para inicializar la animación de la funcion
def init():
    line.set_data([], [])
    return line,

def update(frame):
    line.set_data(x[:frame], y[:frame])
    return line,

#Esto es lo ultimo para crear la animacion
#Donde estan los '1' son los frame, normalmente te recomiendo ponerlo en 1 y el interval significa los frames por segundo de la animacion
#Podes jugar con el interval segun mas te guste, igual que con el '1', podes poner otros numeros para ir probadndo
ani = animation.FuncAnimation(fig, update, frames=range(1, len(x) + 1), init_func=init, blit=True, interval=500)
plt.show()
