from django.db import models
from patients.models import Patient

class Consultation(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateField()
    motif = models.CharField(max_length=200)
    diagnostic = models.CharField(max_length=200)
    medecin = models.CharField(max_length=100)
    compte_rendu = models.TextField()

    def __str__(self):
        return f"Consultation {self.patient} - {self.date}"

class Oncologie(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    diagnostic = models.CharField(max_length=200)
    stade = models.CharField(max_length=50)
    traitements = models.TextField()
    suivi = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Oncologie {self.patient}"

class Urgence(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateTimeField()
    type = models.CharField(max_length=100)
    prise_en_charge = models.TextField()

    def __str__(self):
        return f"Urgence {self.patient} - {self.date}"

class EFR(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateField()
    resultats = models.TextField()
    interpretation = models.TextField()

    def __str__(self):
        return f"EFR {self.patient} - {self.date}"

# Create your models here.
