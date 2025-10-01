from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from administration.decorators import group_required
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Hospitalisation, Chambre, Lit
from patients.models import Patient
from django.db.models import Q
from datetime import date

# Dashboard Hospitalisation
@login_required
@group_required('Administrateur', 'Médecin', "Agent d'accueil")
def hospitalisation_dashboard(request):
    hospitalisations_actives = Hospitalisation.objects.filter(date_sortie__isnull=True).count()
    lits_libres = Lit.objects.filter(etat='libre').count()
    lits_occupes = Lit.objects.filter(etat='occupe').count()
    total_chambres = Chambre.objects.count()
    
    context = {
        'hospitalisations_actives': hospitalisations_actives,
        'lits_libres': lits_libres,
        'lits_occupes': lits_occupes,
        'total_chambres': total_chambres,
    }
    return render(request, 'hospitalisation/dashboard.html', context)

# === GESTION DES HOSPITALISATIONS ===

# Liste des hospitalisations
@login_required
@group_required('Administrateur', 'Médecin', "Agent d'accueil")
def hospitalisation_list(request):
    hospitalisations = Hospitalisation.objects.all().order_by('-date_entree')
    return render(request, 'hospitalisation/hospitalisation_list.html', {'hospitalisations': hospitalisations})

# Détail d'une hospitalisation
@login_required
@group_required('Administrateur', 'Médecin', "Agent d'accueil")
def hospitalisation_detail(request, pk):
    hospitalisation = get_object_or_404(Hospitalisation, pk=pk)
    return render(request, 'hospitalisation/hospitalisation_detail.html', {'hospitalisation': hospitalisation})

# Nouvelle hospitalisation
@login_required
@group_required('Administrateur', 'Médecin')
def hospitalisation_create(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        lit_id = request.POST.get('lit')
        date_entree = request.POST.get('date_entree')
        motif = request.POST.get('motif')
        medecin_referent = request.POST.get('medecin_referent')
        
        try:
            patient = Patient.objects.get(pk=patient_id)
            lit = Lit.objects.get(pk=lit_id)
            
            # Vérifier que le lit est libre
            if lit.etat != 'libre':
                messages.error(request, 'Ce lit n\'est pas disponible.')
                return redirect('hospitalisation:hospitalisation_create')
            
            # Créer l'hospitalisation
            hospitalisation = Hospitalisation.objects.create(
                patient=patient,
                lit=lit,
                date_entree=date_entree,
                motif=motif,
                medecin_referent=medecin_referent
            )
            
            # Marquer le lit comme occupé
            lit.etat = 'occupe'
            lit.save()
            
            messages.success(request, 'Hospitalisation créée avec succès.')
            return redirect('hospitalisation:hospitalisation_detail', pk=hospitalisation.pk)
            
        except (Patient.DoesNotExist, Lit.DoesNotExist):
            messages.error(request, 'Patient ou lit introuvable.')
    
    patients = Patient.objects.all()
    lits_libres = Lit.objects.filter(etat='libre')
    context = {
        'patients': patients,
        'lits_libres': lits_libres,
    }
    return render(request, 'hospitalisation/hospitalisation_form.html', context)

# Sortie d'hospitalisation
@login_required
@group_required('Administrateur', 'Médecin')
def hospitalisation_sortie(request, pk):
    hospitalisation = get_object_or_404(Hospitalisation, pk=pk)
    
    if request.method == 'POST':
        date_sortie = request.POST.get('date_sortie')
        hospitalisation.date_sortie = date_sortie
        hospitalisation.save()
        
        # Libérer le lit
        if hospitalisation.lit:
            hospitalisation.lit.etat = 'libre'
            hospitalisation.lit.save()
        
        messages.success(request, 'Sortie enregistrée avec succès.')
        return redirect('hospitalisation:hospitalisation_detail', pk=hospitalisation.pk)
    
    return render(request, 'hospitalisation/hospitalisation_sortie.html', {'hospitalisation': hospitalisation})

# === GESTION DES CHAMBRES ===

# Liste des chambres
@login_required
@group_required('Administrateur', 'Médecin', "Agent d'accueil")
def chambre_list(request):
    chambres = Chambre.objects.all()
    return render(request, 'hospitalisation/chambre_list.html', {'chambres': chambres})

# Détail d'une chambre
@login_required
@group_required('Administrateur', 'Médecin', "Agent d'accueil")
def chambre_detail(request, pk):
    chambre = get_object_or_404(Chambre, pk=pk)
    lits = Lit.objects.filter(chambre=chambre)
    return render(request, 'hospitalisation/chambre_detail.html', {'chambre': chambre, 'lits': lits})

# Nouvelle chambre
@login_required
@group_required('Administrateur', "Agent d'accueil")
def chambre_create(request):
    if request.method == 'POST':
        numero = request.POST.get('numero')
        type_chambre = request.POST.get('type')
        capacite = request.POST.get('capacite')
        
        chambre = Chambre.objects.create(
            numero=numero,
            type=type_chambre,
            capacite=capacite
        )
        
        messages.success(request, 'Chambre créée avec succès.')
        return redirect('hospitalisation:chambre_detail', pk=chambre.pk)
    
    return render(request, 'hospitalisation/chambre_form.html')

# === GESTION DES LITS ===

# Liste des lits
@login_required
@group_required('Administrateur', 'Médecin', "Agent d'accueil")
def lit_list(request):
    lits = Lit.objects.all().select_related('chambre')
    return render(request, 'hospitalisation/lit_list.html', {'lits': lits})

# Nouveau lit
@login_required
@group_required('Administrateur', "Agent d'accueil")
def lit_create(request):
    if request.method == 'POST':
        numero = request.POST.get('numero')
        chambre_id = request.POST.get('chambre')
        etat = request.POST.get('etat', 'libre')
        
        try:
            chambre = Chambre.objects.get(pk=chambre_id)
            lit = Lit.objects.create(
                numero=numero,
                chambre=chambre,
                etat=etat
            )
            
            messages.success(request, 'Lit créé avec succès.')
            return redirect('hospitalisation:chambre_detail', pk=chambre.pk)
            
        except Chambre.DoesNotExist:
            messages.error(request, 'Chambre introuvable.')
    
    chambres = Chambre.objects.all()
    return render(request, 'hospitalisation/lit_form.html', {'chambres': chambres})

# Changer l'état d'un lit
@login_required
@group_required('Administrateur', "Agent d'accueil")
def lit_change_etat(request, pk):
    lit = get_object_or_404(Lit, pk=pk)
    
    if request.method == 'POST':
        nouvel_etat = request.POST.get('etat')
        lit.etat = nouvel_etat
        lit.save()
        
        messages.success(request, f'État du lit {lit.numero} mis à jour.')
        return redirect('hospitalisation:chambre_detail', pk=lit.chambre.pk)
    
    return render(request, 'hospitalisation/lit_change_etat.html', {'lit': lit})
