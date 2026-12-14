
from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from django.db import IntegrityError
from .models import Registration

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not username or not email or not password:
            return render(request, 'register.html')

        try:
            Registration.objects.create(
                username=username,
                email=email,
                password=make_password(password)
            )
        except IntegrityError:
            return render(request, 'register.html')

        return redirect('register')

    return render(request, 'register.html')
