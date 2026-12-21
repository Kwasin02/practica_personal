def getempleado(nombre,id=None): ## Al asignar una un valor a la variable ID y condicionarla con el IF podemos volver el parametro opcional
    print("Empleado")
    print(f'Nombre: {nombre}')

    if id != None:
        print(f'Id: {id}')

getempleado('Mateo')