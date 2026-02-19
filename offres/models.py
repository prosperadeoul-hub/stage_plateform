from django.db import models

# Create your models here.
class Offre(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    entreprise = models.CharField(max_length=100)
    localisation = models.CharField(max_length=100)
    date_publication = models.DateField()
    date_expiration = models.DateField()