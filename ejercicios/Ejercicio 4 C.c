
#include <stdio.h>


unsigned long long calcularFactorialFor(int n) {
    unsigned long long factorial = 1;
    
    printf("Calculando %d! usando bucle FOR:\n", n);
    printf("factorial = 1");
    
    for (int i = 1; i <= n; i++) {
        factorial *= i;
        printf(" × %d", i);
        if (i < n) printf(" = %llu", factorial);
    }
    printf(" = %llu\n", factorial);
    
    return factorial;
}


unsigned long long calcularFactorialWhile(int n) {
    unsigned long long factorial = 1;
    int i = 1;
    
    printf("\nCalculando %d! usando bucle WHILE:\n", n);
    printf("factorial = 1");
    
    while (i <= n) {
        factorial *= i;
        printf(" × %d", i);
        if (i < n) printf(" = %llu", factorial);
        i++;
    }
    printf(" = %llu\n", factorial);
    
    return factorial;
}


int esPar(unsigned long long n) {
    return (n % 2 == 0) ? 1 : 0;
}



int main() {
    int numero;
    
    printf("=== EJERCICIO 4: FACTORIAL Y PARIDAD ===\n");
    printf("Ingrese un número entero positivo: ");
    scanf("%d", &numero);
    
    if (numero < 0) {
        printf("Error: El factorial no está definido para números negativos.\n");
        return 1;
    }
    
    printf("\n--- CÁLCULO DEL FACTORIAL ---\n");
    
    
    unsigned long long factorialFor = calcularFactorialFor(numero);
    
   
    unsigned long long factorialWhile = calcularFactorialWhile(numero);
    
   
    if (factorialFor == factorialWhile) {
        printf("\n✓ Ambos métodos (FOR y WHILE) producen el mismo resultado\n");
    }
    
    printf("\n--- ANÁLISIS DE PARIDAD ---\n");
    printf("El factorial %d! = %llu\n", numero, factorialFor);
    
    if (esPar(factorialFor)) {
        printf("El factorial es PAR\n");
        printf("Razón: %llu ÷ 2 = %llu (división exacta)\n", 
               factorialFor, factorialFor / 2);
    } else {
        printf("El factorial es IMPAR\n");
        printf("Razón: %llu ÷ 2 = %llu con resto %llu\n", 
               factorialFor, factorialFor / 2, factorialFor % 2);
    }
    
 
   
    if (numero > 1) {
        printf("• Todos los factoriales n! con n ≥ 2 son pares\n");
        printf("  (porque contienen el factor 2)\n");
    }
    
    
    
    return 0;
}