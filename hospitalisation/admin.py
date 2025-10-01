from django.contrib import admin
from .models import Chambre, Lit, Hospitalisation

@admin.register(Chambre)
class ChambreAdmin(admin.ModelAdmin):
    list_display = ('numero', 'type', 'capacite')
    search_fields = ('numero', 'type')

@admin.register(Lit)
class LitAdmin(admin.ModelAdmin):
    list_display = ('numero', 'chambre', 'etat')
    list_filter = ('etat', 'chambre')
    search_fields = ('numero',)

@admin.register(Hospitalisation)
class HospitalisationAdmin(admin.ModelAdmin):
    list_display = ('patient', 'lit', 'date_entree', 'date_sortie', 'motif', 'medecin_referent')
    search_fields = ('patient__nom', 'patient__prenom', 'motif', 'medecin_referent')
    list_filter = ('date_entree', 'date_sortie', 'motif')

# Register your models here.
