#Este tipo de graficas es por si no hay un dataframe

import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 25, 30]

plt.plot(x, y)
plt.show()


#---------------------------------------------------------------------------------------------------------------------------------


#Este tipo de graficas es por si tenes un dataframe

import pandas as pd
import matplotlib.pyplot as plt

dataframe = pd.read_csv('nombre del archivo')

NombreDeLaVariable = dataframe.groupby([' '])[' ']
#En esos espacios tenes que meter los nombres de las columnas de tu Dataframe para filtrar esas dos

NombreDeLaVariable(kind='line', y=' ', x=' ', title='Promedio de Magnitd por los meses del año') 
#En esos espacios en blanco tenes que volver a poner los nombres de la columna segun en que eje queres que vaya cada una.

plt.ylabel(' ') 
plt.xlabel(' ')
plt.legend()
plt.show()
plt.close()
#En esos espacios en blanco podes podes poner el nombre que queres que lleve cada eje, los demas se dejan como estan.

#Nota 1: Existen muchos tipos de graficas, por ejemplo: line, bar, scarter, etc.


#---------------------------------------------------------------------------------------------------------------------------------


#Si te piden un analisis mas profuncos de datos, como la media de alguna columna de un data frame, usa esto

NombreDeLaVariable = dataframe.groupby([' '])[' '].mean 

#Nota 2: En este caso suelen existir muchos tipos de filtrados, como .value_counts, .counts, etc


#---------------------------------------------------------------------------------------------------------------------------------