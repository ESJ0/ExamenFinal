#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Seccion: 60
# 
# Erick Marroquin - 123456
# Asistencia
# 15/03/2024
#==========================================================

c1 = "jose alberto abril suchite"
print("¿Cuál es el largo de su nombre completo (contando los espacios)?: ")
print(len(c1))
print("Imprima en pantalla su nombre completo solo el minúsculas: ")
print(c1.lower())
print("Imprima en pantalla su nombre completo solo en mayúsculas: ")
print(c1.upper())
print("¿Cuántas veces se repite la letra “e” en su nombre?: ")
print(c1.count("e"))
print("Reemplace todas las letras 'a' en su nombre por el símbolo '%': ")
print(c1.replace("a","%"))
print("Imprima la primera letra de su nombre: ")
print(c1[0])
print("Imprima la última letra de su nombre: ")
print(c1[-1])
print("Usando un ciclo FOR imprima todos los caracteres de su nombre: ")
for letra in c1:
    print(letra)
print("Usando un ciclo WHILE imprima todos los caracteres de su nombre: ")
margen = 0
while margen < (len(c1)):
    print(c1[margen])
    margen += 1
print("Utilizando el ciclo de su elección, cuente cuántas vocales tiene su nombre: ")
v = 0
for letra in c1:
    if letra=="a" or letra=="e" or letra=="i" or letra=="o" or letra=="u":
        v = v+1
print(v)       
print("Utilizando la función count determine cuántos espacios hay en su nombre completo: ")       
print(c1.count(" "))
print("Utilizando la función len y las respuestas de las preguntas 10 y 11 defina cuántas consonantes tiene su nombre: ")
print(len(c1)-c1.count(" ")-v)
print(c1[len(c1)-1])
