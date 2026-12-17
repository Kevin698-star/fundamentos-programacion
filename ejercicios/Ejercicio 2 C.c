
#include <stdio.h>


void intercambiar(int *a, int *b) {
    printf("Dentro de la función intercambiar:\n");
    printf("  Direcciones recibidas: a=%p, b=%p\n", (void*)a, (void*)b);
    printf("  Valores antes del intercambio: *a=%d, *b=%d\n", *a, *b);
    
    int temp = *a;
    *a = *b;
    *b = temp;
    
    printf("  Valores después del intercambio: *a=%d, *b=%d\n", *a, *b);
}

int main() {
    int num1, num2;
    
    printf("=== EJERCICIO 2: INTERCAMBIO DE VALORES CON PUNTEROS ===\n");
    printf("Ingrese el primer número: ");
    scanf("%d", &num1);
    printf("Ingrese el segundo número: ");
    scanf("%d", &num2);
    
    printf("\n--- VALORES INICIALES ---\n");
    printf("num1 = %d (dirección: %p)\n", num1, (void*)&num1);
    printf("num2 = %d (dirección: %p)\n", num2, (void*)&num2);
   
    printf("\n--- INTERCAMBIO CON PUNTEROS (PASO POR REFERENCIA) ---\n");
    intercambiar(&num1, &num2);
    
    printf("\n--- VALORES FINALES ---\n");
    printf("Después de intercambiar(): num1=%d, num2=%d\n", num1, num2);
  
    
    return 0;
}