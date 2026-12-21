### Variable local solo dentro de la funcion

frase= 'me gusta el pollo'

print(frase)

def holamundo():
    frase1='hola mundo'## si comento esta linea usaria la variable global, pero sin comentarla una es global y la otra es local
    global oracion #con esto lo vuelvo una variable global
    oracion = 'pan'
    
    return frase1,oracion

print(holamundo())
print("fuera: "+ oracion)


### Variable global dentro y fuera de la funcion