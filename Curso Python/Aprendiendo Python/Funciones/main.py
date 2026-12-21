#las funciones son un conjunto de instruccines agrupadas bajo un nombre completo que pueden reutilizarse invocando la funcion cuantas veces sea necesario
## def nombredemifuncion(parametros):
    #bloque/conjunto de instrucciones
##para invocarla uso: nombredemifuncion(parametros)


## Asi defino la funcion
def muestranombres():
    print('Teo')
    print('Tefa')
    print('el amor de mi vida')
    print('\n')

## Invocar la funcion
muestranombres()
muestranombres()
muestranombres()

## Ejemplo con parametros

def muestratunombre(nombre):
    print(f'tu nombre es: {nombre}')

nombre=input("Ingresa tu nombre: ")

muestratunombre(nombre)