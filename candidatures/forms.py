from django import forms
from .models import Candidature

class CandidatureForm(forms.ModelForm):
    class Meta:
        model = Candidature
        fields = ['cv', 'lettre_motivation']
        widgets = {
            'cv': forms.FileInput(attrs={'accept': '.pdf,.doc,.docx'}),
            'lettre_motivation': forms.FileInput(attrs={'accept': '.pdf,.doc,.docx'}),
        }