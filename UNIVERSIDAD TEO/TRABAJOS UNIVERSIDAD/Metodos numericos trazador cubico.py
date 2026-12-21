import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

# Datos de ejemplo (puedes cambiar los valores para tus ejercicios)
x = np.array([0, 1, 2, 3, 4])
y = np.array([0, 1, 0, 1, 0])

# Crear el trazador cúbico
cs = CubicSpline(x, y, bc_type='natural')  # bc_type='natural' aplica las condiciones de frontera naturales

# Puntos donde queremos evaluar el trazador cúbico
x_new = np.linspace(min(x), max(x), 100)

# Evaluamos el trazador cúbico
y_new = cs(x_new)

# Graficar los datos y el trazador cúbico
plt.plot(x, y, 'o', label='Datos')
plt.plot(x_new, y_new, label='Trazador Cúbico')
plt.legend(loc='best')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Interpolación Cúbica con Trazadores')
plt.grid(True)
plt.show()
