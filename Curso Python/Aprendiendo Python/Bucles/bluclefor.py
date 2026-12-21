resultado=0


for i in range (0,5):
    print(f"voy en el numero {i}")
    resultado+=i

print(resultado)

#ejemplo tabla de multiplicar

numero=int(input('Ingrese un numero para enseñarle su tabla de multiplicar '))

for i in range(1,11):
    operacion= i*numero
    print(f"{numero}x{i}={operacion}")