from django.urls import path
from . import views

app_name = 'administration'

urlpatterns = [
    path('', views.main_dashboard, name='main_dashboard'),
    path('administration/', views.administration_dashboard, name='administration_dashboard'),

    # URLs pour la gestion du personnel
    path('administration/personnel/', views.personnel_list, name='personnel_list'),
    path('administration/personnel/nouveau/', views.personnel_create, name='personnel_create'),
    path('administration/personnel/<int:pk>/modifier/', views.personnel_update, name='personnel_update'),
    path('administration/personnel/<int:pk>/supprimer/', views.personnel_delete, name='personnel_delete'),

    # URLs pour la gestion des utilisateurs
    path('administration/users/', views.user_list, name='user_list'),
    path('administration/users/nouveau/', views.user_create, name='user_create'),
    path('administration/users/<int:pk>/modifier/', views.user_update, name='user_update'),
    path('administration/users/<int:pk>/supprimer/', views.user_delete, name='user_delete'),

    # URLs pour la gestion des groupes
    path('administration/groups/', views.group_list, name='group_list'),
    path('administration/groups/nouveau/', views.group_create, name='group_create'),
    path('administration/groups/<int:pk>/modifier/', views.group_update, name='group_update'),
    path('administration/groups/<int:pk>/supprimer/', views.group_delete, name='group_delete'),
]
