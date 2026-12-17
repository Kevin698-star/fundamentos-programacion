from django.urls import path
from . import views

app_name='empleado_app'

urlpatterns = [
    path('listatodosempleados/', views.ListAllEmpleados.as_view()),
    path('addempleado', views.CreateEmpleado.as_view()),
    path('successempleado', views.SuccessEmpleado.as_view(), name='proceso_correcto'),
    path('verempleado/<pk>', views.DetailEmpleado.as_view()),
    path('updateempleado/<pk>', views.EmpleadoUpdateView.as_view()),
    path('deleteempleado/<pk>', views.DeleteEmpleado.as_view()),
    path('dashboard/', views.EmpleadoDashboardView.as_view(), name='dashboard'),
    path('exportar/pdf/', views.ExportarEmpleadosPDF.as_view(), name='exportar_pdf'),
    path('exportar/excel/', views.ExportarEmpleadosExcel.as_view(), name='exportar_excel'),

]