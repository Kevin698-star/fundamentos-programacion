from django.shortcuts import render
from django.views.generic import ListView
from .models import Area
# Create your views here.

class ListAllarea (ListView):
    template_name='area/list_all.html'
    model = Area