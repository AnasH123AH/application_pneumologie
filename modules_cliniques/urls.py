from django.urls import path
from . import views

app_name = 'modules_cliniques'

urlpatterns = [
    path('', views.cliniques_dashboard, name='dashboard'),
    
    # URLs pour Consultation
    path('consultations/', views.consultation_list, name='consultation_list'),
    path('consultations/nouvelle/', views.consultation_create, name='consultation_create'),
    path('consultations/nouvelle/<int:patient_id>/', views.consultation_create, name='consultation_create_patient'),
    path('consultations/<int:pk>/', views.consultation_detail, name='consultation_detail'),
    path('consultations/<int:pk>/modifier/', views.consultation_update, name='consultation_update'),
        path('consultations/<int:pk>/supprimer/', views.consultation_delete, name='consultation_delete'),

    # URLs pour EFR
    path('efr/', views.efr_list, name='efr_list'),
    path('efr/nouveau/', views.efr_create, name='efr_create'),
    path('efr/nouveau/<int:patient_id>/', views.efr_create, name='efr_create_patient'),
    path('efr/<int:pk>/', views.efr_detail, name='efr_detail'),
    path('efr/<int:pk>/modifier/', views.efr_update, name='efr_update'),
        path('efr/<int:pk>/supprimer/', views.efr_delete, name='efr_delete'),

    # URLs pour Oncologie
    path('oncologie/', views.oncologie_list, name='oncologie_list'),
    path('oncologie/nouveau/', views.oncologie_create, name='oncologie_create'),
    path('oncologie/nouveau/<int:patient_id>/', views.oncologie_create, name='oncologie_create_patient'),
    path('oncologie/<int:pk>/', views.oncologie_detail, name='oncologie_detail'),
    path('oncologie/<int:pk>/modifier/', views.oncologie_update, name='oncologie_update'),
        path('oncologie/<int:pk>/supprimer/', views.oncologie_delete, name='oncologie_delete'),

    # URLs pour Urgence
    path('urgences/', views.urgence_list, name='urgence_list'),
    path('urgences/nouveau/', views.urgence_create, name='urgence_create'),
    path('urgences/nouveau/<int:patient_id>/', views.urgence_create, name='urgence_create_patient'),
    path('urgences/<int:pk>/', views.urgence_detail, name='urgence_detail'),
    path('urgences/<int:pk>/modifier/', views.urgence_update, name='urgence_update'),
    path('urgences/<int:pk>/supprimer/', views.urgence_delete, name='urgence_delete'),
]
