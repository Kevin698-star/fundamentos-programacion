# Programa para clasificar un número
#Se crea una variable numero y se le asigna el valor ingresado (de tipo float) por el usuario. 
#primer condicionar if(Si el número es mayor que cero, se imprime "El número es positivo.")
#Segundo condicionar elif(Si el número es menor que cero, se imprime "El número es negativo.")
#Tercer condicionar else(Si el número es igual a cero, se imprime "El número es cero.")
numero = float(input("Ingresa un numero: "))
if numero > 0:
    print("El numero es positivo.")
        
elif numero < 0:
    print("El numero es negativo.")
else:
    print("El numero es cero.")