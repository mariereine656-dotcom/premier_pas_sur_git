from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_etudiants, name='liste'),
    path('ajouter/', views.ajouter_etudiant, name='ajouter'),
    path('modifier/<int:id>/', views.modifier_etudiant, name='modifier'),
    path('supprimer/<int:id>/', views.supprimer_etudiant, name='supprimer'),
]