# Programa para calcular el IMC
# Se declaran las variables de peso y altura, y se solicita al usuario que ingrese sus valores. 
# Luego, se calcula el IMC utilizando la fórmula correspondiente y se imprime el resultado con dos decimales. 
# Finalmente, se clasifica el IMC según los rangos establecidos por la Organización Mundial de la Salud (OMS).

peso = float(input("Ingresa tu peso en kilogramos (kg): "))
altura = float(input("Ingresa tu altura en metros (m): "))

# Fórmula del IMC
imc = peso / (altura ** 2)

print(f"Tu IMC es: {imc:.2f}")

# Clasificación según la OMS
if imc < 18.5:
    print("Clasificación: Bajo peso")
elif 18.5 <= imc <= 24.9:
    print("Clasificación: Peso normal")
elif 25 <= imc <= 29.9:
    print("Clasificación: Sobrepeso")
else:
    print("Clasificación: Obesidad")