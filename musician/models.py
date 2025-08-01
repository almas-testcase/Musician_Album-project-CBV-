from django.db import models

# Create your models here.
class musician_model(models.Model):
     First_name = models.CharField(max_length=20 )
     Last_name = models.CharField(max_length=20)
     Email = models.EmailField()
     Phone = models.CharField(max_length=11)
     Instrument_type = models.CharField(max_length=20)
     slug = models.SlugField(max_length=50 , unique= True , null=True , blank= True)


     def __str__(self):
          return f'{self.First_name}'