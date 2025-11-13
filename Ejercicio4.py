#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio 4
# 26/04/2024
#==========================================================

import pandas as pd

f1 = pd.read_csv('temariof.csv', encoding='latin1', delimiter=';')

print('Ingrese "0" para cerrar el programa')
print('Ingrese "1" para saber cual es la pista con mayor frecuencia de Safety Car')
print('Ingrese "2" para saber cuales son las 3 causas mas comunes por las que sale un Safety Car')
print('Ingrese "3" para saber cual es la vuelta con mayor frecuencia en la que sale mas un Safaty Car')
print('Ingrese "4" cual es la cantidad de vueltas "Full Laps" con mayor frecuencia')
print('Ingrese "5" para saber los 10 años con mayor cantidad de eventos para Safety Car')
print('\n')

opcion = 'whatever'

while opcion != '0':

    opcion = input('Ingrese el numero del dato que desea saber:')

    if opcion == '0':
        print('El programa fue a boxes')
        print('\n')

    elif opcion == '1':
        PistaMasFrecuente = f1['Race'].value_counts().idxmax()
        print('Pista con mayor frecuencia de Safety Car:', PistaMasFrecuente)
        print('\n')
    
    elif opcion == '2':
        CausasMasComunes = f1['Cause'].value_counts().head(3)
        print('Las 3 causas más comunes por las que sale un Safety Car:\n', CausasMasComunes)
        print('\n')

    elif opcion == '3':
        VueltaMasFrecuente = f1['Deployed'].value_counts().idxmax()
        print('Vuelta con mayor frecuencia en la que sale un Safety Car:', VueltaMasFrecuente)
        print('\n')

    elif opcion == '4':
        FullLapsF1 = f1['FullLaps'].value_counts().idxmax()
        print('Cantidad de vueltas Full Laps con mayor frecuencia:', FullLapsF1)
        print('\n')
    
    elif opcion == '5':
        Top10 = f1['GP Year'].value_counts().head(10)
        print('Top 10 años con mayor cantidad de eventos para Safety Car:\n', Top10)
        print('\n')

    else:
        print('Esa opcion no existe')

#Throughout Heaven and Earth, I Alone Am The Honored One