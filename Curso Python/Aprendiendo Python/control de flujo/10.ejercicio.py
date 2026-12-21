#construir una calculadora, que sea interactiva
## le debo indicar al usuario que debe ingresar un numero
### le indico que ingrese una operacion
#### le indico que ingrese otro numero
##### debo mostrar los resultados de la operaciony debo guardarlo como el primer numero

print(" Hola, esta es su calculadora ¿que desea hacer? \n Para salir escriba salir \n Las operaciones son suma, rest, multi, div ")


n1 = int(input("Ingrese el primer numero: "))

operacion = input("ingrese la operacion a realizar: ")

n2 = int(input("Ingrese el siguiente numero: "))

while operacion != "salir":
    if operacion.lower() == "+": 
        resultado = n1 + n2
        print(f"su resultado es:{resultado} ")
        operacion = input("Que desea realizar: ")
        if operacion == "salir": 
            break
        n1 = resultado
        n2 = int(input("Ingrese el siguiente numero: "))
    elif operacion.lower() == "-": 
        resultado = n1 - n2
        print(f"su resultado es:{resultado} ")
        operacion = input("Que desea realizar: ")
        if operacion == "salir": 
            break
        n1 = resultado
        n2 = int(input("Ingrese el siguiente numero: "))
    elif operacion.lower() == "/": 
        resultado = n1 / n2
        print(f"su resultado es:{resultado} ")
        operacion = input("Que desea realizar: ")
        if operacion == "salir": 
            break
        n1 = resultado
        n2 = int(input("Ingrese el siguiente numero: "))
    elif operacion.lower() == "*": 
        resultado = n1 * n2
        print(f"su resultado es:{resultado} ")
        operacion = input("Que desea realizar: ")
        if operacion == "salir": 
            break
        n1 = resultado
        n2 = int(input("Ingrese el siguiente numero: "))