#include<stdio.h>
void imprimir_arreglo(int *a,int na){
	int k;
	printf("\n");
	k=0;
	while(k<na){
		printf(" %d",a[k]);
		k=k+1;
	};
};

int eliminar_pos(int pos,int *a, int na){
	int k,rta;
	k=pos;
	if((pos<0 || pos>=na)){
		rta=na;
	}else{
		while(k<(na-1)){
			a[k]=a[k+1];
			k=k+1;
		};
		rta=na-1;
    };
	return (rta);
}
int  cambiar_pares(int v[],int nv){
	int c,k;
	c=0;
	k=0;
	while(k<nv){
		if ((v[k]%2)==0){
			c=c+1;
			v[k]=0;
		};
		k=k+1;	
	};
	return c;
}

int eliminar_impares(int *a,int na){
	int k;
	k=0;
	while(k<na){
		if(a[k]%2==1){
			na=eliminar_pos(k,a,na);
			k=k-1;
		};
		k=k+1;
	};
	return (na);
};
void invertir(int *a,int na){
	int k,i,temp;
	k=0;
	i=na-1;
	while(k<i){
		temp=a[k];
		a[k]=a[i];
		a[i]=temp;
		k=k+1;
		i=i-1;
	};
};
int main(){
	int rta,nx;
	int x[]={2,3,7,5,11,17,8,9};
	nx=8;
	imprimir_arreglo(x,nx);
	//rta=cambiar_pares(x,nx);
	//imprimir_arreglo(x,nx);
	//printf("\nencontro %d pares",rta);
	//nx=eliminar_pos(1,x,nx);
	//nx=eliminar_impares(x,nx);
	invertir(x,nx);
	imprimir_arreglo(x,nx);
		
	
	
	int ny;
	int y[]={21,30,40};
	ny=3;
	imprimir_arreglo(y,ny);
	rta=cambiar_pares(y,ny);
	imprimir_arreglo(y,ny);
	printf("\nencontro %d pares",rta);	
	
}
