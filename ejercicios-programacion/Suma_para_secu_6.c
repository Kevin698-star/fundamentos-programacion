#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

#define N 1000000

int main() {
    int *arr = malloc(N * sizeof(int));
    if (!arr) {
        printf("Error al asignar memoria\n");
        return 1;
    }

    // Inicializar el arreglo
    for (int i = 0; i < N; i++) {
        arr[i] = 1; // Puedes cambiar el valor si lo deseas
    }

    // Suma secuencial
    double start_seq = omp_get_wtime();
    long long suma_seq = 0;
    for (int i = 0; i < N; i++) {
        suma_seq += arr[i];
    }
    double end_seq = omp_get_wtime();

    // Suma paralela con OpenMP
    double start_par = omp_get_wtime();
    long long suma_par = 0;
    #pragma omp parallel for reduction(+:suma_par)
    for (int i = 0; i < N; i++) {
        suma_par += arr[i];
    }
    double end_par = omp_get_wtime();

    printf("Suma secuencial: %lld, Tiempo: %f segundos\n", suma_seq, end_seq - start_seq);
    printf("Suma paralela:   %lld, Tiempo: %f segundos\n", suma_par, end_par - start_par);

    free(arr);
    return 0;
}