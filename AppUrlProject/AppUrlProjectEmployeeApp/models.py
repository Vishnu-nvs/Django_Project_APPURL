from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_Id=models.PositiveIntegerField()
    emp_Name=models.CharField(max_length=100)
    emp_Role=models.CharField(max_length=100)
    emp_Salary=models.FloatField()
    