

#include <stdio.h>

int encontrarMayor(int a, int b, int c) {
   
    return (a > b) ? ((a > c) ? a : c) : ((b > c) ? b : c);
}


int encontrarMenor(int a, int b, int c) {
   
    return (a < b) ? ((a < c) ? a : c) : ((b < c) ? b : c);
}


int encontrarMedio(int a, int b, int c) {
  
    return (a != encontrarMayor(a, b, c) && a != encontrarMenor(a, b, c)) ? a :
           (b != encontrarMayor(a, b, c) && b != encontrarMenor(a, b, c)) ? b : c;
}


int sonIguales(int a, int b, int c) {
    return (a == b && b == c) ? 1 : 0;
}

int main() {
    int a, b, c;
    
    printf("=== EJERCICIO 3: MAYOR Y MENOR CON OPERADORES TERNARIOS ===\n");
    printf("Ingrese tres números enteros:\n");
    printf("Primer número: ");
    scanf("%d", &a);
    printf("Segundo número: ");
    scanf("%d", &b);
    printf("Tercer número: ");
    scanf("%d", &c);
    
    printf("\n--- NÚMEROS INGRESADOS ---\n");
    printf("a = %d, b = %d, c = %d\n", a, b, c);
    
    // Verificar si todos son iguales
    if (sonIguales(a, b, c)) {
        printf("\n--- RESULTADO ---\n");
        printf("Los tres números son iguales: %d\n", a);
    } else {
        int mayor = encontrarMayor(a, b, c);
        int menor = encontrarMenor(a, b, c);
        int medio = encontrarMedio(a, b, c);
        
        printf("\n--- RESULTADOS ---\n");
        printf("El número MAYOR es: %d\n", mayor);
        printf("El número MENOR es: %d\n", menor);
        printf("El número del MEDIO es: %d\n", medio);
        
    }
    
    return 0;
}