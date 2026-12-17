from django.shortcuts import render
from django.views.generic import (ListView, CreateView,)
from .models import Departamento
# Create your views here.

class ListAlldepartamento (ListView):
    template_name='departamento/list_all.html'
    model = Departamento

class Createdepartamento(CreateView):
    model=Departamento
    template_name="departamento/add_departamento.html"
    fields=('__all__')
    success_url='/listatododepartamento/'
