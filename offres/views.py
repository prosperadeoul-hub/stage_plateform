from django.shortcuts import render

# Create your views here.
def offre(request):
    return render(request, 'offres/offre.html')