import matplotlib.pyplot as plt

# Ecuación diferencial: dy/dx = f(x, y)
def f(x, y):
    return x + y


# Método de Euler
def metodo_euler(x0, y0, h, n):
    x = x0
    y = y0

    valores_x = []
    valores_y = []

    for i in range(n + 1):
        valores_x.append(x)
        valores_y.append(y)

        y = y + h * f(x, y)
        x = x + h

    return valores_x, valores_y


# Método de Runge-Kutta de orden 4
def metodo_rk4(x0, y0, h, n):
    x = x0
    y = y0

    valores_x = []
    valores_y = []

    for i in range(n + 1):
        valores_x.append(x)
        valores_y.append(y)

        k1 = f(x, y)
        k2 = f(x + h/2, y + h*k1/2)
        k3 = f(x + h/2, y + h*k2/2)
        k4 = f(x + h, y + h*k3)

        y = y + (h/6) * (k1 + 2*k2 + 2*k3 + k4)
        x = x + h

    return valores_x, valores_y


# 🔥 VALIDACIÓN DE DATOS
try:
    x0 = float(input("Ingrese x0: "))
    y0 = float(input("Ingrese y0: "))
    h = float(input("Ingrese el tamaño del paso (h): "))
    n = int(input("Ingrese el número de iteraciones: "))

    if h <= 0 or n <= 0:
        raise ValueError("h y n deben ser mayores que 0")

except:
    print("❌ Error: ingrese valores numéricos válidos y positivos.")
    exit()


# Cálculos
x_euler, y_euler = metodo_euler(x0, y0, h, n)
x_rk4, y_rk4 = metodo_rk4(x0, y0, h, n)


# Mostrar tabla
print("\nIteración | x | Euler | Runge-Kutta")
print("--------------------------------------")

for i in range(n + 1):
    print(f"{i:9} | {x_euler[i]:.2f} | {y_euler[i]:.6f} | {y_rk4[i]:.6f}")


# Gráfica
plt.plot(x_euler, y_euler, marker='o', label='Método de Euler')
plt.plot(x_rk4, y_rk4, marker='s', label='Método Runge-Kutta 4')

plt.title("Comparación entre Euler y Runge-Kutta")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)

plt.show()