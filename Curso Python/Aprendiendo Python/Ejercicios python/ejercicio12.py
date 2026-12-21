#escribir un programa que añada valores a una lista mientras su valor sea inferior a 120
## Usar While y for

collection=[]

for i in range(0,120):
    collection.append(f'elemento-{i}')
    print('mostrando el ' + collection[i])

print(collection)


contador=0

while contador<120:
    collection.append(contador)
    contador+=1

print(collection)