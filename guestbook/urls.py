from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_entry, name='add_entry'),
    path('thanks/', views.thank_you, name='thank_you'),
]
