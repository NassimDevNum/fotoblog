from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from authentication.forms import LoginForm  # <-- CHANGEZ CETTE LIGNE
from django.views.generic import View
from . import forms

from django.conf import settings

def logout_user(request):
    logout(request)
    return redirect('login')

class LoginPage(View):
    from_class = forms.LoginForm
    template_name = 'authentication/login.html'
    
    def get(self, request):
        form = self.from_class  # <-- CHANGEZ ICI (plus de "forms.")
        message = ''
        return render(
        request, self.template_name, context={'form': form, 'message': message})
    
    def post(self, request):
        form = self.from_class(request.POST)  # <-- CHANGEZ ICI
        message = ''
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
        request, self.template_name, context={'form': form, 'message': message})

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




def signup_page(request):
    form = forms.SignupForm()

    if request.method == 'POST':
        form = forms.SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect(settings.LOGIN_REDIRECT_URL)

    return render(request, 'authentication/signup.html', {'form': form})