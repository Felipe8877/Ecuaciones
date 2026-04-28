📘 README – Métodos Numéricos (Euler vs Runge-Kutta)
🧮 Descripción del programa

Este programa compara dos métodos numéricos utilizados para resolver ecuaciones diferenciales:

Método de Euler
Método de Runge-Kutta de orden 4 (RK4)

El usuario puede ingresar valores iniciales y el programa calcula los resultados usando ambos métodos. Además, muestra una tabla y una gráfica para comparar su comportamiento.

⚙️ Requisitos

Para ejecutar el programa necesitas:

1. Python
Tener instalado Python 3.8 o superior

Puedes descargarlo desde:
https://www.python.org/

2. Librería necesaria

El programa utiliza:

matplotlib (para generar la gráfica)

Para instalarla, abre la terminal o consola y ejecuta:

pip install matplotlib
▶️ Cómo ejecutar el programa
Guarda el archivo con un nombre como:
metodos_numericos.py
Abre la terminal en la carpeta donde guardaste el archivo.
Ejecuta el programa con:
python metodos_numericos.py
🧾 Ingreso de datos

Cuando ejecutes el programa, te pedirá:

Valor inicial de x
Valor inicial de y
Tamaño del paso
Número de iteraciones

Ejemplo de uso:

Ingrese x0: 0
Ingrese y0: 1
Ingrese el tamaño del paso (h): 0.1
Ingrese el número de iteraciones: 10
📊 Salida del programa

El programa genera:

1. Tabla en consola

Incluye:

Número de iteración
Valores de x
Resultado con el método de Euler
Resultado con Runge-Kutta
2. Gráfica

Se muestra una gráfica donde:

Una línea representa el método de Euler
Otra línea representa el método Runge-Kutta

Esto permite comparar visualmente los resultados.

⚠️ Validación de datos

El programa incluye validaciones para evitar errores:

Solo acepta valores numéricos
El tamaño del paso y el número de iteraciones deben ser mayores que cero

Si el usuario ingresa un valor incorrecto, el programa mostrará un mensaje de error y se cerrará.

📌 Conclusión

Este programa permite observar cómo dos métodos numéricos pueden dar resultados diferentes al resolver el mismo problema, siendo uno más preciso que el otro. Además, facilita el aprendizaje mediante visualización y comparación directa.