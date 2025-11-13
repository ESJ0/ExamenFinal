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
import matplotlib.pyplot as plt

print('\n')
print('Bienvenido')
print('\n')

opcion = 'Whatever'

while opcion != '0':
        
    opcion = input('¿Que desea realizar?\n\nIngrese "0" para cerrar el programa\nIngrese "1" para iniciar sesion\nIngrese "2" para crear un usuario\n\nIngrese el numero de lo que desea realizar: ')
    print('\n')

    DataUsuario = {'Pepito': '1234'}
    # ruta = 'c:\\Users\\Usuar\\Desktop\\Python\\DataUsuario.csv'

    ruta = 'DataUsuario.csv'
    df = pd.read_csv('DataUsuario.csv')
    
    if opcion == '0':
        print('Programa cerrado exitosamente')
        print('\n')
    
    elif opcion =='1':
        Usuario = input('Ingrese su nombre de usuario: ')
        Password = input('Ingrese su contraseña: ')
        print('\n')
        userLogin = df[(df['Usuario'] == Usuario) & (df['Pass'] == Password)]
        if not userLogin.empty:
            print('Inicio de sesion exitoso')   
            print('\n')

            opcion2 = 'whatever2'

            while opcion2 != '0':

                opcion2 = input('Ingrese "0" para cerrar sesion\nIngrese "1" para hacer un analisis de datos\nIngrese "2" ir a anotaciones\n\n¿Que desea realizar?: ')
                print('\n')

                if opcion2 == '0':
                    print('Sesion cerrada exitosamente')
                    print('\n')
                
                elif opcion2 == '1':
                    print('Bienvenido al progrma de analisis de datos')
                    print('\n')
                    print('Se le presentara un menu de opciona para ejecutar a continuacion: ')
                    print('\n')
                    
                    c = pd.read_csv('reporte_sismos_2019_2023.csv', encoding='utf-8')

                    print('Nota: Este DataFrame solo cuenta con datos entre el 2019 al 2023, tomar en cuenta')
                    print('\n')
                    print('Ingrese "0" para cerrar este apartado')
                    print('Ingrese "1" para saber a cantidad de sismos que han ocurrido en los últimos 5 años y los nombres de las variables que comprendeste este conjunto de datos')
                    print('Ingrese "2" para saber cuantos sismos han ocurrido en el año que ustede desea entre 2019 y 2024')
                    print('Ingrese "3" para saber los primeros 10 sismos ocurridos en el territorio nacional en el año que ustede desea entre 2019 y 2024')
                    print('Ingrese "4" para saber cuales son los sismos de menor intensidad que usted desea saber')
                    print('ingrese "5" para saber cueles son los sismos que fueron detectados con el menor número de estaciones en el año')
                    print('ingrese "6" para saber cual cual ha sido la magnitud promedio de los sismos en un año')
                    print('ingrese "7" para saber el promedio de la magnitud y profundidad de los sismos por mes')
                    print('ingrese "8" para saber cuantos sismos sensibles han ocurrido en promedio por añ')
                    print('ingrese "9" para saber cuantos sismos por año tienen un error mayor a 25kms en su localización')
                    print('ingrese "10" para saber oda la información del sismo que ha tenido la menor cantidad de fases hasta el momento')
                    print('\n')

                    opcion1 = 'Whatever1'

                    while opcion1 != '0':
                        
                        opcion1 = input('Ingrese el numero de lo que desea realizar: ')
                        print('\n')

                        if opcion1 == '0':
                            print('Bye, bye. Hasta luego')
                            print('\n')

                        elif opcion1 == '1':
                            CantidadDeSismos = c['Anio']
                            CantidadDeSismos = len(CantidadDeSismos)
                            ListaVaribales = c.columns.tolist()
                            print('En los ultimos 5 años la cantidad de sismos que han ocurrido fue de: ', CantidadDeSismos)
                            print('\n')
                            print('Los nombres de las variables que comprenden el conjunto de datos son:\n\n', ListaVaribales)
                            print('\n')

                        elif opcion1 == '2':
                            n = int(input('Ingrese el año el cual quiere saber cuantos sismos ocurrieron: '))
                            print('\n')
                            SismosEnN = c.loc[c['Anio'] == n]
                            SismosEnN = len(SismosEnN)
                            print(f'En el año {n} la cantidad de sismos que ocurrieron fue de: ', SismosEnN)
                            print('\n')

                        elif opcion1 == '3':
                            n = int(input('Ingrese el año en el cual quiere saber los primero 10 sismos que ocurrieron en territorio nacional: '))
                            print('\n')
                            SismosLast10 = c.loc[(c['Anio'] == n) & (c['ZS'].str.strip() == "G4")]
                            SismosLast10 = SismosLast10.head(10).reset_index()
                            print(f'Los primeros 10 simos ocurridos en {n} en terriotorio nacional fueron:\n\n', SismosLast10)
                            print('\n')
                        
                        elif opcion1 == '4':
                            n = int(input('Ingrese el nuemero de sismos con menor intensidad que desea saber: '))
                            SismosDebiles = c['MAG'].sort_values(ascending=True).head(n).reset_index()
                            print(f'Los {n} sismos de menor intensidad fueron:\n\n', SismosDebiles)
                            print('\n')

                        elif opcion1 == '5':
                            n = int(input('Ingrese el nuemero de sismos con menor numero de estaciones que desea saber: '))
                            SismosDebiles = c['NST'].sort_values(ascending=True).head(n).reset_index()
                            print(f'Los {n} sismos con menor numero de estaciones fueron:\n\n', SismosDebiles)
                            print('\n')

                        elif opcion1 == '6':
                            n = int(input('Ingrese el año en el cual quiere saber la magnitud preomedio que hubo: '))
                            print('\n')
                            MediaMagnitud = c.loc[c['Anio'] == n]['MAG'].mean()
                            print(f'La media de magnitud de los sismos en el año {n} fue de: ', MediaMagnitud)
                            print('\n')

                        elif opcion1 == '7':
                            c['TiempodeOrigen'] = c['TiempodeOrigen'].astype(str)
                            c['TiempodeOrigen'] = c['TiempodeOrigen'].str.strip()
                            c['TiempodeOrigen'] = pd.to_datetime(c['TiempodeOrigen'])
                            c['Mes'] = c['TiempodeOrigen'].dt.month
                            PromedioMagnitud = c.groupby(['Mes'])['MAG'].mean().reset_index()
                            print('El promedio de Magnitud sismica por mes es la siguiente:\n\n', PromedioMagnitud)
                            print('\n')
                            PromedioProfundidad = c.groupby(['Mes'])['Profundidad'].mean().reset_index()
                            print('El promedio de profundidad sismica por mes es la siguiente:\n\n',PromedioProfundidad)
                            print('\n')
                            
                            opcion2dos = 'Whatever2dos'
                            opcion3tres = 'Whatever3tres'
                            opcion2dos = input('¿Desea ver la respuesta graficada? Responda con "Si" o "No": ').title()
                            print('\n')

                            if opcion2dos == 'Si':
                                opcion3tres = input('¿Desea ver la grafica de "Magnitud" o "Profundidad"?: ').title()
                                print('\n')

                                if opcion3tres == 'Magnitud':
                                    PromedioMagnitud.plot(kind='line', y='MAG', x='Mes', title='Promedio de Magnitd por los meses del año')
                                    plt.ylabel('Magniutd') 
                                    plt.xlabel('Meses')
                                    plt.legend()
                                    plt.show()
                                    plt.close()
                                elif opcion3tres == 'Profundidad':
                                    PromedioProfundidad.plot(kind='line', y='Profundidad', x='Mes', title='Promedio de Profundidad por los meses del año')
                                    plt.ylabel('Profundidad') 
                                    plt.xlabel('Meses')
                                    plt.legend()
                                    plt.show()
                                    plt.close()
                                else:
                                    print('No ingreso "Magnitud" o "Profundida"')
                                    print('\n')

                            elif opcion2dos == 'No':
                                print('Entendido, no se mostrara ninguna grafica')
                                print('\n')
                            else:
                                print('No ingreso "Si" o "No"')
                                print('\n')
                        
                        elif opcion1 == '8':
                            cMeroMero = c.copy()
                            def respuesta(Sensibles):
                                if str(Sensibles) == 'si':
                                    return 1
                                else:
                                    return 0 
                            c['Sensible'] = c['Sensible'].apply(respuesta)
                            c['TiempodeOrigen'] = c['TiempodeOrigen'].astype(str)
                            c['TiempodeOrigen'] = c['TiempodeOrigen'].str.strip()
                            c['TiempodeOrigen'] = pd.to_datetime(c['TiempodeOrigen'])
                            c['Year'] = c['TiempodeOrigen'].dt.year
                            PromedioSensibilidad = c.groupby(['Year'])['Sensible'].mean().reset_index()
                            print('El promedio de sensibilidad sismica al año es la siguiente:\n\n', PromedioSensibilidad)
                            print('\n')
                            c = cMeroMero.copy()

                            opcionDos = 'WhateverDos'
                            opcionDos = input('¿Desea ver la respuesta graficada? Responda con "Si" o "No": ').title()
                            print('\n')

                            if opcionDos == 'Si':
                                PromedioSensibilidad.plot(kind='line', y='Sensible', x='Year', title='Promedio de sismos sencibles en promedio por año')
                                plt.ylabel('Sensible') 
                                plt.xlabel('Año')
                                plt.legend()
                                plt.show()
                                plt.close()
                            elif opcionDos == 'No':
                                print('Entendido, no se mostrara ninguna grafica')
                                print('\n')
                            else:
                                print('No se ingreso un valor valido')
                                print('\n')

                        elif opcion1 == '9':
                            print('No se le puede otorgar esta informacion porque el Identificador del evento sísmico (Id) no esta en el DataFrame')
                            print('\n')

                        elif opcion1 == '10':
                            MenorNF = c['NF'].sort_values(ascending=True).head(3).reset_index()
                            print('La informacion de los sismos que han tenido la menor cantidad de fases hasta el momento son los siguiente:\n\n',MenorNF)
                            print('\n')

                elif opcion2 == '2':
                    print('Bienvenido al aparatdo de notas')
                    print('\n')
                    print('Se le presentara un menu de opciones para ejecutar a continuacion: ')
                    print('\n')

                    opcionOpcion = 'Ya tu sabe'

                    while opcionOpcion != '0':

                        opcionOpcion = input('Ingrese "0" para salir del apartado\nIngrese "1" para ver sus notas\nIngrese "2" para crear una nota\nIngrese "3" para elimminar alguna nota\n\n¿Que desea realizar?: ')
                        print('\n')

                        if opcionOpcion == '0':
                            print('Apartado cerrado exitosamnete')
                            print('\n')

                        elif opcionOpcion == '1':
                            print(df[df['Usuario'] == Usuario].iloc[:, 2:])
                            print('\n')
                        
                        elif opcionOpcion == '2':
                            NombreNota = input('Ingrese el nombre que le dara a su nota: ')
                            Anotaciones = input('Ingrese sus anotaciones: ')
                            df[NombreNota] = ''
                            df.at[df.index[df['Usuario'] == Usuario][0], NombreNota] = Anotaciones
                            #df[NombreNota] = df.loc[df[Usuario] == Anotaciones]  
                            print('\n')
                            print('Nota agregada exitosamente')
                            print('\n')

                            df.to_csv(ruta, index=False)
                        
                        elif opcionOpcion == '3':
                            NotaFea = input('Ingrese el nombre de la nota que desea eliminar: ')
                            print('\n')
                            if NotaFea in df:
                                df.drop(columns=[NotaFea], inplace=True)
                                print('Nota eliminada exitosamente')
                                print('\n')
                                df.to_csv(ruta, index=False)
                            else:
                                print('No existe esta nota')  
                                print('\n')

                        else:
                            print('No es una opcion')

        else:
            print('El usuario o la contraseña son incorrectas')
            print('\n')

    elif opcion == '2':
        NuevoUsuario = input('Ingrese el nombre de usuario que desea: ')
        NuevaPassword = input('Ingrese la contraseña que desea: ')
        print('\n')
        NuevoRegistro = pd.DataFrame({'Usuario': [NuevoUsuario], 'Pass': [NuevaPassword]})
        print('Usuario y contraseña agregados correctamente')
        print('\n')

        df = pd.concat([df, NuevoRegistro], ignore_index=True)
        df.to_csv(ruta, index=False)

    else:
        print('No es una opcion')

#Throughout Heaven and Earth, I Alone Am The Honored One.