#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio Individual 6
#==========================================================

import pandas as pd

d = pd.read_csv('flights50.csv', encoding='latin1')

print('Ingrese "0" para cerrar el programa')
print('Ingrese "1" para saber cual es el tamaño de los datos, cuantas filas y columnas tiene, y generar una lista de las columnas y que significa cada una')
print('Ingrese "2" para saber cuanto ha sido la distancia total recorrida')
print('Ingrese "3" para saber cual es el día de la semana donde se vuela más')
print('Ingrese "4" cual es la cantidad de vueltas "Full Laps" con mayor frecuencia')
print('Ingrese "5" para saber los 10 años con mayor cantidad de eventos para Safety Car')
print('\n')

opcion = 'whatever'

while opcion != '0':

    opcion = input('Ingrese el numero del dato o datos que desea saber:')

    if opcion == '0':
        print('Bye, Bye')
        print('\n')

    elif opcion == '1':
        Td = d.shape
        Filas = Td[0]
        Columnas = Td[1]
        ListaColumnas = d.columns.tolist()
        print('El tamaño de los datos son: ', Td)
        print('El numero de filas que hay son: ', Filas)
        print('El numero de conlumnas que hay son: ', Columnas)
        print('La lista de las columnas y que significa cada columna es: ', ListaColumnas)    
        print('\n')
    
    elif opcion == '2':
        DistanciaTotal = d['DISTANCE'].sum()
        print('La distancia total recorrida fue de: ', DistanciaTotal)
        print('\n')
        print('La distancia si es grande, pero es relativo')
        print('Tiene una mal incidencia con el medio ambiente, porque los viajes de avion son de los que mas contaminan')

    elif opcion == '3':
        Dias = d['DAY_OF_WEEK'].value_counts()
        print('El día de la semana vuela más es: ', Dias)
        print('Si, si tiene sentido, porque se esta contando el dia que mas se repite en esa columna')
        print('\n')

    elif opcion == '4':
        Areopuerto = d['ORIGIN_AIRPORT'].value_counts().head(5)
        print('El top 5 aeropuertos de donde más vuelos salen son: ', Areopuerto)
        print('\n')
    
    elif opcion == '5':
        def EstadoDeVuelo(DEPARTURE_DELAY):
            if DEPARTURE_DELAY <= 0:
                return 'A tiempo'
            else:
                return 'Atrasado'
        delay = 1
        Estado = EstadoDeVuelo(delay)
        print("El estado del vuelo es:", Estado)
        print('\n')

    else:
        print('Esa opcion no existe')

#Throughout Heaven and Earth, I Alone Am The Honored One