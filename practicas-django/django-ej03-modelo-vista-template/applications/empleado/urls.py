from django.urls import path
from . import views

app_name='empleado_app'

urlpatterns = [
    path('listatodosempleados/', views.ListAllEmpleados.as_view()),
    path('listadopordepartamento', views.ListByDptoEmpleado.as_view()),
    path('buscarpornombre', views.ListEmpleadoByKword.as_view()),
    path('listatodosempleadospag', views.ListAllEmpleadospag.as_view()),
    path('addempleado', views.CreateEmpleado.as_view()),
    path('successempleado', views.SuccessEmpleado.as_view(), name='proceso_correcto'),
    path('verempleado/<pk>', views.DetailEmpleado.as_view()),
    path('updateempleado/<pk>', views.EmpleadoUpdateView.as_view()),
    path('deleteempleado/<pk>', views.DeleteEmpleado.as_view()),

]