import sympy as sp
import pandas as pd

t = sp.symbols('t')

# Polinomio que representa la altura del dron
polinomio_altura = 124.8676 + 4.9518 * t + 0.1187 * t**2
# Derivar el polinomio (primera derivada)
derivada_polinomio = sp.diff(polinomio_altura, t)
# Convertir la derivada a función numérica
f_prime = sp.lambdify(t, derivada_polinomio)

# Método de bisección para encontrar la raíz
def biseccion(f, a, b, tol):
    iteraciones = []
    
    while (b - a) / 2 > tol:
        c = (a + b) / 2  # Punto medio
        f_c = f(c)
        
        iteraciones.append([a, b, c, f_c])  # Almacenar la iteración actual
        
        if f_c == 0:
            break  # Encontramos la raíz exacta
        elif f(a) * f_c < 0:
            b = c  # El cambio de signo está en [a, c]
        else:
            a = c  # El cambio de signo está en [c, b]
    
    iteraciones.append([a, b, (a + b) / 2, f((a + b) / 2)])  # Última iteración
    return (a + b) / 2, pd.DataFrame(iteraciones, columns=['a', 'b', 'c (punto medio)', 'f(c)'])
# Definir el intervalo inicial y la tolerancia
a_intervalo = 0
b_intervalo = 24
tolerancia = 1e-4
# Aplicar el método de bisección
t_max, tabla_iteraciones = biseccion(f_prime, a_intervalo, b_intervalo, tolerancia)
# Evaluar la altura máxima
altura_maxima = polinomio_altura.evalf(subs={t: t_max})
print(f"La altura máxima se alcanza en t = {t_max:.4f} segundos")
print(f"La altura máxima es: {altura_maxima:.4f} metros")
# Mostrar la tabla de iteraciones
print(tabla_iteraciones)
