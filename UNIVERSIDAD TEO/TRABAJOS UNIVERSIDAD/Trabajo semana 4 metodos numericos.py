import sympy as sp

# Definir la variable simbólica
t = sp.symbols('t')

# Definir el polinomio P(t) dado
polinomio = (59.3642 + 34.3745 * (t - 1.4)
       - 3.7545 * (t - 1.4) * (t - 4.4)
       + 0.0895 * (t - 1.4) * (t - 4.4) * (t - 7.4)
       - 0.0075 * (t - 1.4) * (t - 4.4) * (t - 7.4) * (t - 10.4)
       - 0.0015 * (t - 1.4) * (t - 4.4) * (t - 7.4) * (t - 10.4) * (t - 13.4))

# Derivada del polinomio P(t)
polinomio_deriv = sp.diff(polinomio, t)

# Función para aplicar el método de Newton para encontrar el tiempo cuando P(t) = 150
def newton_method(P, P_deriv, t_init, tol=1e-4, max_iter=100):
  
    # Aplica el método de Newton para encontrar el valor de t cuando P(t) = 150.
    # param P: El polinomio de interpolación.
    # param P_deriv: La derivada del polinomio.
    # param t_init: Valor inicial aproximado de t.
    # param tol: Tolerancia para el criterio de parada.
    # param max_iter: Número máximo de iteraciones.
    # return: El valor de t encontrado.
    
    t_value = t_init  # Valor inicial de t
    for _ in range(max_iter):
        p_value = P.subs(t, t_value) - 150  # Queremos que P(t) = 150
        p_deriv_value = P_deriv.subs(t, t_value)
        if abs(p_value) < tol:
            return t_value  # Si estamos suficientemente cerca de la solución
        t_value = t_value - p_value / p_deriv_value  # Método de Newton
    return None  # Si no converge

# Calcular el tiempo que el dron alcanza los 150 metros usando el método de Newton
T_INICIAL = 3  # Valor inicial aproximado para t
t_solucion = newton_method(polinomio, polinomio_deriv, T_INICIAL)

# Mostrar el polinomio, su derivada y la solución encontrada
print('El polinomio es:', polinomio)
print('La derivada del polinomio es:',polinomio_deriv)
print('El valor solucion es:', t_solucion) 
