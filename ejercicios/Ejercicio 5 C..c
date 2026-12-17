#include <stdio.h>

int sumaDigitos(int n) {
    if (n == 0) {
        return 0;
    }
    return (n % 10) + sumaDigitos(n / 10);
}

int main() {
    int numero;
    
    printf("Ingrese un numero entero positivo: ");
    scanf("%d", &numero);
    
    printf("La suma de los digitos es: %d\n", sumaDigitos(numero));
    
    return 0;
}