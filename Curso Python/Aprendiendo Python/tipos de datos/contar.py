palabra = input("Ingrese una palabra: ")
contar = len(palabra)
print(contar)

if contar <= 4:
    print("corta")
elif contar >= 5 and contar < 9:
    print("mediana")
else:
    print("larga")
