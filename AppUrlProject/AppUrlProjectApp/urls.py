from django.urls import path
from . import views

urlpatterns = [
    path('MobileDataView/', views.MobileDetailsView),
]