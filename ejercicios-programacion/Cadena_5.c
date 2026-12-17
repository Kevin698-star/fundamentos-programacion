#include <stdio.h>

int main() {
    char cadena[] = "Hola, mundo!";
    char *ptr = cadena;

    while (*ptr != '\0') {
        printf("Caracter: %c, Direccion: %p\n", *ptr, (void*)ptr);
        ptr++;
    }

    return 0;
}