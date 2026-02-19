from django.db import models
from django.contrib.auth.models import User
from offres.models import Offre

# Create your models here.
class Candidature(models.Model):
    STATUS_CHOICES = [
        ('en_attente', 'En attente'),
        ('acceptee', 'Acceptée'),
        ('refusee', 'Refusée'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='candidatures')
    offre = models.ForeignKey(Offre, on_delete=models.CASCADE, related_name='candidatures')
    cv = models.FileField(upload_to='cvs/')
    lettre_motivation = models.FileField(upload_to='lettres_motivation/', blank=True, null=True)
    date_candidature = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=STATUS_CHOICES, default='en_attente')

    class Meta:
        unique_together = ('user', 'offre')
        ordering = ['-date_candidature']

    def __str__(self):
        return f"Candidature de {self.user.username} pour l'offre {self.offre.titre}"