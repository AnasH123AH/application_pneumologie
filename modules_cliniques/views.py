from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from administration.decorators import group_required
from django.urls import reverse_lazy
from .models import Consultation, Oncologie, Urgence, EFR
from patients.models import Patient
from .forms import ConsultationForm, UrgenceForm, EFRForm, OncologieForm

@login_required
@group_required('Administrateur', 'Médecin')
def cliniques_dashboard(request):
    total_consultations = Consultation.objects.count()
    total_efr = EFR.objects.count()
    total_oncologie = Oncologie.objects.count()
    total_urgences = Urgence.objects.count()
    
    context = {
        'total_consultations': total_consultations,
        'total_efr': total_efr,
        'total_oncologie': total_oncologie,
        'total_urgences': total_urgences,
    }
    return render(request, 'modules_cliniques/dashboard.html', context)

# === CRUD pour Consultations ===

@login_required
@group_required('Administrateur', 'Médecin')
def consultation_list(request):
    consultations = Consultation.objects.select_related('patient').all().order_by('-date')
    return render(request, 'modules_cliniques/consultation_list.html', {'consultations': consultations})

@login_required
@group_required('Administrateur', 'Médecin')
def consultation_detail(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    return render(request, 'modules_cliniques/consultation_detail.html', {'consultation': consultation})

@login_required
@group_required('Administrateur', 'Médecin')
def consultation_create(request, patient_id=None):
    initial_data = {}
    if patient_id:
        initial_data['patient'] = get_object_or_404(Patient, pk=patient_id)

    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('modules_cliniques:consultation_list')
    else:
        form = ConsultationForm(initial=initial_data)
        
    return render(request, 'modules_cliniques/consultation_form.html', {'form': form})

@login_required
@group_required('Administrateur', 'Médecin')
def consultation_update(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    if request.method == 'POST':
        form = ConsultationForm(request.POST, instance=consultation)
        if form.is_valid():
            form.save()
            return redirect('modules_cliniques:consultation_detail', pk=consultation.pk)
    else:
        form = ConsultationForm(instance=consultation)
    
    return render(request, 'modules_cliniques/consultation_form.html', {'form': form, 'consultation': consultation})

@login_required
@group_required('Administrateur', 'Médecin')
def consultation_delete(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    if request.method == 'POST':
        consultation.delete()
        return redirect('modules_cliniques:consultation_list')
    
    return render(request, 'modules_cliniques/consultation_confirm_delete.html', {'consultation': consultation})

# === CRUD pour EFR ===

@login_required
@group_required('Administrateur', 'Médecin')
def efr_list(request):
    efrs = EFR.objects.select_related('patient').all().order_by('-date')
    return render(request, 'modules_cliniques/efr_list.html', {'efrs': efrs})

@login_required
@group_required('Administrateur', 'Médecin')
def efr_detail(request, pk):
    efr = get_object_or_404(EFR, pk=pk)
    return render(request, 'modules_cliniques/efr_detail.html', {'efr': efr})

@login_required
@group_required('Administrateur', 'Médecin')
def efr_create(request):
    if request.method == 'POST':
        form = EFRForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('modules_cliniques:efr_list')
    else:
        initial_data = {}
        patient_id = request.GET.get('patient_id')
        if patient_id:
            initial_data['patient'] = patient_id
        form = EFRForm(initial=initial_data)
        
    return render(request, 'modules_cliniques/efr_form.html', {'form': form})

@login_required
@group_required('Administrateur', 'Médecin')
def efr_update(request, pk):
    efr = get_object_or_404(EFR, pk=pk)
    if request.method == 'POST':
        form = EFRForm(request.POST, instance=efr)
        if form.is_valid():
            form.save()
            return redirect('modules_cliniques:efr_detail', pk=pk)
    else:
        form = EFRForm(instance=efr)
    
    return render(request, 'modules_cliniques/efr_form.html', {'form': form})

@login_required
@group_required('Administrateur', 'Médecin')
def efr_delete(request, pk):
    efr = get_object_or_404(EFR, pk=pk)
    if request.method == 'POST':
        efr.delete()
        return redirect('modules_cliniques:efr_list')
    
    return render(request, 'modules_cliniques/efr_confirm_delete.html', {'efr': efr})

# === CRUD pour Oncologie ===

@login_required
@group_required('Administrateur', 'Médecin')
def oncologie_list(request):
    dossiers = Oncologie.objects.select_related('patient').all().order_by('-date_diagnostic')
    return render(request, 'modules_cliniques/oncologie_list.html', {'dossiers': dossiers})

@login_required
@group_required('Administrateur', 'Médecin')
def oncologie_detail(request, pk):
    dossier = get_object_or_404(Oncologie, pk=pk)
    return render(request, 'modules_cliniques/oncologie_detail.html', {'dossier': dossier})

@login_required
@group_required('Administrateur', 'Médecin')
def oncologie_create(request):
    if request.method == 'POST':
        form = OncologieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('modules_cliniques:oncologie_list')
    else:
        initial_data = {}
        patient_id = request.GET.get('patient_id')
        if patient_id:
            initial_data['patient'] = patient_id
        form = OncologieForm(initial=initial_data)
        
    return render(request, 'modules_cliniques/oncologie_form.html', {'form': form})

@login_required
@group_required('Administrateur', 'Médecin')
def oncologie_update(request, pk):
    dossier = get_object_or_404(Oncologie, pk=pk)
    if request.method == 'POST':
        form = OncologieForm(request.POST, instance=dossier)
        if form.is_valid():
            form.save()
            return redirect('modules_cliniques:oncologie_detail', pk=pk)
    else:
        form = OncologieForm(instance=dossier)
    
    return render(request, 'modules_cliniques/oncologie_form.html', {'form': form})

@login_required
@group_required('Administrateur', 'Médecin')
def oncologie_delete(request, pk):
    dossier = get_object_or_404(Oncologie, pk=pk)
    if request.method == 'POST':
        dossier.delete()
        return redirect('modules_cliniques:oncologie_list')
    
    return render(request, 'modules_cliniques/oncologie_confirm_delete.html', {'dossier': dossier})

# === CRUD pour Urgence ===

@login_required
@group_required('Administrateur', 'Médecin')
def urgence_list(request):
    urgences = Urgence.objects.select_related('patient').all().order_by('-date_admission')
    return render(request, 'modules_cliniques/urgence_list.html', {'urgences': urgences})

@login_required
@group_required('Administrateur', 'Médecin')
def urgence_detail(request, pk):
    urgence = get_object_or_404(Urgence, pk=pk)
    return render(request, 'modules_cliniques/urgence_detail.html', {'urgence': urgence})

@login_required
@group_required('Administrateur', 'Médecin')
def urgence_create(request):
    if request.method == 'POST':
        form = UrgenceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('modules_cliniques:urgence_list')
    else:
        initial_data = {}
        patient_id = request.GET.get('patient_id')
        if patient_id:
            initial_data['patient'] = patient_id
        form = UrgenceForm(initial=initial_data)
        
    return render(request, 'modules_cliniques/urgence_form.html', {'form': form})

@login_required
@group_required('Administrateur', 'Médecin')
def urgence_update(request, pk):
    urgence = get_object_or_404(Urgence, pk=pk)
    if request.method == 'POST':
        form = UrgenceForm(request.POST, instance=urgence)
        if form.is_valid():
            form.save()
            return redirect('modules_cliniques:urgence_detail', pk=pk)
    else:
        form = UrgenceForm(instance=urgence)
    
    return render(request, 'modules_cliniques/urgence_form.html', {'form': form})

@login_required
@group_required('Administrateur', 'Médecin')
def urgence_delete(request, pk):
    urgence = get_object_or_404(Urgence, pk=pk)
    if request.method == 'POST':
        urgence.delete()
        return redirect('modules_cliniques:urgence_list')
    
    return render(request, 'modules_cliniques/urgence_confirm_delete.html', {'urgence': urgence})
