#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio en clase 1
# 31/01/24
#==========================================================

print("Banco UVG")

Fecha1 = input("Ingrese La Fecha: ")
Fecha = Fecha1
print("La fecha es: ",Fecha)

Nombre1 = input("Ingrese Su Nombre: ")
Nombre = Nombre1
print("Nombre: ",Nombre)

Nit1= input("Ingrese Su NIT: ")
Nit = Nit1
print("NIT: ", Nit)

Ingresos1 = int(input("Ingrese Sus Ingresos: "))
Ingresos = Ingresos1
print("Ingresos: ", Ingresos1)

Gastos1 = int(input("Ingrese Sus Gastos: "))
Gastos = Gastos1
print("Gastos: ", Gastos1)

if (((Gastos/Ingresos)*100)>55):
    print("Usted es apto a optar por una trajeta")
else:print("Usted no es apto par optar por una trajeta")

if(Ingresos>20000):
    print("Categoria A")
    print("Limite de credito: Q.25,000.00-US$ 3,125")
    print("Seguro: Q.500")
    print("****************************")
    print("Comnetario general: El saldo en dolares se estimo en Q.8.00 po US$1")

if(Ingresos>=10001)and(Ingresos<=20000):
    print("Categoria B")
    print("Limite de credito: Q.15,000.00-US$ 1,875")
    print("Seguro: Q.450.00")
    print("****************************")
    print("Comnetario general: El saldo en dolares se estimo en Q.8.00 po US$1")

if(Ingresos<10000):
    print("Categoria C")
    print("Limite de credito: Q.5,000.00-US$ 625.00")
    print("Seguro: Q.250.00")
    print("****************************")
    print("Comnetario general: El saldo en dolares se estimo en Q.8.00 po US$1")

#===Hecho por el mejor programador del mundo, ESJO===#