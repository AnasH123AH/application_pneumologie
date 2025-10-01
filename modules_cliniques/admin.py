from django.contrib import admin
from .models import Consultation, Oncologie, Urgence, EFR

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('patient', 'date', 'motif', 'diagnostic', 'medecin')
    search_fields = ('patient__nom', 'patient__prenom', 'motif', 'diagnostic', 'medecin')
    list_filter = ('date',)

@admin.register(Oncologie)
class OncologieAdmin(admin.ModelAdmin):
    list_display = ('patient', 'diagnostic', 'stade')
    search_fields = ('patient__nom', 'diagnostic', 'stade')

@admin.register(Urgence)
class UrgenceAdmin(admin.ModelAdmin):
    list_display = ('patient', 'date', 'type')
    search_fields = ('patient__nom', 'type')
    list_filter = ('date',)

@admin.register(EFR)
class EFRAdmin(admin.ModelAdmin):
    list_display = ('patient', 'date')
    search_fields = ('patient__nom',)
    list_filter = ('date',)

# Register your models here.
