from django.db import models
from applications.departamento.models import Departamento

# Create your models here.
class Formacion(models.Model):
    nombreFor=models.CharField('Nombre Curso', max_length=30, unique=True)
    descripcionFor=models.CharField('Descripcion', max_length=120, blank=True, null=True)

    def __str__(self):
        return str(self.id)+'-'+self.nombreFor +'-'+ self. descripcionFor

class empleado(models.Model):
    TipoVin=(
        ('1', 'Tiempo completo'),
        ('2', 'Medio Tiempo'),
        ('3', 'otro')
    )
    Formaciones=(
        ('1','Ingeniero'),
        ('2','Doctor'),
        ('3','Marinero'),
    )
    
    documentoEmp= models.CharField('Documento Empleado', max_length=15, unique=True)
    nombreEmp= models.CharField('Nombre Empleado', max_length=60)
    tipoVinculacionEmp= models.CharField('Tipo Vinculacion Empleado',max_length=1, choices=TipoVin)
    DepartamentoEMP = models.ForeignKey(Departamento, on_delete=models.CASCADE)
    formacionEmp=models.ManyToManyField(Formacion)

    def getTipoVin(self)->str:
        rta='Tiempo Completo'
        if(self.tipoVinculacionEmp=='2'):
            rta= 'Medio tiempo'
        if(self.tipoVinculacionEmp=='3'):
            rta= 'otro'
        return rta
    def getFormaciones(self) -> str:
        return ', '.join([f"{f.id}-{f.nombreFor}-{f.descripcionFor or ''}" for f in self.formacionEmp.all()])

    
    def __str__(self) -> str:
        return f"{self.id}-{self.documentoEmp}-{self.nombreEmp}-{self.getTipoVin()}-{self.getFormaciones()}"


    
   