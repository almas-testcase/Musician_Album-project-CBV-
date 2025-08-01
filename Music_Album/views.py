from django.shortcuts import render
from album.models import Album_Model
from musician.models import musician_model

from django.views import View


# def home(request , musi_slug = None):
#          album = Album_Model.objects.all()
#          musicians = musician_model.objects.all()
         
#          filtered_album = None

#          if musi_slug:
#                  musi = musician_model.objects.get(slug = musi_slug)
#                  filtered_album = Album_Model.objects.filter(musician = musi)
#          return render(request,'home.html',{
#                                              'album' : album , 
#                                              'musicians' : musicians ,
#                                              'filtered_album' : filtered_album ,
#                                             })



class home(View):
    def get(self, request, musi_slug=None):
        album = Album_Model.objects.all()
        musicians = musician_model.objects.all()

        filtered_album = None
        if musi_slug:
            musi = musician_model.objects.get(slug=musi_slug)
            filtered_album = Album_Model.objects.filter(musician=musi)

        return render(request, 'home.html', {
                                                'album': album,
                                                'musicians': musicians,
                                                'filtered_album': filtered_album,
                                            })