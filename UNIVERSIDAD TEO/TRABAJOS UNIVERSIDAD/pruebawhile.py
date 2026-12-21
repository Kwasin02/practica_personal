n=0
sumasalarios=0
contador=0
salario=input("Ingrese los salarios: ")
while (n>10):
    n+=1
    sumasalarios+=salario
    if(salario > 1000):
        contador+=1
print(f"la suma de sus salarios es {sumasalarios} y los mayores a 1000 son: {contador}")    

