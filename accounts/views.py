from django.shortcuts import render,redirect
from .forms import SignupForm
from django.contrib import messages

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate , login , logout

from django.contrib.auth.views import LoginView, LogoutView
from django.views import View
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required


# Create your views here.
from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import SignupForm



class signup(View):
    def get(self, request):
        if not request.user.is_authenticated:
            form = SignupForm()
            return render(request, 'signup.html', {'form': form})
        else:
            return redirect('home')

    def post(self, request):
        if not request.user.is_authenticated:
            form = SignupForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Account Created Successfully.')
            return render(request, 'signup.html', {'form': form})
        else:
            return redirect('home')


# login
class user_login(LoginView):
    template_name = 'login.html'

    def form_valid(self, form):
        messages.success(self.request,'Logged in successfully.')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request,'Wrong user credentials.')
        response = super().form_invalid(form)

    def get_success_url(self):
       return reverse_lazy('musician')
    
    


# logout
@method_decorator(login_required, name='dispatch')
class user_logout(LogoutView):
    next_page = reverse_lazy('login')

    def dispatch(self, request, *args, **kwargs):
        messages.info(request, "You have been logged out.")
        return super().dispatch(request, *args, **kwargs)

