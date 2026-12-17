from django.shortcuts import render
from django.views.generic import (
    ListView, CreateView, TemplateView,
    DetailView, UpdateView, DeleteView, View
)
from django.urls import reverse_lazy
from django.http import HttpResponse
from django.template.loader import get_template
from django.db.models import Count
from .models import empleado
from xhtml2pdf import pisa
from openpyxl import Workbook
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

class EmpleadoDashboardView(TemplateView):
    template_name = "empleado/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_empleados'] = empleado.objects.count()
        context['por_departamento'] = empleado.objects.values('DepartamentoEMP__nombreDep').annotate(total=Count('id'))
        context['por_formacion'] = empleado.objects.values('formacionEmp__nombreFor').annotate(total=Count('id'))
        return context

# Exportar empleados a PDF
class ExportarEmpleadosPDF(View):
    def get(self, request):
        empleados = empleado.objects.all()
        template = get_template("empleado/export_pdf.html")
        html = template.render({'empleados': empleados})
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename=empleados.pdf'
        pisa.CreatePDF(html, dest=response)
        return response

# Exportar empleados a Excel
class ExportarEmpleadosExcel(View):
    def get(self, request):
        wb = Workbook()
        ws = wb.active
        ws.title = "Empleados"
        ws.append(['ID', 'Nombre', 'Documento', 'Departamento'])

        for emp in empleado.objects.all():
            ws.append([emp.id, emp.nombreEmp, emp.documentoEmp, emp.DepartamentoEMP.nombreDep])

        response = HttpResponse(content_type='application/ms-excel')
        response['Content-Disposition'] = 'attachment; filename=empleados.xlsx'
        wb.save(response)
        return response


    