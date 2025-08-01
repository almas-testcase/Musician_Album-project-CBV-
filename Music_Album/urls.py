
from django.contrib import admin
from django.urls import path, include
from .import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home.as_view(), name = 'home'),
    path('musician_app/',include('musician.urls')),
    path('album_app/',include('album.urls')),
    path('Register/',include('accounts.urls')),
    path('musician/<slug:musi_slug>', views.home.as_view(), name = 'filtered_items'),
]
