import sympy as sp
import pandas as pd

# Definir la variable simbólica
t = sp.symbols('t')

# Polinomio que representa la altura del dron
polinomio_altura = 124.8676 + 4.9518 * t + 0.1187 * t**2

# Derivar el polinomio (primera derivada)
derivada_polinomio = sp.diff(polinomio_altura, t)

# Convertir la derivada a función numérica
f_prime = sp.lambdify(t, derivada_polinomio)
f_polinomio = sp.lambdify(t, polinomio_altura)

# Método de bisección para encontrar la raíz
def biseccion(f, a, b, tol):
    iteraciones = []
    i = 0  # Contador de iteraciones
    
    while (b - a) / 2 > tol:
        c = (a + b) / 2  # Punto medio
        f_c = f(c)
        altura = f_polinomio(c)  # Evaluar el polinomio en el punto medio (altura)
        
        iteraciones.append([i, a, b, c, altura])  # Almacenar la iteración actual
        i += 1  # Incrementar el contador de iteración
        
        if f_c == 0:
            break  # Encontramos la raíz exacta
        elif f(a) * f_c < 0:
            b = c  # El cambio de signo está en [a, c]
        else:
            a = c  # El cambio de signo está en [c, b]
    
    # Almacenar la última iteración
    c = (a + b) / 2
    altura = f_polinomio(c)
    iteraciones.append([i, a, b, c, altura])
    
    return c, pd.DataFrame(iteraciones, columns=['Iteración', 't0', 't1', 'tcalculado', 'metros'])

# Definir el intervalo inicial y la tolerancia
a_intervalo = 0
b_intervalo = 24
tolerancia = 1e-4

# Aplicar el método de bisección
t_max, tabla_iteraciones = biseccion(f_prime, a_intervalo, b_intervalo, tolerancia)

# Evaluar la altura máxima
altura_maxima = polinomio_altura.evalf(subs={t: t_max})

# Mostrar la altura máxima y el tiempo en que se alcanza
print(f"La altura máxima se alcanza en t = {t_max:.4f} segundos")
print(f"La altura máxima es: {altura_maxima:.4f} metros")

# Mostrar la tabla de iteraciones
print("\nTabla de Iteraciones:")
print(tabla_iteraciones)
