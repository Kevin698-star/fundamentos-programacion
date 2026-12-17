from django.shortcuts import render
from django.shortcuts import HttpResponse
# Create your views here.
def saludo(request):
    return HttpResponse("<h1>Hola Mundo</h1>")
def about(request):
    return HttpResponse("<h1>Kevin</h1>")
