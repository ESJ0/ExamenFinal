#==========================================================
# Universidad del Valle de Guatemala
# Algoritmos y progra basica
# Jose Abril 
# Seccion: 60
# 
# Erick Marroquin - 123456
# Ejercicio Individual #5
# 05/04/2024
#==========================================================

c = 'AGTACACGTTATTCCACAGTCTATAGACGGGTAATGACAATGAGGCTCGGAGAGATTCGTTAAACCCTCAGAAACGTGAATTTAGTCGGCGAATGATGGGTGCCTGCGGACCTATCACAGGCTGGGCCGACGATTAACCGAGCAAATCCATTGCCGATACCCCGATGTTCGAGGAGTGGAGTAGTAGAAGAAATTGCAGGGCAACTTAAGAGTGTGAATTTAGCGGCAAATTGTCACGGCAATCAGAGCATAGGCCGATAACAATAATATTGGGTACTTCACGAACTTATATGAATGGCCGCCGTCACCGATCCGGAACGCCACTTGGTCGGATCGTTTATAGGACTGAGGAGCTAAGCTTCAATACGATACTAGGTGACAGCGCTATTAAGTGAGGAGACGCGGTCTCGATTGGTGAATTGGACCAAATAAATGTTGAATACGGTGTAGATATTAATATGTGTACCACAACAGAAGATATCAGTACTCAGAGTACGTCGCGTAGAGTAGTTCCTTGGTACAGTGAGCACAAATCGGATATGTTACGATGACTTCTAGACCGCTGCCTGCGATTTAATCCGCTAAAAGGAGCTTTTTCTTATCCCCCTGATAACGCAGAAAGGTCTCAACTGAGCCTGGCGTGATTGTTGTGACGACCATGGGGCGGTAAATTATGTGACTGTGTAGCCGGTGCTTTAGCTATTATTGTGAGTAGGTGTTTCGAATCGAAGCATCGTGGTCTTCCAAGTCATCATCTAAATGCGTGAGTATTATCCAAAAGGTGTAATCAACCGATCCCTCTCGCGCTGGAGTGTGCTACCGGCAGGTTGCCTGAAGTATGAACCGGTGGCCAAATCGGTCCTGGATGATTTTCAGATGCCCATTTCTTGGGAGACCAGGCAACTAGAGCGAGACTGACGCCCTATCTAGGCTCTTCGGCCTCCGCGTTCCATTCATCGGTTATGCGATCTGGCTTTAGATGAGGGACGCATACTTGCGA'

opcion = 'whataver'

while opcion != '0':
    opcion = input("Ingrese '0' para salir.\nIngrese '1' para contar las bases nitroenadas.\nIngrese '2' para ver la cadena complementaria.\nIngrese '3' para calcular el indice de GC.\nIngrese '4' para calcular el peso total de la cadena.\nIngrese el numero de la actividad que quiere realizar: ")
    print('\n')
    if opcion =='0':
        
        print("Adios, hasta luego.")

    elif opcion == '1':
        print('¿Cuantas veces se encuentra cada una de las bases nitrogenadas en la cadena?: ')
        print('\n')
        print('A -',c.count('A'))
        print('T -',c.count('T'))
        print('G -',c.count('G'))
        print('C -',c.count('C'))
        print('\n')

    elif opcion == '2':
        print('¿Como quedaria la cadena complementaria?: ')
        print('\n')
        d = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
        c = ''.join(d[bases] for bases in c)
        print('Quedaria de la siguiente manera: ',c)
        print('\n')

    elif opcion == '3':
        print('¿Cual seria el indice de GC?: ')
        print('\n')
        cG = c.count('G')
        cC = c.count('C')
        cLongitud = len(c)
        print('El indice de GC seria:', ((cG + cC)/cLongitud))
        print('\n')

    elif opcion == '4':
        print('¿Cual es el peso de la cadena?: ')
        print('\n')
        TablaDePesos = {'AAT': 2,'ATA': 4,'TAG': 18,'CTG': 9}
        Codones = [c[i:i+3] for i in range(0,len(c), 3)]
        cP = sum(TablaDePesos.get(elementos, 0) for elementos in Codones)
        print('El peso de la cadena es: ', cP)
        print('\n')

#Throughout Heaven and Earth, I Alone Am The Honored One