#include <stdio.h>

int main() {
    int arreglo[] = {1, 2, 3, 4, 5};
    int suma = 0;
    int *ptr = arreglo;
    int n = sizeof(arreglo) / sizeof(arreglo[0]);

    for (int i = 0; i < n; i++) {
        suma += *(ptr + i);
    }

    printf("La suma de los valores del arreglo es: %d\n", suma);
    return 0;
}