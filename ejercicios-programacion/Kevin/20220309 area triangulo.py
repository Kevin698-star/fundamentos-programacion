"""
-----------------
area_triangulo
------------------
Autor: Luis Alberto Esteban Villamizar
Calcula el área de un triangulo a partir de la longitud de su base y de su altura
Parámetros:
      Un número real positivo «base» que representa la longitud de la base del triángulo  
      Un número real positivo «altura» que representa la longitud de la 	altura del triangulo
Retorna un número real positivo que representa el área de dicho triangulo
Ejemplo:
    area_triangulo( 7, 4 )  retorna 14
    area_triangulo( 45, 13.5 )  retorna 303.75
    area_triangulo( 4,5, 2,91 )  retorna 6.5475

"""
def area_triangulo(base:float,altura:float)->float:
    area:float
    area=(base*altura)/2
    return area

#codigo de prueba
a:float
a=area_triangulo(3.2,4.7)
print("la funcion dio",a)
a=area_triangulo(3,4)
print("la funcion dio",a)
a=area_triangulo(2,7.5)
print("la funcion dio",a)
