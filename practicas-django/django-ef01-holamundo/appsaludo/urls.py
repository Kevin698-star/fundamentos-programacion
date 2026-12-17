from django.urls import path
from appsaludo import views

urlpatterns = [
    path('hola/', views.saludo),
    path('Creador/', views.about),
]