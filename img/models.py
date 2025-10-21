from django.db import models

class Photo(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='pics/')
    
    def __str__(self):
        return self.name