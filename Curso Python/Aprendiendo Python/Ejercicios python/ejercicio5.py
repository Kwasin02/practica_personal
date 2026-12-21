n1=int(input('ingrese su primer numero: '))
n2=int(input('ingrese su segundo numero: '))
if n1<n2:
    for i in range(n1,(n2+1)):
        print(n1)
        n1+=1
else:
    print('el numero 1, debe ser menor al numero 2')