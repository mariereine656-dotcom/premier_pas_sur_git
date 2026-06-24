from django.shortcuts import render, redirect, get_object_or_404
from .models import Etudiant
from .forms import EtudiantForm


# Affichage
def liste_etudiants(request):
    etudiants = Etudiant.objects.all()
    return render(request, "etudiants/liste.html", {"etudiants": etudiants})


# Création
def ajouter_etudiant(request):
    if request.method == "POST":
        form = EtudiantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("liste")
    else:
        form = EtudiantForm()

    return render(request, "etudiants/formulaire.html", {"form": form})


# Modification
def modifier_etudiant(request, id):
    etudiant = get_object_or_404(Etudiant, id=id)

    if request.method == "POST":
        form = EtudiantForm(request.POST, instance=etudiant)
        if form.is_valid():
            form.save()
            return redirect("liste")
    else:
        form = EtudiantForm(instance=etudiant)

    return render(request, "etudiants/formulaire.html", {"form": form})


# Suppression
def supprimer_etudiant(request, id):
    etudiant = get_object_or_404(Etudiant, id=id)

    if request.method == "POST":
        etudiant.delete()
        return redirect("liste")

    return render(request, "etudiants/supprimer.html", {"etudiant": etudiant})


# Create your views here.
