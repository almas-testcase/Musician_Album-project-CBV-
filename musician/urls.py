

from django.urls import path
from .import views

urlpatterns = [
   path('musician/', views.musician.as_view(), name = 'musician'),
   path('musician/edit/<int:id>', views.edit_musician.as_view(), name = 'edit_musician')
]
