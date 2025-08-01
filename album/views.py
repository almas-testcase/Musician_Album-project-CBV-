from django.shortcuts import render,redirect
from .forms import Album_Form
from .models import Album_Model
from django.contrib import messages

from django.contrib.auth.views import LoginView,LogoutView

from django.views import View
from django.views.generic import CreateView ,UpdateView ,DeleteView, DetailView
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.views import View
from django.shortcuts import render, redirect
from .forms import Album_Form

# Create your views here.


class album(View):
    def get(self, request):
        if request.user.is_authenticated:
            form = Album_Form()
            return render(request, 'album.html', {'form': form})
        else:
            return redirect('login')

    def post(self, request):
        if request.user.is_authenticated:
            form = Album_Form(request.POST)
            if form.is_valid():
                form.save()
            return render(request, 'album.html', {'form': form})
        else:
            return redirect('login')



    # if request.user.is_authenticated:
    #     if request.method == 'POST':
    #         form = Album_Form(request.POST)
    #         if form.is_valid():
    #              form.save()
    #     else:
    #         form = Album_Form()
    #     return render(request,'album.html',{'form': form})
    # else:
    #     return redirect('login')



# edit  
method_decorator(login_required , name = 'dispatch')
class edit(UpdateView):
    model = Album_Model
    form_class = Album_Form
    template_name = 'album.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('home')


    # if request.user.is_authenticated:
    #     item = Album_Model.objects.get(pk=id)
    #     print(item)
    #     form = Album_Form(instance=item)
    #     if request.method == 'POST': 
    #         form = Album_Form(request.POST , instance=item)
    #         if form.is_valid():
    #             form.save()
    #             return redirect('album')
    #     return render(request,'album.html',{'form': form})
    # else:
    #     return redirect('login')


method_decorator(login_required , name = 'dispatch')
class delete(DeleteView):
    model = Album_Model
    template_name = 'delete_class_based_view.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('home')


    # if request.user.is_authenticated:
    #     item = Album_Model.objects.get(pk=id)
    #     item.delete()
    #     return redirect('album')
    # else:
    #     return redirect('login')
             
