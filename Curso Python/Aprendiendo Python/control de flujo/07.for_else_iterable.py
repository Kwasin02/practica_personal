buscar = 9
for numero in range(5):  #Range(5) es un iterable como listas y tuplas
    if numero == buscar: 
        print (numero)
        print("encontrado", buscar)
        break #sirve para detener la ejecucion del codigo
else: 
    print("no se encontro el numero buscado :/")


for char in "ultimate python":
    print(char)