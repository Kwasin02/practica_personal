contador=1
aprobados=0
suspendidos=0
alumnos=int(input('Ingrese la cantidad de alumnos del curso: '))

while contador<=alumnos:
    nota=float(input(f'ingrese la nota del alumno {contador}: '))    

    if nota>=3:
        aprobados+=1
    else:
        suspendidos+=1

    contador+=1

print(f'El numero de estudiantes aprobados es {aprobados}\nEl numero de estudiantes suspendidos es {suspendidos}')
