c1 = input('Ingrese su password: ')

puntos = 0

contador =sum (1 for caracter in c1 if caracter.upper())
if contador >= 1:
    puntos += 5
else: 
    puntos += 0

contador =sum (1 for caracter in c1 if caracter.islower())
if contador >= 1:
    puntos += 5
else: 
    puntos += 0

contador =sum (1 for caracter in c1 if caracter.isdigit())
if contador >= 1:
    puntos += 10
else: 
    puntos += 0

if len(c1) > 10:
    puntos += 5
else: 
    puntos += 0

if c1 == c1.count(','or';'or':' or '.' or '+' or '-'):
    if contador >= 1:
        puntos += 5
    else: 
        puntos += 0


contador =sum (1 for caracter in c1 if caracter.isspace())
if contador >= 1:
    puntos -= 5
else: 
    puntos += 0

if c1 == 'Password':
    puntos -= 50
else:
    puntos += 0

print('Su puntuaje es: ', puntos)



        
