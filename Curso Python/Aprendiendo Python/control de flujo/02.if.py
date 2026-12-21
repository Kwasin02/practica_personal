edad = int(input("ingrese su edad: "))

if edad > 58:
    print("puede ver la pelicula")  #es muy importante anidar (tab), si no, no se tomara en cuenta dentro del if
elif edad >  17:
    print("puedes ver la pelicula y tienes un descuento") # se evalua de arriba hacia abajo, es importante mantener el orden
else:
    print("No puedes ver la pelicula")

print("listo!")