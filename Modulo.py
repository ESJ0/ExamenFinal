

def opcion1(data, data2):
    data2 = data['Athlete'].value_counts().head(5)
    return data2

def opcion2(data, deporte):
    data2 = data.loc[data['Sport'] == deporte]
    return data2

def opcion3(data, data2):
    data2 = data.loc[data['Medal'] == 'Gold'].value_counts().head(10)