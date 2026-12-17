#include <stdio.h>
#include <omp.h>

int main() {
    int N = 8;
    double a[] = {1,2,3,4,5,6,7,8};
    double b[] = {8,7,6,5,4,3,2,1};
    double producto = 0.0;

    #pragma omp parallel for reduction(+:producto)
    for (int i = 0; i < N; i++) {
        // Imprime el hilo actual y el total de hilos
        printf("Hilo %d de %d participa en el cálculo (i=%d)\n", omp_get_thread_num(), omp_get_num_threads(), i);
        producto += a[i] * b[i];
    }

    printf("Producto escalar: %f\n", producto);
    return 0;
}