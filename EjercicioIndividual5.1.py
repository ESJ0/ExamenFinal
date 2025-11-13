#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejericicio individual 5
# 10/04/2024
#==========================================================

#Diccionario que se utiliza como base para ser modificado
Diccionario = {'domingo': ['ir a misa', 'almorzar con la abuelita', 'ir al cine con amigos', 'lavar la ropa'], 'lunes': ['examen mate', 'tarea compu',], 'martes': [], 'miercoles': ['trabajar proyecto compu'], 'jueves': ['redactar informe lab', 'ver la pelicula'], 'viernes': [], 'sabado': []   }

#Opcines (Menu Principal)
opcion = 'Whatever'

while opcion != '0':
    opcion = input(" Ingrese '0' para salir.\n Ingrese '1' para agregar actividades.\n Ingrese '2' para eliminar actividades.\n Ingrese '3' para imprimir su calendario de actividades\n ¿Que actividad desea realizar?: ")
    if opcion == '0':
        print("Adios, hasta luego.")

    elif opcion == '1':
        dia = input('ingrese el dia en el que desea agregar la activiada: ')
        if dia in Diccionario:
            dato1 = input('Ingrese que actividad quiere agregar: ')
            dato2 = int(input('Ingrese la prioridad de su actividad: '))
            Diccionario[dia].insert(dato2, dato1)
            print ('Actividad agregada exitosamente')
        else:
            print('El día ingresado no existe en el calendario.')

    elif opcion == '2':
        dia = input('ingrese el dia en el que desea eliminar la activiada: ')
        if dia in Diccionario:
            dato3 =input('Ingrese que actividad quiere eliminar: ')
            Diccionario[dia].remove(dato3)
            print ('Actividad eliminada exitosamente')
        else:
            print('El día ingresado no existe en el calendario.')
            
    elif opcion == '3':
        print(Diccionario)

#Throughout Heaven and Earth, I Alone Am The Honored One
    


