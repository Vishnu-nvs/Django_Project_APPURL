from django.shortcuts import render

from .models import MobileAccess

# Create your views here.
def View(request):
    return render(request, 'index.html')

def MobileDetailsView(request):
    Mobile_Data = MobileAccess.objects.all()
    return render(request, 'MobileDetails.html', {'Mobile_Data': Mobile_Data})