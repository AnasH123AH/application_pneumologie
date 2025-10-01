from django.urls import path
from . import views

app_name = 'hospitalisation'

urlpatterns = [
    # Dashboard
    path('', views.hospitalisation_dashboard, name='dashboard'),
    
    # Hospitalisations
    path('hospitalisations/', views.hospitalisation_list, name='hospitalisation_list'),
    path('hospitalisations/<int:pk>/', views.hospitalisation_detail, name='hospitalisation_detail'),
    path('hospitalisations/nouvelle/', views.hospitalisation_create, name='hospitalisation_create'),
    path('hospitalisations/<int:pk>/sortie/', views.hospitalisation_sortie, name='hospitalisation_sortie'),
    
    # Chambres
    path('chambres/', views.chambre_list, name='chambre_list'),
    path('chambres/<int:pk>/', views.chambre_detail, name='chambre_detail'),
    path('chambres/nouvelle/', views.chambre_create, name='chambre_create'),
    
    # Lits
    path('lits/', views.lit_list, name='lit_list'),
    path('lits/nouveau/', views.lit_create, name='lit_create'),
    path('lits/<int:pk>/etat/', views.lit_change_etat, name='lit_change_etat'),
]
