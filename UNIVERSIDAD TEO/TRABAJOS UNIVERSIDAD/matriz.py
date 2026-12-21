import numpy as np

# Datos de entrada
n = 6
sum_xi = 53.4
sum_xi2 = 1230
sum_xi3 = 632.76
sum_xi4 = 8435.064
sum_yi = 1159.5972
sum_xiyi = 12833.71628
sum_xi2yi = 157721.4144

# Matriz de coeficientes (lado izquierdo)
A = np.array([
    [n, sum_xi, sum_xi2],
    [sum_xi, sum_xi2, sum_xi3],
    [sum_xi2, sum_xi3, sum_xi4]
])

# Vector del lado derecho
B = np.array([sum_yi, sum_xiyi, sum_xi2yi])

# Resolver el sistema de ecuaciones lineales
coeficientes = np.linalg.solve(A, B)

# Mostrar los coeficientes
a0, a1, a2 = coeficientes
print(f"Coeficientes: a0 = {a0}, a1 = {a1}, a2 = {a2}")

# Polinomio ajustado: y = a0 + a1 * x + a2 * x^2
def polinomio(x):
    return a0 + a1 * x + a2 * x**2

# Ejemplo de uso
x_valores = [1.4, 4.4, 7.4, 10.4, 13.4, 16.4]  # Aquí puedes colocar tus valores de 'x'
y_ajustados = [polinomio(x) for x in x_valores]

print("Valores ajustados para y:")
for x, y in zip(x_valores, y_ajustados):
    print(f"x = {x}, y = {y}")
