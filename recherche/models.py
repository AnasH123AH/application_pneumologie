from django.db import models
from patients.models import Patient

class Cohorte(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField()
    criteres = models.TextField()

    def __str__(self):
        return self.nom

class EssaiClinique(models.Model):
    nom = models.CharField(max_length=100)
    promoteur = models.CharField(max_length=100)
    phase = models.CharField(max_length=20)
    statut = models.CharField(max_length=50)

    def __str__(self):
        return self.nom

class Inclusion(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    essai = models.ForeignKey(EssaiClinique, on_delete=models.CASCADE)
    date_inclusion = models.DateField()
    statut = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.patient} dans {self.essai}"

# Create your models here.
