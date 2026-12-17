from django.shortcuts import render
from django.views.generic import (ListView, CreateView, TemplateView, DetailView,UpdateView,DeleteView,)
from .models import empleado
from.models import Departamento
from typing import Any
from django.db.models.query import  QuerySet
from django.urls import reverse_lazy
# Create your views here.

class CreateEmpleado(CreateView):
    model=empleado
    template_name="empleado/add_empleado.html"
    fields=('__all__')
    success_url=reverse_lazy('empleado_app:proceso_correcto')

class SuccessEmpleado(TemplateView):
    template_name= "empleado/success_empleado.html"

class DetailEmpleado(DetailView):
    template_name="empleado/detail_empleado.html"
    model=empleado

class EmpleadoUpdateView(UpdateView):
    model = empleado
    template_name = 'empleado/update_empleado.html'
    fields = ('__all__')
    success_url =reverse_lazy('empleado_app:proceso_correcto')

class DeleteEmpleado(DeleteView):
    model = empleado
    template_name = 'empleado/delete_empleado.html'
    success_url = reverse_lazy('empleado_app:proceso_correcto')

class ListAllEmpleados (ListView):
    template_name='empleado/list_all.html'
    model = empleado

class ListByDptoEmpleado(ListView):
    template_name = 'empleado/list_by_dpto.html'
    context_object_name = 'rtaDepartamentos'

    def get_queryset(self):
        nombre_dpto = self.request.GET.get("valDpto", '')
        return empleado.objects.filter(DepartamentoEMP__nombreDep=nombre_dpto)
    
class ListEmpleadoByKword(ListView):
    template_name= 'empleado/find_empleado.html'
    context_object_name='rtaEmpleados'

    def get_queryset(self):
        x=self.request.GET.get("valNom",'')
        rtaLista = empleado.objects.filter(
            nombreEmp=x
        )
        return rtaLista
class ListAllEmpleadospag(ListView):
    paginate_by=4
    ordering='nombreEmp'
    model = empleado
    template_name= 'empleado/list_all_pag.html'
    