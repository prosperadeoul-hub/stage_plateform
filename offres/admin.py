from django.contrib import admin
from .models import Offre

# Register your models here.
class OffreAdmin(admin.ModelAdmin):
    list_display = ('titre', 'description', 'entreprise', 'localisation', 'date_publication', 'date_expiration')
    list_filter = ('entreprise', 'localisation')
    search_fields = ('titre', 'entreprise', 'description')
    date_hierarchy = 'date_publication'
admin.site.register(Offre, OffreAdmin)