def calculadora(n1,n2,basicas=False):
    suma=n1+n2
    resta=n1-n2
    multi=n1*n2
    div=n1/n2

    cadena= ''
    cadena+='suma: ' + str(suma)
    cadena+='\n'
    cadena+='resta: ' +str(resta)
    cadena+='\n'
    cadena+='multiplicacion: ' + str(multi)
    cadena+='\n'
    cadena+='Division: ' +str(div)
    
    return cadena

print(calculadora(5,5))


def getname(nombre):
    texto=f'el nombre es {nombre}'
    return texto
def getlastname(lastname):
    texto=f'Su apellido es {lastname}'
    return texto

def fullname(nombre, lastname): 
    texto=getname(nombre) + ' '+ getlastname(lastname)
    return texto

print(fullname('Mateo','Gomez'))
##Pueden existir funciones que invoque 2 o mas funciones en este caso fullname invoca a getname y lastname
