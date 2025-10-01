from django.db import models

class Personnel(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    fonction = models.CharField(max_length=100)
    service = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.fonction})"

class Statistique(models.Model):
    type = models.CharField(max_length=100)
    valeur = models.FloatField()
    periode = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.type} - {self.periode}"

# Create your models here.
