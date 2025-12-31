from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from authentication.forms import LoginForm  # <-- CHANGEZ CETTE LIGNE

def logout_user(request):
    logout(request)
    return redirect('login')


def login_page(request):
    form = LoginForm()  # <-- CHANGEZ ICI (plus de "forms.")
    message = ''
    if request.method == 'POST':
        form = LoginForm(request.POST)  # <-- CHANGEZ ICI
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'], 
                password=form.cleaned_data['password'],
            )
            if user is not None: 
                login(request, user)
                return redirect('home')
            else: 
                message = 'Identifiants invalides.'
    return render(
        request, 'authentication/login.html', context={'form': form, 'message': message})