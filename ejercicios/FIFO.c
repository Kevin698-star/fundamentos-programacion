#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <time.h>

#define NUM_PROCESOS 5

typedef struct {
    int id;
    int tiempo_llegada;
    int tiempo_ejecucion;
    int tiempo_restante;
    int prioridad;
    int tiempo_inicio;
    int tiempo_fin;
    int tiempo_espera;
    int tiempo_respuesta;
    int terminado;
} Proceso;

// Generar procesos con valores aleatorios
void generar_procesos(Proceso procesos[]) {
    srand(time(NULL));
    for (int i = 0; i < NUM_PROCESOS; i++) {
        procesos[i].id = i + 1;
        procesos[i].tiempo_llegada = 0;
        procesos[i].tiempo_ejecucion = rand() % 6 + 1; // 1 a 6
        procesos[i].tiempo_restante = procesos[i].tiempo_ejecucion;
        procesos[i].prioridad = rand() % 5 + 1; // 1 a 5
        procesos[i].terminado = 0;
    }
}

// Copiar un proceso
Proceso copiar(Proceso p) {
    return p;
}

// Algoritmo FIFO con visualización tipo Gantt
void fifo(Proceso procesos[], float *tiempo_total, float *espera_prom, float *respuesta_prom, float *uso_cpu) {
    Proceso cola[NUM_PROCESOS];
    for (int i = 0; i < NUM_PROCESOS; i++) cola[i] = copiar(procesos[i]);

    int tiempo = 0, total_espera = 0, total_respuesta = 0;

    printf("\n--- FIFO ---\n");
    printf("Simulación estilo Gantt:\n\n");
    printf("Tiempo:   ");

    // Línea de tiempo
    int tiempo_total_estimado = 0;
    for (int i = 0; i < NUM_PROCESOS; i++) {
        tiempo_total_estimado += cola[i].tiempo_ejecucion;
    }
    for (int i = 0; i < tiempo_total_estimado; i++) {
        printf("%2d  ", i);
    }
    printf("\nProceso:  ");

    // Procesos ejecutándose en orden
    for (int i = 0; i < NUM_PROCESOS; i++) {
        Proceso *p = &cola[i];
        p->tiempo_inicio = tiempo;
        p->tiempo_respuesta = tiempo - p->tiempo_llegada;

        for (int j = 0; j < p->tiempo_ejecucion; j++) {
            printf("[P%d]", p->id);
            tiempo++;
        }

        p->tiempo_fin = tiempo;
        p->tiempo_espera = p->tiempo_inicio - p->tiempo_llegada;

        total_espera += p->tiempo_espera;
        total_respuesta += p->tiempo_respuesta;
    }

    printf("\n");

    *tiempo_total = tiempo;
    *espera_prom = (float)total_espera / NUM_PROCESOS;
    *respuesta_prom = (float)total_respuesta / NUM_PROCESOS;
    *uso_cpu = 100.0;
}

int main() {
    Proceso procesos[NUM_PROCESOS];
    generar_procesos(procesos);

    printf("Procesos generados:\n");
    for (int i = 0; i < NUM_PROCESOS; i++) {
        printf("P%d | Llegada: %d | Ejecución: %d | Prioridad: %d\n",
               procesos[i].id, procesos[i].tiempo_llegada,
               procesos[i].tiempo_ejecucion, procesos[i].prioridad);
    }

    float tiempo_total = 0, espera_prom = 0, respuesta_prom = 0, uso_cpu = 0;

    fifo(procesos, &tiempo_total, &espera_prom, &respuesta_prom, &uso_cpu);

    printf("\n--- Métricas FIFO ---\n");
    printf("Tiempo total: %.2f unidades\n", tiempo_total);
    printf("Tiempo de espera promedio: %.2f\n", espera_prom);
    printf("Tiempo de respuesta promedio: %.2f\n", respuesta_prom);
    printf("Uso de CPU: %.2f%%\n", uso_cpu);

    return 0;
}
