#include<stdio.h>
#include<string.h>

typedef struct{
	int dia;
	int mes;
	int anio;	
}Fecha;

typedef struct{
	int codigo;
	char nombre[50];
	char sexo;
	int edad;
	int num_notas;
	float notas[20];
	Fecha fecha_nacimiento;
}Estudiante;

void imprimir_estudiante(Estudiante est){
	printf("\n\nEstudiante con codigo: %d",est.codigo);
	printf("\n  Nombre: %s",est.nombre);
	printf("\n  Genero: %c",est.sexo);
	printf("\n  Edad: %d",est.edad);
	printf("\n  Fecha de nacimiento: %d-%d-%d",est.fecha_nacimiento.dia,est.fecha_nacimiento.mes,est.fecha_nacimiento.anio);
	printf("\n  Notas: ");
	int i;
	
	for(i=0;i<est.num_notas;i=i+1){
		printf(" %3.2f", est.notas[i] );
	}
}
int calcular_anios_entre(Fecha p, Fecha u){
	int rta;
	rta=u.anio- p.anio +1;
	if(p.mes>u.mes){
		rta=rta-1;
	}else{
		if(p.mes==u.mes){
			if(p.dia>u.dia){
				rta=rta-1;
			}
		}
	}
	return rta;
	
}
int main(){
	Estudiante a;
	a.codigo=2222;
	strcpy(a.nombre,"Pepito Perez"); //a.nombre="Pepito Perez";
	a.sexo='M';
	a.edad=19;
	a.fecha_nacimiento.dia=23;
    a.fecha_nacimiento.mes=1;
	a.fecha_nacimiento.anio=2004;
	a.num_notas=3;
	a.notas[0]=2.7;
	a.notas[1]=3.7;
	a.notas[2]=4.2;
	imprimir_estudiante(a);	
	
	//probar la funcion de fechas
	Fecha x,y;
	x.anio=2000;
	x.mes=5;
	x.dia=14;
	y.anio=2022;
	y.mes=5;
	y.dia=13;
	printf("\n la diferencia en años es de: %d",calcular_anios_entre(x,y));
	
	return 0;
}
