def tablasdemult(numero):
    print(f'Esta es la tabla de multiplicar del numero {numero}')
    
    for i in range(1,11):
        print(f'{numero} X {i} = {numero*i}')
        i+=1

numero=int(input('Ingrese un numero para ver su tabla: '))

tablasdemult(numero)

for numtabla in range(1,11):
    tablasdemult(numtabla)
    print('\n')