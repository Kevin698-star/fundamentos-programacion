#include<stdio.h>
#include<stdlib.h>
void invertir_lista(int* a, int na){
	int i,k,temp;
	i=0;
	k=na-1;
	while(i< (int)(na/2)){
		temp=a[i];
		a[i]=a[k];
		a[k]=temp;
		i=i+1;
		k=k-1;
	};	
};

int* invertir_lista_en_otra(int* a, int na){
 	int *rta;
 	int i,k;
 	rta = (int *)(malloc(na*sizeof(int)));
 	k=na-1;
 	i=0;
 	while(k>=0){
 		rta[i]=a[k];
 		i=i+1;
 		k=k-1;
	};
	return(rta);
};


void imprimir_lista(int *v,int nv){
	int i;
	i=0;
	printf("\n[");
	while(i<nv){
		if(i==(nv-1)){
			printf("%d",v[i]);
	    }else{
	    	printf("%d, ",v[i]);
		};
		i=i+1;
	};
	printf("]");
};

int* serie_fibonacci_hasta(int n_terminos){
	int *a;
	int k;
	a =  (int*)malloc(n_terminos * sizeof(int));
	a[0]=1;
	a[1]=1;
	k=2;
	while(k<n_terminos){
		a[k]=a[k-1] + a[k-2];
		k=k+1;
	};
	return(a);
};

int main(){
   int x[]={23,56,45,65,1,0,7,4,5,6,2,3,4,6,7,3,4};
   int nx,ny;
   int *y;
   nx=17;
   imprimir_lista(x,nx);
   y=invertir_lista_en_otra(x,nx);
   imprimir_lista(x,nx);
   imprimir_lista(y,nx);
   ny=20;
   y=serie_fibonacci_hasta(ny);
   imprimir_lista(y,ny);
   
}
