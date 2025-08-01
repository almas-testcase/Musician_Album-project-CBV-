from django.db import models
from musician.models import musician_model 

# Create your models here.
class Album_Model(models.Model):
    album_name = models.CharField(max_length=20)
    Release_date = models.DateField()
    RATING_CHOICES = [(1,1),(2,2),(3,3),(4,4),(5,5)]
    Rating = models.IntegerField(choices=RATING_CHOICES) 

    musician = models.ForeignKey(musician_model,on_delete=models.CASCADE)
    

    def __str__(self):
        return f"{self.album_name}"