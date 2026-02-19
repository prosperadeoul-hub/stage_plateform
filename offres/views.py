from django.shortcuts import render
from .models import Offre

# Create your views here.
# offres/views.py
from candidatures.models import Candidature

def offre(request):
    offres = Offre.objects.all()
    deja_postule = set()
    if request.user.is_authenticated:
        deja_postule = set(request.user.candidatures.values_list('offre_id', flat=True))
    return render(request, 'offres/offre.html', {
        'offres': offres,
        'deja_postule': deja_postule
    })
