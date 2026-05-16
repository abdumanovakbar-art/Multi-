from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.utils.translation import gettext as _
from django.contrib.auth.hashers import check_password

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


def login_temp_viwe(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = User.objects.filter(email=email).first()
        if not user:
            messages.error(request, "Bundey email topilmadi")
            return redirect('register')
        if check_password(password, user.password):
            messages.error(request, "Parol xato")
            return redirect('login')
        login(request, user)
        messages.success(request, f'Assalomu alaykum {user.first_name} sizni mahsulotlar kutib qoldi')
        return redirect('home')
    return render(request, 'Login.html')



