from django.urls import path

from apps.views import index_template_view, register_temp_viwe, login_temp_viwe

urlpatterns = [
    path(''  , index_template_view, name='index'),
    path('register' , register_temp_viwe , name='register'),
    path('login' , login_temp_viwe , name='login'),
]