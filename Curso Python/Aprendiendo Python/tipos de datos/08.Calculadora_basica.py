n1 = int(input("Ingresa primer numero: "))
n2 = int(input("Ingresa segundo numero: "))

suma = n1 + n2
res = n1 - n2
div = n1 / n2
mult = n1 * n2

mensaje=f""""     
Para los numeros {n1} y {n2},
el resultado de la suma es {suma},
el resultado de la resta es {res},
el resultado de la división es {div},
el resultado de la multiplicación es {mult}
"""                                             #ingreso la f al principio para que mis variables funcionen en el texto

print(mensaje)