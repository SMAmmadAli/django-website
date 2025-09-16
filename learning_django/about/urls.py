from django.urls import path
from . import views

urlpatterns = [
    path('', views.app_about, name= "App About"),
]