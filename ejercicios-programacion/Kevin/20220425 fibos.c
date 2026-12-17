#include<stdio.h>
#include<stdlib.h>
#include<stdbool.h>
void imprimir_vector(int *v,int nv){
	int k;
	printf("\n");
	k=0;
	while(k<nv){
		printf(" %d",v[k]);
		k=k+1;
	}
}

void imprimir_vector_real(float *v,int nv){
	int k;
	printf("\n");
	k=0;
	while(k<nv){
		printf(" %.2f",v[k]);
		k=k+1;
	};
}

int * generar_fibos(int n){
	int *a;
	int k;
	a= (int *) malloc(n*sizeof(int));
    a[0]=1;
	a[1]=1;
	k=2;
	while(k<n){
		a[k]=a[k-1]+a[k-2];
		k=k+1;
	};	
    return(a);	
};

float * generar_fibos_reales(int n){
	float *a;
	int k;
	a= (float *) malloc(n*sizeof(float));
    a[0]=1;
	a[1]=1;
	k=2;
	while(k<n){
		a[k]=a[k-1]+a[k-2];
		k=k+1;
	};	
    return(a);	
};

bool es_primo(int num){
	int c,i;
	bool rta;
	c=0;
	i=1;
	while(i<=num){
		if((num%i)==0){
			c=c+1;
		};
		i=i+1;
	};
	if(c<=2){
		rta=true;
	}else{
		rta=false;
	};
	return(rta);
}

int *generar_primeros_primos(int num_primos){
	int c,p;
	int *rta;
	rta= (int *)malloc(num_primos *sizeof(int));
	c=0;
	p=1;
	while(c<num_primos){
		if(es_primo(p)){
		  rta[c]=p;
		  c=c+1;	
		};
		p=p+1;
		
	}
	return(rta);	
};


int *generar_primos_entre(int a, int b){
	int c,p;
	int *rta;
	int n;
	n=contar_primos_entre(a,b);
	rta= (int *)malloc(n *sizeof(int));
	c=0;
	p=a;
	while(c<n){
		if(es_primo(p)){
		  rta[c]=p;
		  c=c+1;	
		};
		p=p+1;	
	};
	return(rta);	
};
int contar_primos_entre(int a,int b){
	int c,p;	
	c=0;
	p=a;
	while(p<=b){
		if(es_primo(p)){
		  c=c+1;	
		};
		p=p+1;	
	};
	return(c);	
};


int main(){
	int *x;
	int nx=10;
	printf("un entero requiere %d bytes",sizeof(int));
	x=generar_fibos(nx);
	imprimir_vector(x,nx);
	free(x);
	
	float *y;
	int ny=10;
	printf("un float requiere %d bytes",sizeof(float));
	y=generar_fibos_reales(nx);
	imprimir_vector_real(y,ny);
	free(y);
	
	int *w;
	int nw=10;
	w=generar_primeros_primos(nw);
	imprimir_vector(w,nw);
	free(w);
	nw=contar_primos_entre(10,100);
	w=generar_primos_entre(10,100);
	imprimir_vector(w,nw);
	
	return 0;
}
