from django.contrib import admin
from .models import MobileAccess

# Register your models here.
class MobileAdmin(admin.ModelAdmin):
    list_display=['mobile_Id','mobile_Model','mobile_Price','mobile_Company']
admin.site.register(MobileAccess,MobileAdmin)   