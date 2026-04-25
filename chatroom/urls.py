from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # You can change the view name and URL pattern
    # Add more URL patterns as needed
]
