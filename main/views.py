# main/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages


def register_view(request):
    if request.method == 'POST':
        # Получаем данные из формы
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Проверка паролей
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'main/register.html')

        # Проверка terms
        if not request.POST.get('terms'):
            messages.error(request, 'You must agree to the terms and conditions.')
            return render(request, 'main/register.html')

        # Создаем пользователя
        try:
            from django.contrib.auth.models import User
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1
            )
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')

    return render(request, 'main/register.html')


def login_view(request):
    if request.method == 'POST':
        # Используем стандартную форму аутентификации
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'Successfully logged in!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'main/login.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'Successfully logged out!')
    return redirect('login')


def home_view(request):
    return render(request, 'main/home.html')