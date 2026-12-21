
import numpy as np
import matplotlib.pyplot as plt

# Datos iniciales de tiempo (t) y altura (h)
t = np.array([1.4, 4.4, 7.4, 10.4, 13.4, 16.4])
h = np.array([59.3642, 162.0872, 231.4202, 267.3632, 269.9162, 239.4792])

# Ajuste polinomial de grado 2
coeficientes = np.polyfit(t, h, 2)
polinomio = np.poly1d(coeficientes)

# Mostrar los coeficientes del polinomio
print(f'Polinomio de grado 2 obtenido: {polinomio}')

# Generar puntos para la curva ajustada
t_vals = np.linspace(min(t), max(t), 100)
h_vals = polinomio(t_vals)

# Graficar los puntos originales y la curva ajustada
plt.scatter(t, h, color='red', label='Datos originales')
plt.plot(t_vals, h_vals, color='blue', label=f'Ajuste polinomial de grado 2')

# Etiquetas y título
plt.xlabel('Tiempo (s)')
plt.ylabel('Altura (m)')
plt.title('Ajuste Polinomial de Grado 2 para el Comportamiento del Dron')
plt.legend()

# Mostrar la gráfica
plt.show()