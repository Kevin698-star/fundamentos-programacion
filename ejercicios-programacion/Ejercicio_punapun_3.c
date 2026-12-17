#include <stdio.h>
#include <stdlib.h>
int main() {
    int filas = 3, columnas = 3;
    int **matriz;
    matriz = (int **)malloc(filas * sizeof(int *));
    for (int i = 0; i < filas; i++) {
        matriz[i] = (int *)malloc(columnas * sizeof(int));
    }
    for (int i = 0; i < filas; i++) {
        for (int j = 0; j < columnas; j++) {
            *(*(matriz + i) + j) = i * columnas + j;
        }
    }
    printf("Contenido de la matriz:\n");
    for (int i = 0; i < filas; i++) {
        for (int j = 0; j < columnas; j++) {
            printf("%d ", *(*(matriz + i) + j));
        }
        printf("\n");
    }

    for (int i = 0; i < filas; i++) {
        free(*(matriz + i));
    }
    free(matriz);

    return 0;
}