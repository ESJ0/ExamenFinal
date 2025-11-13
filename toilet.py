#Toilet

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Medallas_2012.csv', encoding='utf-8')

import pandas as pd
import matplotlib.pyplot as plt

def option1(df):
    dato1 = df['Athlete'].value_counts().head(5).reset_index()
    return dato1

def option2(df, deporte):
    columnas_deseadas = ['Athlete', 'Country', 'Discipline', 'Event', 'Medal']
    dato2 = df.loc[df['Sport'] == deporte, columnas_deseadas]
    return dato2

def option3(df):
    dato3 = df.loc[df['Medal'] == 'Gold', 'Country'].value_counts().head(10).reset_index()
    return dato3

def option4(df):
    dato4 = df.groupby(['Country'])['Medal'].count()
    dato4.plot(kind='bar', y='Medal', x='Country', title='Medallas obtenidas por país')
    plt.ylabel('Medallas')
    plt.xlabel('Paises')
    plt.show()

def option5(df):
    oro_medallas = df.loc[df['Medal'] == 'Gold']
    deporte_medallas = oro_medallas.groupby(['Sport']).size().reset_index(name='Cantidad de medallas')
    dato5 = deporte_medallas.sort_values(by='Cantidad de medallas', ascending=False).head(10)
    dato5.to_csv('Top10DeportesOro.csv', index=False)
    return dato5

def option6(df, pais):
    pais_df = df[df['Country'] == pais]
    medallas_por_deporte = pais_df.groupby('Sport')['Medal'].count().sort_values(ascending=False).head(3)
    dato6 = medallas_por_deporte.index.tolist()
    return dato6

#Throughout Heaven and Earth, I Alone Am The Honored One