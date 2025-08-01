
from django.urls import path
from . import views

urlpatterns = [
   path('album/', views.album.as_view(), name = 'album'),
   path('edit/<int:id>',views.edit.as_view(), name='edit'),
   path('delete/<int:id>',views.delete.as_view(), name='delete')
]
