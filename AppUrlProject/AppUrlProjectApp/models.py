from django.db import models

# Create your models here.
class MobileAccess(models.Model):
    mobile_Id=models.IntegerField()
    mobile_Model=models.CharField(max_length=100)
    mobile_Price=models.FloatField()
    mobile_Company=models.CharField(max_length=100)
    
