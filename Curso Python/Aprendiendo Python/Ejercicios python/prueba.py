print('Para saber a que siglo pertenece un año, ingrese a la opcion 1.\nPara saber a que año pertenece un siglo ingrese a la opcion 2')
opcion= int(input('ingrese el numero de opcion: '))
if opcion == 1:
    anho = int(input  ("ingrese un año "))
    siglo =int ((anho/100) + 1)
    print('pertenece al siglo ' + str(siglo))
elif opcion == 2:
    primersiglo = int(input('ingrese un siglo '))
    primeranho = int((primersiglo * 100)- 100)
    print('pertenece al año ' + str(primeranho))
