from django.urls import path
from . import views

urlpatterns = [
    path('listatododepartamento/', views.ListAlldepartamento.as_view()),
    path('adddepartamento', views.Createdepartamento.as_view()),
]