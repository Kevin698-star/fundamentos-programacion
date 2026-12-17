import math
"""   
 -------------
 area_triangulo
 -------------
 calcula el area de un triangulo a partir de la longitud de sus lados
 parametros
     un numero real positivo "a" que representa la longitud de uno de los lados
     un numero real positivo "b" que representa la longitud de uno de los lados
     un numero real positivo "c" que representa la longitud de uno de los lados
 retorna:
     un numero real positivo que representa el area del triangulo
 Ejemplos:
       area_triangulo(3,4,5) retorna 6
       area_triangulo(10,21.3,15.4) retorna 222.222

"""
def area_triangulo(a:float, b:float,c:float)->float:
    area:float
    p:float
    p=(a+b+c)/2
    area=math.sqrt(p*(p-a)*(p-b)*(p-c))
    return (area)

#codigo de prueba
print(area_triangulo(3,4,5))
