from django.contrib import messages
from django.shortcuts import render, redirect
from django.utils.translation import gettext as _
from sqlalchemy.testing.suite.test_reflection import users

from apps.models import User


def index_template_view(request):
    message = _("Hello")
    return render(request , 'index.html' , context={"message": message})

def register_temp_viwe(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        queryset = User.objects.filter(email=email).first()
        if queryset:
            messages.error(request, "Bunday email allaqachon mavjud !")
            return redirect('register')
        User.objects.create_user(first_name=first_name, email=email, password=password)
        return redirect('login')
    return render(request , 'register.html')
