from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_recommendation, name='get_recommendation'),
]