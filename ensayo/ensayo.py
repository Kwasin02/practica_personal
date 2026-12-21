clientes = []

def registro():
    print("registro del cliente")
    nombre = input("Ingrese su nombre: ")
    apellido = input("Ingrese su apellido: ")
    correo = input("Ingrese su correo electrónico: ")

    return {"nombre": nombre, 
            "apellido" :apellido, 
            "correo": correo} 

def mostrar_clientes(clientes):
    print("Lista de clientes registrados:")
    if not clientes:
        print("No hay clientes registrados.")
    else: 
        for cliente in clientes:
            print(f"Nombre: {cliente['nombre']}, Apellido: {cliente['apellido']}, Correo: {cliente['correo']}")

def buscar_cliente(clientes):
    nombre_buscar=input("ingrese el nombre del cliente que desea buscar: ").lower()
    if nombre_buscar:
        for cliente in clientes:
            if cliente['nombre'].lower()== nombre_buscar:
                print(f"Cliente encontrado: Nombre: {cliente['nombre']}, Apellido: {cliente['apellido']}, Correo: {cliente['correo']}")
                return cliente
        else:
            print("Cliente no encontrado.")  
            return None

def obtener_clientes(clientes,nombre_buscar):
    for cliente in clientes:
        if cliente['nombre'].lower() == nombre_buscar.lower():
            return cliente
    return None

def editar_cliente(clientes):
    nombre_buscar = input("Ingrese el nombre del cliente que desea editar: ").lower()

    cliente= obtener_clientes(clientes, nombre_buscar)
    if cliente:   
        print(f"Cliente encontrado: Nombre: {cliente['nombre']}, Apellido: {cliente['apellido']}, Correo: {cliente['correo']}")
        nuevo_nombre = input("Ingrese el nuevo nombre (deje en blanco para mantener el actual): ")
        nuevo_apellido = input("Ingrese el nuevo apellido (deje en blanco para mantener el actual): ")
        nuevo_correo = input("Ingrese el nuevo correo electrónico (deje en blanco para mantener el actual): ")
        if nuevo_nombre:
            cliente['nombre'] = nuevo_nombre
        if nuevo_apellido:
            cliente['apellido'] = nuevo_apellido
        if nuevo_correo:
            cliente['correo'] = nuevo_correo

        print("Cliente actualizado exitosamente.")
        return
    else:
        print("Cliente no encontrado.")

def eliminar_cliente(clientes):
    nombre_buscar = input("Ingrese el nombre del cliente que desea eliminar: ").lower()
    if nombre_buscar:
        for i, cliente in enumerate(clientes):
            if cliente['nombre'].lower() == nombre_buscar:
                print(f"Cliente encontrado: Nombre: {cliente['nombre']}, Apellido: {cliente['apellido']}, Correo: {cliente['correo']}")
                confirmacion = input("¿Está seguro de que desea eliminar este cliente? (si/no): ").strip().lower()
                if confirmacion in ["si", "sí", "s"]:
                    del clientes[i]
                    print("Cliente eliminado exitosamente.")
                else:
                    print("Eliminación cancelada.")
                return
        else:
            print("Cliente no encontrado.")


while True:
    print("Menu de opciones:    ")
    print("1. Registrar un nuevo cliente")
    print("2. Mostrar clientes registrados")
    print("3. Buscar un cliente por nombre")
    print("4. Editar un cliente")
    print("5. Eliminar un cliente")
    print("6. Salir")
    try:
        respuesta = int(input("Ingrese el número de la opción que desea realizar: "))
    except ValueError:
        print("Entrada inválida. Por favor, ingrese un número.")
        continue
    if respuesta not in [1, 2, 3, 4, 5, 6]:
        print("Opción inválida. Por favor, ingrese un número válido.")
    elif respuesta == 1:
        usuario = registro()
        clientes.append(usuario)
        while True:
            continuar = input("¿Desea registrar otro cliente? (si/no): ").strip().lower()
            if continuar in ["si","sí","s"]:
                usuario = registro()
                clientes.append(usuario)
            else:
                break
    elif respuesta == 2:
        if not clientes:
            print("No hay clientes registrados.")
        else:
            mostrar_clientes(clientes)  
    elif respuesta == 3:
        if not clientes:
            print("No hay clientes registrados.")
        else:
            buscar_cliente(clientes)

    elif respuesta == 4:
        if not clientes:
            print("No hay clientes registrados.")
        else:
            editar_cliente(clientes)
    elif respuesta == 5:
        if not clientes:
            print("No hay clientes registrados.")
        else:
            eliminar_cliente(clientes)
    elif respuesta == 6:
        print("Saliendo del programa...")
        break

