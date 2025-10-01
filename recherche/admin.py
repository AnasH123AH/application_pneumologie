from django.contrib import admin
from .models import Cohorte, EssaiClinique, Inclusion

@admin.register(Cohorte)
class CohorteAdmin(admin.ModelAdmin):
    list_display = ('nom', 'description')
    search_fields = ('nom',)

@admin.register(EssaiClinique)
class EssaiCliniqueAdmin(admin.ModelAdmin):
    list_display = ('nom', 'promoteur', 'phase', 'statut')
    search_fields = ('nom', 'promoteur', 'phase', 'statut')

@admin.register(Inclusion)
class InclusionAdmin(admin.ModelAdmin):
    list_display = ('patient', 'essai', 'date_inclusion', 'statut')
    search_fields = ('patient__nom', 'essai__nom', 'statut')
    list_filter = ('date_inclusion', 'statut')

# Register your models here.
