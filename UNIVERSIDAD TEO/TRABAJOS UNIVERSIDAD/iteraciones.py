import sympy as sp
import pandas as pd  # Asegúrate de tener pandas instalado: pip install pandas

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
    # Inicializar una lista para almacenar las iteraciones
    iteraciones = []
    
    t_value = t_init  # Valor inicial de t
    prev_t_value = None  # Para calcular el error
    
    for i in range(max_iter):
        p_value = P.subs(t, t_value) - 150  # Queremos que P(t) = 150
        p_deriv_value = P_deriv.subs(t, t_value)
        
        # Calcular el error si no es la primera iteración
        error = abs(t_value - prev_t_value) if prev_t_value is not None else None
        iteraciones.append([i + 1, t_value, p_value, p_deriv_value, t_value, error])  # Guardar la iteración actual
        
        if abs(p_value) < tol:
            # Retornar el valor de t y las iteraciones
            return t_value, iteraciones
        
        prev_t_value = t_value  # Actualizar el valor anterior de t
        t_value = t_value - p_value / p_deriv_value  # Método de Newton
    
    return None, iteraciones  # Si no converge

# Calcular el tiempo que el dron alcanza los 150 metros usando el método de Newton
T_INICIAL = 3  # Valor inicial aproximado para t
t_solucion, iteraciones = newton_method(polinomio, polinomio_deriv, T_INICIAL)

# Mostrar el polinomio, su derivada y la solución encontrada
print('El polinomio es:', polinomio)
print('La derivada del polinomio es:', polinomio_deriv)
print('El valor solucion es:', t_solucion)

# Crear un DataFrame para mostrar las iteraciones
df_iteraciones = pd.DataFrame(iteraciones, columns=["Iteración", "x₀", "f(x₀)", "f'(x₀)", "xᵢ", "Error"])

# Mostrar la tabla de iteraciones
print(df_iteraciones)
