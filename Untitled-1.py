#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio individual 2
# 31/01/24
#==========================================================

print("Ingrese las notas de las clases")

Nota1 = int(input("Clase 1: "))
Nota2 = int(input("Clase 2: "))
Nota3 = int(input("Clase 3: "))
Nota4 = int(input("Clase 4: "))

ResultadoNotas = (Nota1+Nota2+Nota3+Nota3)/4

print("Su promedio es: ",ResultadoNotas)

print("Ingese su porcentaje de asistencia en las clases")

Promedio1 = int(input("Asistencia Clase 1: "))
Promedio2 = int(input("Asistencia Clase 2: "))
Promedio3 = int(input("Asistencia Clase 3: "))
Promedio4 = int(input("Asistencia Clase 4: "))

ResultadoAsistencia = (Promedio1+Promedio2+Promedio3+Promedio4)/4

print("Su promedio de asistencia es: ",ResultadoAsistencia)

if ((ResultadoNotas >= 90)and(ResultadoAsistencia >= 80)):
    print("Usted si opta para distincion academica")
else:print("Usted no opta para distincion academica")

if ((ResultadoNotas >= 75)and(ResultadoAsistencia >= 95)):
    print("Usted si opta al premio de la constancia de asistencia")
else: print("Usted no opta al premio de la constancia de asistencia")

#===Hecho por el mejor programador del mundo, ESJO===#
