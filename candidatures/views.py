from django.contrib.auth.decorators import login_required
from .models import Candidature
from .forms import CandidatureForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from offres.models import Offre

# Create your views here.
@login_required
def postuler(request, offre_id):
    offre = get_object_or_404(Offre, pk=offre_id)

    #on férifie si l'utilisateur a déjà postulé à cette offre
    if Candidature.objects.filter(user=request.user, offre=offre).exists():
        messages.warning(request, 'Vous avez déjà postulé à cette offre.')
        return redirect('offre')
    if request.method == 'POST':
        form = CandidatureForm(request.POST, request.FILES)
        if form.is_valid():
            candidature = form.save(commit=False)
            candidature.user = request.user
            candidature.offre = offre        
            candidature.save()
            messages.success(request, 'Votre candidature a été soumise avec succès.')
            return redirect('offre')
    else:
        form = CandidatureForm()
    return render(request, 'candidatures/postuler.html', {'form': form, 'offre': offre})

@login_required
def mes_candidatures(request):
    candidatures = Candidature.objects.filter(user=request.user)
    return render(request, 'candidatures/mes_candidatures.html', {'candidatures': candidatures})