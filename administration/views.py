from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, Group
from .decorators import group_required
from patients.models import Patient
from hospitalisation.models import Hospitalisation, Lit
from .models import Personnel
from .forms import PersonnelForm, CustomUserCreationForm, CustomUserChangeForm, GroupForm

from django.db.models import Count, Q
from datetime import datetime, timedelta
import json

@login_required
def main_dashboard(request):
    # Récupérer les paramètres de filtre
    periode = request.GET.get('periode', '6mois')  # 1mois, 3mois, 6mois, annee
    medecin_nom = request.GET.get('medecin')  # champ texte medecin_referent
    statut = request.GET.get('statut', 'tous')  # tous, en_cours, sortis
    
    # Filtre de base pour les hospitalisations
    hospitalisations = Hospitalisation.objects.all()
    
    # Appliquer les filtres
    if medecin_nom:
        hospitalisations = hospitalisations.filter(medecin_referent=medecin_nom)
    
    if statut == 'en_cours':
        hospitalisations = hospitalisations.filter(date_sortie__isnull=True)
    elif statut == 'sortis':
        hospitalisations = hospitalisations.filter(date_sortie__isnull=False)
    
    # Calculer les indicateurs principaux
    hospitalisations_actives = Hospitalisation.objects.filter(date_sortie__isnull=True).count()
    lits_disponibles = Lit.objects.filter(etat='Libre').count()
    total_lits = Lit.objects.count()
    
    # Données pour le graphique de répartition par sexe
    patients = Patient.objects.all()
    male_patients = patients.filter(sexe='M').count()
    female_patients = patients.filter(sexe='F').count()
    total_patients = patients.count()
    
    # Préparer les données pour le graphique des hospitalisations
    today = datetime.now().date()
    monthly_data = []
    monthly_labels = []
    
    # Déterminer la période en fonction du filtre
    if periode == '1mois':
        months = 1
    elif periode == '3mois':
        months = 3
    elif periode == 'annee':
        months = 12
    else:  # 6mois par défaut
        months = 6
    
    # Générer les données mensuelles
    for i in range(months, 0, -1):
        month = today - timedelta(days=30*i)
        start_date = month.replace(day=1)
        
        if i == 1:  # Dernier mois jusqu'à aujourd'hui
            end_date = today
        else:
            next_month = month + timedelta(days=32)
            end_date = next_month.replace(day=1) - timedelta(days=1)
        
        # Filtrer les hospitalisations pour la période
        count = hospitalisations.filter(
            Q(date_sortie__isnull=True) | Q(date_sortie__gte=start_date),
            date_entree__lte=end_date
        ).count()
        
        monthly_data.append(count)
        monthly_labels.append(start_date.strftime('%b %Y'))
    
    # Préparer les listes pour les filtres
    # Liste des médecins basée sur les valeurs distinctes du champ texte medecin_referent
    medecins = Hospitalisation.objects.values_list('medecin_referent', flat=True).distinct().order_by('medecin_referent')
    
    # Préparer les données pour le template
    context = {
        # Données principales
        'total_patients': total_patients,
        'hospitalisations_actives': hospitalisations_actives,
        'lits_disponibles': lits_disponibles,
        'total_lits': total_lits,
        'male_patients': male_patients,
        'female_patients': female_patients,
        'monthly_data': json.dumps(monthly_data),
        'monthly_labels': json.dumps(monthly_labels),
        
        # Filtres
        'filtre_periode': periode,
        'filtre_medecin': medecin_nom,
        'filtre_statut': statut,
        'medecins': medecins,
    }
    return render(request, 'dashboard.html', context)

@login_required
@group_required('Administrateur')
def administration_dashboard(request):
    total_personnel = Personnel.objects.count()
    total_users = User.objects.count()
    total_groups = Group.objects.count()
    context = {
        'total_personnel': total_personnel,
        'total_users': total_users,
        'total_groups': total_groups,
    }
    return render(request, 'administration/dashboard.html', context)


# === CRUD pour Personnel ===

@login_required
@group_required('Administrateur')
def personnel_list(request):
    personnel = Personnel.objects.all().order_by('nom', 'prenom')
    return render(request, 'administration/personnel_list.html', {'personnel': personnel})

@login_required
@group_required('Administrateur')
def personnel_create(request):
    if request.method == 'POST':
        form = PersonnelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('administration:personnel_list')
    else:
        form = PersonnelForm()
    return render(request, 'administration/personnel_form.html', {'form': form})

@login_required
@group_required('Administrateur')
def personnel_update(request, pk):
    membre = get_object_or_404(Personnel, pk=pk)
    if request.method == 'POST':
        form = PersonnelForm(request.POST, instance=membre)
        if form.is_valid():
            form.save()
            return redirect('administration:personnel_list')
    else:
        form = PersonnelForm(instance=membre)
    return render(request, 'administration/personnel_form.html', {'form': form, 'membre': membre})

@login_required
@group_required('Administrateur')
def personnel_delete(request, pk):
    membre = get_object_or_404(Personnel, pk=pk)
    if request.method == 'POST':
        membre.delete()
        return redirect('administration:personnel_list')
    return render(request, 'administration/personnel_confirm_delete.html', {'membre': membre})


# === Gestion des Utilisateurs ===

@login_required
@group_required('Administrateur')
def user_list(request):
    users = User.objects.all().order_by('username')
    context = {
        'users': users
    }
    return render(request, 'administration/user_list.html', context)

@login_required
@group_required('Administrateur')
def user_create(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('administration:user_list')
    else:
        form = CustomUserCreationForm()
    return render(request, 'administration/user_form.html', {'form': form})

@login_required
@group_required('Administrateur')
def user_update(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = CustomUserChangeForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('administration:user_list')
    else:
        form = CustomUserChangeForm(instance=user)
    return render(request, 'administration/user_form.html', {'form': form, 'user_obj': user})

@login_required
@group_required('Administrateur')
def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        # On ne supprime pas le superutilisateur pour des raisons de sécurité
        if not user.is_superuser:
            user.delete()
        return redirect('administration:user_list')
    return render(request, 'administration/user_confirm_delete.html', {'user_obj': user})


# === Gestion des Groupes ===

@login_required
@group_required('Administrateur')
def group_list(request):
    groups = Group.objects.all().order_by('name')
    context = {
        'groups': groups
    }
    return render(request, 'administration/group_list.html', context)

@login_required
@group_required('Administrateur')
def group_create(request):
    if request.method == 'POST':
        form = GroupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('administration:group_list')
    else:
        form = GroupForm()
    return render(request, 'administration/group_form.html', {'form': form})

@login_required
@group_required('Administrateur')
def group_update(request, pk):
    group = get_object_or_404(Group, pk=pk)
    if request.method == 'POST':
        form = GroupForm(request.POST, instance=group)
        if form.is_valid():
            form.save()
            return redirect('administration:group_list')
    else:
        form = GroupForm(instance=group)
    return render(request, 'administration/group_form.html', {'form': form, 'group_obj': group})

@login_required
@group_required('Administrateur')
def group_delete(request, pk):
    group = get_object_or_404(Group, pk=pk)
    if request.method == 'POST':
        group.delete()
        return redirect('administration:group_list')
    return render(request, 'administration/group_confirm_delete.html', {'group_obj': group})
