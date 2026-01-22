from django.contrib import admin

from .models import Employee
# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display=['emp_Id','emp_Name','emp_Role','emp_Salary'] 
admin.site.register(Employee,EmployeeAdmin)