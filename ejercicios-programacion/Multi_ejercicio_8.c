#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

#define N 500 // Cambie el tamaño según lo necesite

void llenar_matriz(double mat[N][N]) {
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++)
            mat[i][j] = (double)(rand() % 10);
}

void multiplicar_secuencial(double A[N][N], double B[N][N], double C[N][N]) {
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++) {
            C[i][j] = 0.0;
            for (int k = 0; k < N; k++)
                C[i][j] += A[i][k] * B[k][j];
        }
}

void multiplicar_paralelo(double A[N][N], double B[N][N], double C[N][N]) {
    #pragma omp parallel for
    for (int i = 0; i < N; i++) {
        int tid = omp_get_thread_num();
        printf("Fila %d calculada por hilo %d\n", i, tid);
        for (int j = 0; j < N; j++) {
            C[i][j] = 0.0;
            for (int k = 0; k < N; k++)
                C[i][j] += A[i][k] * B[k][j];
        }
    }
}

int main() {
    static double A[N][N], B[N][N], C[N][N];
    double start, end;

    srand(42);
    llenar_matriz(A);
    llenar_matriz(B);

    // Secuencial
    start = omp_get_wtime();
    multiplicar_secuencial(A, B, C);
    end = omp_get_wtime();
    printf("Tiempo secuencial: %f segundos\n", end - start);

    // Paralelo
    start = omp_get_wtime();
    multiplicar_paralelo(A, B, C);
    end = omp_get_wtime();
    printf("Tiempo paralelo: %f segundos\n", end - start);

    return 0;
}