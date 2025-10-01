from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'date_naissance', 'sexe', 'numero_dossier')
    search_fields = ('nom', 'prenom', 'numero_dossier')

# Register your models here.
