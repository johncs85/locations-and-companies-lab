from django.db import models

# Create your models here.
class Location(models.Model):
    street = models.CharField()
    city = models.CharField()
    state = models.CharField(max_length = 2)
