from django.contrib import admin
from django.urls import path

from apps.views import index_template_view, register_temp_viwe

urlpatterns = [
    path(''  , index_template_view, name='index'),
    path('register' , register_temp_viwe , name='register'),
]