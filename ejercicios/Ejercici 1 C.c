
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define MAX_RANDOM 100

int esPrimo(int n) {
    if (n <= 1) return 0;
    if (n <= 3) return 1;
    if (n % 2 == 0 || n % 3 == 0) return 0;
    
    for (int i = 5; i * i <= n; i += 6) {
        if (n % i == 0 || n % (i + 2) == 0)
            return 0;
    }
    return 1;
}

/**
 * Genera un arreglo con números aleatorios y cuenta los primos
 * @param tamaño: Tamaño del arreglo
 * @return: Cantidad de números primos encontrados
 */
int contarPrimosEnArreglo(int tamaño) {
    int *arreglo = (int*)malloc(tamaño * sizeof(int));
    int contadorPrimos = 0;
    
    if (arreglo == NULL) {
        printf("Error: No se pudo reservar memoria\n");
        return -1;
    }
    
    printf("Números aleatorios generados: ");
    for (int i = 0; i < tamaño; i++) {
        arreglo[i] = rand() % MAX_RANDOM + 1; // Números entre 1 y 100
        printf("%d ", arreglo[i]);
        if (esPrimo(arreglo[i])) {
            contadorPrimos++;
        }
    }
    printf("\n");
    
    printf("Números primos encontrados: ");
    for (int i = 0; i < tamaño; i++) {
        if (esPrimo(arreglo[i])) {
            printf("%d ", arreglo[i]);
        }
    }
    printf("\n");
    
    free(arreglo);
    return contadorPrimos;
}

int main() {
    srand(time(NULL)); 
    int tamaño;
    
    printf("=== EJERCICIO 1: NÚMEROS PRIMOS EN UN ARREGLO ===\n");
    printf("Ingrese el tamaño del arreglo: ");
    scanf("%d", &tamaño);
    
    if (tamaño <= 0) {
        printf("Error: El tamaño debe ser mayor que 0\n");
        return 1;
    }
    
    int cantidadPrimos = contarPrimosEnArreglo(tamaño);
    
    if (cantidadPrimos >= 0) {
        printf("\nRESULTADO:\n");
        printf("Cantidad total de números primos encontrados: %d\n", cantidadPrimos);
        printf("Porcentaje de primos: %.2f%%\n", (float)cantidadPrimos * 100 / tamaño);
    }
    
    return 0;
}