#======================================================================================================================
# #Universidad del Valle de Guatemala 
# Algoritmos y progra basica
# Seccion 60
# Gabriel Hidalgo - 24939
# Solucion del ejercicio individual 6 parte 2 - Pandas
# 08/05/24
# =========================================================================================================================
import pandas as pd
import matplotlib.pyplot as plt

datosVuelos = pd.read_csv("flights50.csv", encoding="utf-8", delimiter=",")

#Funcion del ejercicio anterior
def retraso(tiempo):
    if tiempo <= 0:
        return('no hubo retraso')
    else: 

        return('si hubo retraso')

#PRIMER INCISO
datosVuelos["EXISTENCIA DE RETRASO"] = datosVuelos['DEPARTURE_DELAY'].apply(retraso)

print('\nPRIMER INCISO:\n\n**',datosVuelos)
print('\n**El tiempo de ejecucion fue bajo, lo que significa que Pandas tiene la capacidad de trabajar con DataFrames grandes a gran velocidad, es decir, es muy eficiente.\n')

#INCISO 2
datosVuelos['EXISTENCIA DE RETRASO'].value_counts().plot(kind='pie', autopct = '%1.1f%%', ylabel= '', title='Vuelos con retraso')
plt.legend(loc='upper right')
plt.show()

print('INCISO DOS:\n**Salen más vuelos con retraso\n')

#INCISO 3
print('INCISO TRES:\n')
print('**Promedio taxi In: ', datosVuelos['TAXI_IN'].mean(),'\n**Promedio taxi Out: ', datosVuelos['TAXI_OUT'].mean())
print('\n**En promedio, los viajeros pasan más tiempo en Taxi Out, es decir, normalmente toma más tiempo desabordar el avión y detenerlo, que el despegue.\n')

#INCISO 4
# print(datosVuelos['CANCELLED'].value_counts())
lista= datosVuelos[datosVuelos['CANCELLED']== 1 ]
print('INCISO CUATRO:\n**Aerolinea que cancela mas vuelos: ',lista['AIRLINE'].value_counts().idxmax())

#INCISO 5
# print(datosVuelos['MONTH'].value_counts()) #Determinamos que el dataFrame solo contiene un mes
print('INCISO CINCO:\n',datosVuelos.groupby(['MONTH', 'DAY'])['AIR_TIME'].sum())

#INCISO 6
mesvsdia =datosVuelos.groupby(['MONTH', 'DAY'])['AIR_TIME'].sum()
print('\nINCISO SEIS:\n**Para mostrar los datos se utilizara una grafica de barras, ya que esta permite comparar de mejor manera los datos entre todos los dias.\n')

mesvsdia.plot(kind='bar', ylabel= 'Tiempo', xlabel= 'Dias',title='Dias con mas tiempo de vuelo (Enero)')

plt.xticks([0,1,2,3],['lunes', 'martes', 'miercoles', 'jueves'], rotation=0)
plt.show()

print('**El dia con mas tiempo de vuelo es el martes')

#INCISO 7 
vueloscortosIndices = datosVuelos['AIR_TIME'].nsmallest(1500).index

vueloscortos= datosVuelos.loc[vueloscortosIndices]
print('\nINCISO SIETE\n**Nuevo csv creado con exito')
vueloscortos.to_csv('vueloscortos.csv')

#INCISO 8 
print('\nINCISO 8\n')
promediosalida = datosVuelos.groupby(['DAY_OF_WEEK'])['DEPARTURE_TIME'].mean()
promedioentrada = datosVuelos.groupby(['DAY_OF_WEEK'])['ARRIVAL_TIME'].mean()

dias = ['Jueves', 'Viernes', 'Sabado', 'Domingo']
fig, eje = plt.subplots()
eje.plot(dias, promediosalida, marker='o', label='Hora de Salida Promedio')
eje.plot(dias, promedioentrada, marker='o', label='Hora de Llegada Promedio')

eje.legend()

plt.show()
print('**El comportamiento es muy parecido, pero el promedio de salida siempre tiene valores mas altos')