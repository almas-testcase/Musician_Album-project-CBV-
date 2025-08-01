from django.contrib import admin
from .models import musician_model

# Register your models here.
# admin.site.register(musician_model)

# admin panel ke customize korar jonno je class / model use kora hy ,, seta hocche AdminModel

class musicianAdmin(admin.ModelAdmin):
    prepopulated_fields = {
                             'slug' : ('First_name',)
                          }
    list_display = ['First_name' , 'slug']

admin.site.register(musician_model, musicianAdmin)