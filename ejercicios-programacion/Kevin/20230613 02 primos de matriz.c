#include "libreriabasica2022.h"
bool es_primo(int n){
	bool rta;
	int d,total;
	total=0;
	d=1;
	while((d<=(n/2)) &&(total<2)){
		if( (n%d)==0){
			total=total+1;
		};
		d=d+1;
	};
	if(total==1){
		rta=true;
	}else{
		rta=false;
	};	
	return rta;
};

int contar_primos(int **m, int nfm, int ncm){
    int f,c,total;
	total=0;
	f=0;
	while(f<nfm){
		c=0;
		while(c<ncm){
			if (es_primo(m[f][c])==true){
				total=total+1;
			};
			c=c+1;
		};
		f=f+1;
	};
	return total;
};


int * solo_primos(int **m, int nfm, int ncm){
	int *v;
	int f,c,k,total;
	total=contar_primos(m,nfm,ncm);
	v=(int *)malloc(total*sizeof(int));
	k=0;
	f=0;
	while(f<nfm){
		c=0;
		while(c<ncm){
			if (es_primo(m[f][c])==true){
				v[k]=m[f][c];
				k=k+1;
			};
			c=c+1;
		};
		f=f+1;
	};
	return v;
}


// codigo de prueba
int main(){
	int **x;
	int nfx,ncx;
	int *p;
	int np;
	nfx=10;
	ncx=15;
	x=generar_matriz_aleatoria_entera(nfx,ncx,10,100);
	imprimir_matriz_entera(x,nfx,ncx);
	
	bool h;
	h=es_primo(97);
	printf("\n la funcion es primo dio %d",h);
	
	np=contar_primos(x,nfx,ncx);
	p=solo_primos(x,nfx,ncx);
	imprimir_arreglo_entero(p,np);
	
}
