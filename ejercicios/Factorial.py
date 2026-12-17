# Programa para calcular el factorial usando un ciclo for
#se declara la variable numero y se le asigna el valor ingresado por el usuario (de tipo int).
#luego, se verifica si el número es negativo. Si es así, se imprime un mensaje indicando que el factorial no está definido para números negativos.
#Si el número es cero o positivo, se inicializa la variable factorial en 1 
# y se utiliza un ciclo for para calcular el factorial multiplicando los números desde 1 hasta el número ingresado.
numero = int(input("Ingresa un número entero positivo: "))

if numero < 0:
    print("El factorial no está definido para números negativos.")
else:
    factorial = 1
    for i in range(1, numero + 1):
        factorial = factorial * i
        
    print(f"El factorial de {numero}! es: {factorial}")