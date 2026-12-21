#Funcion simple

def saludar():
    print('hola lindos')
#funcion con parametros
nombre=input('Cual es tu nombre? ')
sexo=input('Cual es tu sexo? ')

def saludo2(nombre, sexo):
    sexo=sexo.lower()
    if sexo=='mujer':
        adjetivo='reina'
    elif sexo=='hombre':
        adjetivo='rey'
    else:
        adjetivo='crack' 

    print(f'hola {nombre}, mi {adjetivo}, como andas?')

saludo2(nombre,sexo)

num=input('ingrese un numero:')
def calculo(num):
    chars='abcdefghijk'
    num_entero=str(num)
    num=int(num_entero[0])
    c1=num-2
    c2=num
    c3=num-10
    pwd=f"{chars[c1]}{chars[c2]}{chars[c3]}{num_entero*2}"
    print(pwd) 

calculo(num)