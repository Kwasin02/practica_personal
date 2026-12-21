import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

# Datos de ejemplo: estos pueden ser reemplazados por tus datos reales
x = np.array([0, 1, 2, 3, 4, 5])  # Puntos en x
y = np.array([0, 1, 0, 1, 0, 1])  # Puntos en y (valores en f(x))

# Crear el trazador cúbico
cs = CubicSpline(x, y, bc_type='natural')  # 'natural' para una spline cúbica natural

# Generar valores interpolados
x_new = np.linspace(min(x), max(x), 100)  # Nuevos puntos de evaluación
y_new = cs(x_new)

# Graficar los puntos originales y la interpolación cúbica
plt.plot(x, y, 'o', label='Puntos originales')  # Puntos originales
plt.plot(x_new, y_new, label='Trazador cúbico')  # Trazador cúbico
plt.xlabel('x')
plt.ylabel('y')
plt.legend(loc='best')
plt.title('Interpolación cúbica spline')
plt.show()
