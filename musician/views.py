from django.shortcuts import render,redirect
from .forms import musician_Form
from .models import musician_model

from django.views import View
from django.views.generic import CreateView ,UpdateView ,DeleteView, DetailView
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.views import View

# Create your views here.
# def musician(request):
#     if request.user.is_authenticated:
#         if request.method == 'POST':
#             form = musician_Form(request.POST)
#             if form.is_valid():
#                 print(form.cleaned_data)
#                 form.save()
#         else:
#             form = musician_Form()
#         return render(request,'musician.html',{'form' : form})
#     else:
#         return redirect('login')
    

class musician(View):
    def get(self, request):
        if request.user.is_authenticated:
            form = musician_Form()
            return render(request, 'musician.html', {'form': form})
        else:
            return redirect('login')

    def post(self, request):
        if request.user.is_authenticated:
            form = musician_Form(request.POST)
            if form.is_valid():
                print(form.cleaned_data)
                form.save()
            return render(request, 'musician.html', {'form': form})
        else:
            return redirect('login')
        




method_decorator(login_required , name = 'dispatch')
class edit_musician(UpdateView):
          model = musician_model
          form_class = musician_Form
          template_name = 'musician.html'
          pk_url_kwarg = 'id'
          success_url = reverse_lazy('home')


    # if request.user.is_authenticated:
    #     item = musician_model.objects.get(pk=id)     # specific id dara model ta dorlam
    #     form = musician_Form(instance=item)          # id diye oi form ta fillup korlam
    #     if request.method == 'POST':
    #         form = musician_Form(request.POST , instance=item)
    #         if form.is_valid():
    #             form.save()
    #             return redirect('musician')
    #     else:
    #         return render(request,'musician.html',{'form' : form})
    # else:
    #     return redirect('login')