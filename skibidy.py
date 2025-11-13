#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Diego Quixchan
# Seccion: 60

# Erick Marroquin - 123456
# Ejercicio - MEA Pandas - Parte 1
#==========================================================

import pandas as pd
import toilet

df = pd.read_csv('Medallas_2012.csv', encoding='utf-8')

print('----------Menu---------')
print('\n')
print('Ingrese "1" para ver el top 5 de los atletas que más medallas ganaron')
print('Ingrese "2" para que usted pueda escoger un deporte y ver todas las caracteristicas del ganador de ese deporte')
print('Ingrese "3" para ver el top 10 de países con más medallas de oro')
print('Ingrese "4" para ver de forma gráfica la cantidad de medallas obtenidas por país')
print('Ingrese "5" para crear un CSV con el top 10 de deportes con más medallas de oro')
print('Ingrese "6" para una seugerencia de 3 deportes para ver la televisión mediante el pais que ingrese')
print('Ingrese "7" para salir del programa')
print('\n')

opcion = 'whatever'

while opcion != '7':
    opcion = input('¿Que desea realizar?: ')
    print('\n')

    if opcion == '1':
        dato1 = toilet.option1(df)
        print(dato1)
        print('\n')

    elif opcion == '2':
        deporte = input('Ingrese el nombre del deporte: ')
        print('\n')
        dato2 = toilet.option2(df, deporte)
        print(dato2)
        print('\n')

    elif opcion == '3':
        dato3 = toilet.option3(df)
        print(dato3)
        print('\n')

    elif opcion == '4':
        print('Se recomienda ver a pantalla completa')
        print('\n')
        toilet.option4(df)

    elif opcion == '5':
        dato5 = toilet.option5(df)
        print('CSV creado correctamente')
        print('\n')

    elif opcion == '6':
        pais = input('Ingrese el nombre del país: ')
        dato6 = toilet.option6(df, pais)
        print('Sugerencia de deportes para ver en TV: ', dato6)
        print('\n')

    elif opcion == '7':
        print('Bye, Bye')
        
    else:
        print('Opción no disponible en el menu, intente de nuevo.')
    print('\n')

#Throughout Heaven and Earth, I Alone Am The Honored One.