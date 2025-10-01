from django.contrib import admin
from .models import Personnel, Statistique

@admin.register(Personnel)
class PersonnelAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'fonction', 'service')
    search_fields = ('nom', 'prenom', 'fonction', 'service')

@admin.register(Statistique)
class StatistiqueAdmin(admin.ModelAdmin):
    list_display = ('type', 'valeur', 'periode')
    search_fields = ('type', 'periode')
    list_filter = ('periode',)

# Register your models here.
