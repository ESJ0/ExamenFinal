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
import matplotlib.pyplot as plt

d = pd.read_csv('flights50.csv', encoding='utf-8')

print('Ingrese "0" para cerrar el programa')
print('Ingrese "1" para crear una nueva columnas con los vuelos que saliero a tiempo')
print('Ingrese "2" para crear una grafica comparatva sonre la salida de los vuelos')
print('Ingrese "3" para saber si los viajeros pasan mas tiempo en Taxi In o Taxi Out')
print('Ingrese "4" para saber que aerolínea es la que más vuelos cancela y cuantos')
print('Ingrese "5" para crear una lista de los días del mes vs tiempo de vuelo')
print('Ingrese "6" para crear una grafica de los días del mes vs tiempo de vuelo')
print('Ingrese "7" para exportar un archivo CSV con los 1,500 vuelos más cortos')
print('Ingrese "8" para crear  una gráfica de líneas en la que grafique el promedio de horas de salida y llegada por día de la semana')
print('\n')

opcion = 'whatever'

while opcion != '0':

    opcion = input('Ingrese el numero de lo que desea realizar: ')
    print('\n')

    if opcion == '0':
        print('Bye, Bye')
        print('\n')

    elif opcion == '1':
        def retraso(vuelo):
            if int(vuelo) <= 0:
                return('No hubo retraso')
            else:
                return('Si hubo retraso')
        d["Salida De Vuelos"] = d['DEPARTURE_DELAY'].apply(retraso) 
        print(d)
        print('El tiempo de la ejecucion fue realmente rapido para todos los datos que son')
        print('Que la eejecucion sea rapida nos hace dar cuenta que pandas suele ser eficaz')
        print('\n')
    
    elif opcion == '2':
        def retraso(vuelo):
            if int(vuelo) <= 0:
                return('No hubo retraso')
            else:
                return('Si hubo retraso')
        d["Salida De Vuelos"] = d['DEPARTURE_DELAY'].apply(retraso)
        DatosVuelos = d['Salida De Vuelos'].value_counts()
        DatosVuelos.plot(kind='pie', title='Vuelos que han salido a tiempo vs vuelos que no han salido a tiempos')
        plt.show()
        print('No, suelen salir mas vuelos retrasados que a tiempo')
        print('\n')
    
    elif opcion == '3':
        if  d['TAXI_IN'].mean() > d['TAXI_OUT'].mean():
            print('Los viajeros pasan mas tiempo en Taxi In')
        else:
            print('Los viajeros pasan mas tiempo en Taxi Out')
        print('Taxi In: Este valor representa el tiempo que un avión pasa rodando por la pista después de aterrizar en un aeropuerto antes de llegar a su puerta de llegada')
        print('Taxi Out: Por otro lado, representa el tiempo que un avión pasa rodando por la pista desde su puerta de salida hasta el momento en que despega')
        print('\n')

    elif opcion == '4':
        AereolinaMala1 = d.loc[d['CANCELLED'] == 1]['AIRLINE'].value_counts().idxmax()
        AereolinaMala2 = d.loc[d['CANCELLED'] == 1]['AIRLINE'].value_counts().max()
        print('La areolina que mas canecla vuelos es: ', AereolinaMala1)
        print('La cantidad de vuelos cancelados fue de : ', AereolinaMala2)
        print('\n')
    
    elif opcion == '5':
        MesVsTiempo = d.groupby(['MONTH','DAY'])['AIR_TIME'].sum().reset_index()
        print('Los días del mes vs tiempo de vuelo son: ', MesVsTiempo)
        print('\n')

    elif opcion == '6':
        MesVsTiempo = d.groupby(['MONTH','DAY'])['AIR_TIME'].sum()
        MesVsTiempo.plot(kind='bar', y='AIR_TIME', x=['MONTH','DAY'], title='Los dias del mes vs Tiempo de vuelo')
        plt.ylabel('Tiempo de vuelo')
        plt.xlabel('Dia del mes')
        plt.show()
        print('Utilice una grafica de barras, porque creo que es la que mejor refleja los resultados que nos piden')
        print('\n')

    elif opcion == '7':
        VuelosCortos = d['AIR_TIME'].sort_values(ascending=True).head(1500)
        VuelosCortos.to_csv('1500VuelosCortos.csv', index=True)

    elif opcion == '8': 
        VuelosDeSalida = d.groupby(['DAY_OF_WEEK'])['DEPARTURE_TIME'].mean()
        LlegadaVuelos = d.groupby(['DAY_OF_WEEK'])['ARRIVAL_TIME'].mean()
        fig, eje = plt.subplots()
        eje.plot(VuelosDeSalida, marker='o', label='Hora de Salida Promedio')
        eje.plot(LlegadaVuelos, marker='o', label='Hora de Llegada Promedio')
        plt.title('Promedios de horas de salida y llegada por dia de la semana')
        plt.ylabel('Promedio de horas de salida y de llegada')
        plt.xlabel('Dias de la semana')
        plt.legend()
        plt.show()
        print('Que necesita mas retoques para que logre ser una grafica legible')

#Throughout Heaven and Earth, I Alone Am The Honored One