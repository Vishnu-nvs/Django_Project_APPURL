from django.shortcuts import render

from .models import Employee
# Create your views here.
def EmployeeView(request):
    Employee_Data = Employee.objects.all()
    return render(request, 'EmployeeDetails.html', {'Employee_Data': Employee_Data})