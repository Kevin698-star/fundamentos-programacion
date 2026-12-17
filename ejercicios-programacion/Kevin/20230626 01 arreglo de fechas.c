#include <stdlib.h>
#include <stdio.h>
typedef struct{
   int anio;
   int dia;
   int mes;	
}Fecha;

void imprimir_fecha(Fecha f){
	printf("\n %d / %d / %d",f.dia,f.mes,f.anio);
};

void imprimir_arreglo_fechas(Fecha *a, int na){
	int k;
	k=0;
	while(k<na){
		imprimir_fecha(a[k]);
		k=k+1;
	}
}

int buscar_menor_anio( Fecha *f, int nf){
	int menor;
	int k;
	menor=f[0].anio;
	k=0;
	while(k<nf){
		if( f[k].anio <menor){
			menor=f[k].anio;
		};
		k=k+1;
	};	
	return menor;
}



int pos_menor_anio( Fecha *f, int nf){
	int pos;
	int menor;
	int k;
	menor=f[0].anio;
	pos=0;
	k=0;
	while(k<nf){
		if( f[k].anio <menor){
			menor=f[k].anio;
			pos=k;
		};
		k=k+1;
	};	
	return pos;
}
int main(){
	Fecha *x;
	int nx;
	nx=4;
	x=(Fecha *  )malloc(nx*sizeof(Fecha));
	x[0].dia=26;
	x[0].mes=6;
	x[0].anio=2023;
	
	x[1].dia=3;
	x[1].mes=12;
	x[1].anio=1971;
	
	x[2].dia=30;
	x[2].mes=2;
	x[2].anio=2000;
	
	x[nx-1].dia=31;
	x[nx-1].mes=12;
	x[nx-1].anio=2025;
	
	imprimir_arreglo_fechas(x,nx);
	int rta;
	rta=buscar_menor_anio(x,nx);
	printf("\n el menor de los años es: %d",rta);
	rta=pos_menor_anio(x,nx);
	printf("\n se encontro en la pos: %d",rta);
	
}

