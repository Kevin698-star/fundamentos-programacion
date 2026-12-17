#include <stdio.h>
#include <math.h>
#include <stdlib.h>
typedef struct{
   float x;
   float y;	
}Coordenada;

void imprimir_punto(Coordenada p){
	printf("(%2.2f,%2.2f)",p.x,p.y);
}
float distancia(Coordenada a , Coordenada b){
	float rta;
	float dx,dy;
	dx= a.x - b.x;
	dy= a.y - b.y;
	rta=sqrt((dx*dx)+ (dy*dy));
	return rta;
}

float perimetro(Coordenada *p, int nv){
	float suma;
	int k;
	k=0;
	while(k<(nv-1)){
		suma= suma + distancia(p[k],p[k+1]);
		k=k+1;
	};
	suma=suma + distancia(p[nv-1],p[0]);
	return suma;
};

float area (Coordenada *poli, int nv){
	float rta;
	float suma;
	int k;
	suma=0;
	k=0;
	while(k<(nv-1)){
		suma = suma +( (poli[k].x + poli[k+1].x) * (poli[k].y - poli[k+1].y) );
		k = k+1;
	};
	suma = suma + ( (poli[nv-1].x + poli[0].x) * (poli[nv-1].y - poli[0].y) );
	rta = suma/2;
	return rta;
}

int main(){
	Coordenada w;
	w.x=-6;
	w.y=1;
	Coordenada u;
	u.x=-4;
	u.y=1;
	imprimir_punto(w);
	imprimir_punto(u);
	float dis;
	dis=distancia(w,w);
	printf("\n la distancia entre los puntos es %f",dis);
	
	
	Coordenada *pol;
	int np=3;
	pol= (Coordenada *) malloc(np*sizeof(Coordenada));
	pol[0].x=2;
	pol[0].y=1;
	pol[1].x=4;
	pol[1].y=3;
	pol[2].x=7;
	pol[2].y=-2;
	int k;
	printf("\n\n");
	k=0;
	while(k<np){
		imprimir_punto(pol[k]);
		k=k+1;
	};
	
	float peri;
	peri=perimetro(pol,np);
	printf("\n\n el perimetro dio: %f",peri);
	
	float are;
	are=area(pol,np);
	printf("\n\n el area dio: %f",are);
	
}
