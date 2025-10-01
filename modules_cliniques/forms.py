from django import forms
from .models import Consultation, Patient, Urgence, EFR, Oncologie

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['patient', 'date', 'motif', 'diagnostic', 'medecin', 'compte_rendu']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'compte_rendu': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient'].queryset = Patient.objects.all().order_by('nom', 'prenom')
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.TextInput, forms.Textarea, forms.Select, forms.DateInput)):
                current_class = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = f'{current_class} form-control form-control-sm'.strip()


class UrgenceForm(forms.ModelForm):
    class Meta:
        model = Urgence
        fields = ['patient', 'date', 'type', 'prise_en_charge']
        widgets = {
            'date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'prise_en_charge': forms.Textarea(attrs={'rows': 4}),
            'type': forms.TextInput(),
        }
        labels = {
            'date': "Date et heure d'admission",
            'type': "Type d'urgence",
            'prise_en_charge': "Prise en charge et traitements"
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient'].queryset = Patient.objects.all().order_by('nom', 'prenom')
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.TextInput, forms.Textarea, forms.Select, forms.DateTimeInput)):
                current_class = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = f'{current_class} form-control form-control-sm'.strip()


class OncologieForm(forms.ModelForm):
    class Meta:
        model = Oncologie
        fields = ['patient', 'diagnostic', 'stade', 'traitements', 'suivi']
        widgets = {
            'traitements': forms.Textarea(attrs={'rows': 5}),
            'suivi': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient'].queryset = Patient.objects.all().order_by('nom', 'prenom')
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.TextInput, forms.Textarea, forms.Select, forms.DateInput)):
                current_class = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = f'{current_class} form-control form-control-sm'.strip()


class EFRForm(forms.ModelForm):
    class Meta:
        model = EFR
        fields = ['patient', 'date', 'resultats', 'interpretation']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'resultats': forms.Textarea(attrs={'rows': 10}),
            'interpretation': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient'].queryset = Patient.objects.all().order_by('nom', 'prenom')
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.TextInput, forms.Textarea, forms.Select, forms.DateInput)):
                current_class = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = f'{current_class} form-control form-control-sm'.strip()
