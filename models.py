from django.db import models
import os

# Create your models here.

class Ccrack(models.Model):
    image = models.ImageField(upload_to="home/static/save")

    def filename(self):
        return os.path.basename(self.image.name)
    

