from django.urls import path
from . import views

urlpatterns = [
    path('listatodoarea/', views.ListAllarea.as_view()),
]