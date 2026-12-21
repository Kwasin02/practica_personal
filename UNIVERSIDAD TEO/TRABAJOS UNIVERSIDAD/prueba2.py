import sympy as sp

# Definir la variable simbólica
x = sp.symbols('x')

# Polinomio que representa la altura del dron
polinomio = 124.8676 + 4.9518 * x + 0.1187 * x**2

# Derivar el polinomio
dervpoli = sp.diff(polinomio, x)

# Segunda derivada del polinomio
dervpoli2 = sp.diff(polinomio, x, 2)

# Resolver la derivada igual a cero (puntos críticos)
pc1 = sp.solve(dervpoli)

print(f"Puntos críticos: {pc1}")

# Evaluar la segunda derivada en dos puntos específicos
Evaldervpoli2_12 = dervpoli2.evalf(subs={x: 12.1286600483254})
Evaldervpoli2_43 = dervpoli2.evalf(subs={x: 43.7509848252843})

# Evaluar el polinomio original en el punto crítico para encontrar la altura máxima
Alturamaxima = polinomio.evalf(subs={x: pc1[0]})

print(f"Evaluación de la segunda derivada en x=12.13: {Evaldervpoli2_12}")
print(f"Evaluación de la segunda derivada en x=43.75: {Evaldervpoli2_43}")

# Imprimir la altura máxima (valor del polinomio en el punto crítico)
print(f"La altura máxima es: {Alturamaxima}")
