#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio Individual #5
# 16/04/2024
#==========================================================

a = ['Cactus', 'Ficus', 'Helechos', 'Orquideas']
b = ['Guantes', 'Pala', 'Rastrillo', 'Regadera']
c = ['Girasol', 'Tomate', 'Tulipan', 'Zanahoria']
d = ['Bancas','Estatuas', 'Faroles', 'Macetas']
e = ['Abono', 'Fertilizante', 'Pesticida', 'Tierra de macetas']

a.sort()
b.sort()
c.sort()
d.sort()
e.sort()

Pasillo = {'Pasillo A': a, 'Pasillo B': b, 'Pasillo C': c, 'Pasillo D': d, 'Pasillo E': e}

Departamentos = ['Plantas Del Interior', 'Herramientas De Jardineria', 'Semillas Y Bulbos', 'Decoracion De Jardin', 'Cuidado De Plantas']

mezcla = {}
mezcla['Plantas Del Interior'] = a
mezcla['Herraminetas De Jardineria'] = b
mezcla['Semillas Y Bulbos'] = c
mezcla['Decoracion De Jardin'] = d
mezcla['Cuidado De Plantas'] = e


opcion = 'whatever'

while opcion != '0':
    opcion = input("Ingrese '0' para salir.\nIngrese '1' para agregar departamento.\nIngrese '2' para agregar algun articulo.\nIngrese '3' articulo para eliminar algun articulo.\nIngrese '4' para eliminar algun departamento,\nIngrese '5' para imprimir resultados.\n\nIngrese el numero de la actividad que quiere relizar: ")
    print('\n')
    if opcion =='0':
        
        print("Adios, hasta luego.")

    elif opcion == '1':
        depa = input('Ingrese que departamneto quiere agregar: ').title()
        if depa not in mezcla:
            print('\n')
            p = input('Ingrese la "Pasillo" y la letra de pasillo del nuevo departamento: ').title()
            if p not in Pasillo:
                Pasillo[p] = []
                mezcla[depa] = Pasillo[p]
                print('\n')
                print('Pasillo agragado exitosamente.')
                print('\n\n')
            else:
                print('Ese pasillo ya existe')
                print('\n\n')
            print ('Departamento agregado exitosamente.')
            print('\n\n')
        else: 
            print('Ese departamento ya existe.')
            print('\n\n')

    elif opcion == '2':
        depa= input('Ingrese el departamento en el que quiere agregar el articulo: ').title()
        if depa in mezcla:
            print('\n')
            dato2 = input('Ingrese que articulo quiere agregar: ').title()
            mezcla[depa].append(dato2)
            mezcla[depa].sort()
            print('\n')
            print ('Articulo agregado exitosamente.')
            print('\n\n')
        else:
            print('\n')
            print ('El departamento ingresado no existe.')
            print('\n\n')

    elif opcion == '3':
        depa= input('Ingrese el departamento en el que quiere eliminar el articulo: ').title()
        if depa in mezcla:
            print('\n')
            dato3 = input('Ingrese que articulo quiere eliminar: ').title()
            if dato3 in mezcla[depa]:
                mezcla[depa].remove(dato3)
                print('\n')
                print ('Articulo eliminado exitosamente')
                print ('\n\n')
            else:
                print('\n')
                print ('El articulo no existe')
                print ('\n\n')
        else:
            print('\n')
            print('El departamento no existe')
            print('\n\n')

    elif opcion == '4':
        depa = input('Ingrese que departamneto quiere eliminar: ').title()
        print('\n')
        if depa in mezcla:
            sure = input('¿Estas seguro de que quieres eliminar esta actividad?: ')
            print('\n')
            if sure == 'si':
                del mezcla[depa]
                print('\n')
                print('Departamento eliminado exitosamente')
                print('\n\n')
            elif sure == 'no':
                print('\n')
                print('Accion cancelada')
                print('\n\n')
        else:
            print('\n')
            print ('El departamento ingresado no existe')
            print('\n\n')

    elif opcion == '5':
        for reactivos, productos in  mezcla.items():
            print(f'Departamento {reactivos}:')
            for reactivos2, productos2 in Pasillo.items():
                if any(item in productos2 for item in productos):
                    print(f'-{reactivos2}: {", ".join(item for item in productos2 if item in productos)}')
                    print('\n\n')

#Throughout Heaven and Earth, I Alone Am The Honored One