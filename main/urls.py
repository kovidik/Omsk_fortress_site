from django.contrib import admin
from django.urls import path
from django.urls import path
from main import views

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('history/', views.history, name='history'),
    path('architecture/', views.architecture, name='architecture'),
    path('functions/', views.functions, name='functions'),
    path('influence/', views.influence, name='influence'),
]