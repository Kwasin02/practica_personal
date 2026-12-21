import sympy as sp

x=sp.symbols('x')
polinomio=(124.8676+4.9518 * x+0.1187 * x**2)
dervpoli=sp.diff(polinomio,x)
dervpoli2=sp.diff(polinomio,x,2)

pc1=sp.solve(dervpoli)


print(pc1)

Evaldervpoli2_12=dervpoli2.evalf(subs={x:12.1286600483254})
Evaldervpoli2_43=dervpoli2.evalf(subs={x:43.7509848252843})

Alturamaxima= dervpoli2.evalf(subs={x:12.1286600483254})

print(Evaldervpoli2_12,'y', Evaldervpoli2_43)

print('La altura Maxima es:',Alturamaxima)







# print('para el Polinomio',polinomio)
# print('su primera derivada es', dervpoli)
# print('su segunda derivada es', dervpoli2)
