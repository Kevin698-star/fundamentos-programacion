# Programa para generar la tabla de multiplicar usando un ciclo while
# Se declara la variable numero y se le asigna el valor ingresado por el usuario (de tipo int).
# Luego, se utiliza un ciclo while para generar la tabla de multiplicar del número ingresado, multiplicando el número por los valores del 1 al 10.
# y se imprime cada resultado en la consola.

numero = int(input("Ingresa un número para ver su tabla de multiplicar: "))

i = 1
print(f"\nTabla de multiplicar del {numero}:")
while i <= 10:
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
    i = i + 1