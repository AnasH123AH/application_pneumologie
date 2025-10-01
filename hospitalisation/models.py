from django.db import models
from patients.models import Patient

class Chambre(models.Model):
    numero = models.CharField(max_length=10)
    type = models.CharField(max_length=50)
    capacite = models.PositiveIntegerField()

    def __str__(self):
        return f"Chambre {self.numero} ({self.type})"

    def lits_occupes_count(self):
        return self.lit_set.filter(etat='occupe').count()

    def lits_libres_count(self):
        return self.lit_set.filter(etat='libre').count()

    def lits_maintenance_count(self):
        return self.lit_set.filter(etat='maintenance').count()

class Lit(models.Model):
    numero = models.CharField(max_length=10)
    chambre = models.ForeignKey(Chambre, on_delete=models.CASCADE)
    etat = models.CharField(max_length=20, choices=[('libre','Libre'),('occupe','Occupé'),('maintenance','Maintenance')])

    def __str__(self):
        return f"Lit {self.numero} - {self.chambre}"

    def get_current_hospitalisation(self):
        """
        Retourne l'hospitalisation en cours pour ce lit (celle sans date de sortie).
        Retourne None si le lit n'est pas associé à une hospitalisation active.
        """
        return self.hospitalisation_set.filter(date_sortie__isnull=True).first()

class Hospitalisation(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    lit = models.ForeignKey(Lit, on_delete=models.SET_NULL, null=True)
    date_entree = models.DateField()
    date_sortie = models.DateField(blank=True, null=True)
    motif = models.CharField(max_length=200)
    medecin_referent = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.patient} ({self.date_entree})"

# Create your models here.
