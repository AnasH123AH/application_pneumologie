from django.shortcuts import render
from django.db.models import Q
from patients.models import Patient
from hospitalisation.models import Hospitalisation

def search_view(request):
    query = request.GET.get('q', '')
    patient_results = []
    hospitalisation_results = []

    if query:
        # Recherche dans les patients
        patient_results = Patient.objects.filter(
            Q(nom__icontains=query) |
            Q(prenom__icontains=query) |
            Q(numero_dossier__icontains=query)
        ).distinct()

        # Recherche dans les hospitalisations
        hospitalisation_results = Hospitalisation.objects.filter(
            Q(motif__icontains=query) |
            Q(medecin_referent__icontains=query)
        ).select_related('patient', 'lit').distinct()

    context = {
        'query': query,
        'patient_results': patient_results,
        'hospitalisation_results': hospitalisation_results,
        'total_results': len(patient_results) + len(hospitalisation_results)
    }
    return render(request, 'recherche/search_results.html', context)
