from django.shortcuts import render, get_object_or_404, redirect
from product.filters import VenteFilter
from .forms import  ContactForm, DemandeForm, ReponseForm
from contact.models import Demande, Reponse
from .filters import ContactFilter, DemandeFilter, ReponseFilter
from users.models import User

# ------------- Direction -------------------


def direction(request):
    directions = User.objects.all()
    myContactFilter = ContactFilter(request.GET, queryset=directions)
    directions = myContactFilter.qs
    context = {'directions': directions, 'myContactFilter': myContactFilter,}
    return render(request, 'contact/direction.html', context)


def addDirection(request):
    if request.method == "POST":
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ContactForm()
    return render(request, 'contact/add_direction.html', {'form': form})


def listDirection(request):
    directions = User.objects.all()
    myContactFilter = ContactFilter(request.GET, queryset=directions)
    directions = myContactFilter.qs
    context = {'directions': directions, 'myContactFilter': myContactFilter,}
    return render(request, 'contact/list_direction.html', context)


def detailDirection(request, pk):
    direction = get_object_or_404(User, id=pk)
    vente = direction.vente_set.all()
    myVenteFilter = VenteFilter(request.GET, queryset=vente)
    vente = myVenteFilter.qs
    total_vente = vente.count()
    context = {
        'direction': direction, 'vente': vente,
        'total_vente': total_vente,
        'myVenteFilter': myVenteFilter,
        }
    return render(request, 'contact/detail_direction.html', context)


def updateDirection(request, pk):
    direction = User.objects.get(id=pk)
    form = ContactForm(instance=direction)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=direction)
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {'form': form}
    return render(request, 'contact/update_direction.html', context)


def deleteDirection(request, pk):
    direction = User.objects.get(id=pk)
    if request.method == 'POST':
        direction.delete()
        return redirect('home')
    context = {'direction': direction}
    return render(request, 'contact/delete_direction.html', context)


# ------------------ Demande ou Expression de besoins --------------------------------

#@login_required(login_url="/login/")
def creer_demande(request):
    #expediteur =get_object_or_404(User, id=pk)
    if request.method == 'POST':
        form = DemandeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('demandeur')
    else:
        form = DemandeForm()
    context = {'form': form,
        }
    return render(request, 'demande/creer_demande.html', context)


def demande_update(request, pk):
    demande = Demande.objects.get(id=pk)
    form = DemandeForm(instance=demande)
    if request.method == 'POST':
        form = DemandeForm(request.POST, instance=demande)
        if form.is_valid():
            form.save()
            redirect('demande_detail', demande.id)
    return render(request, 'demande/demande_update.html', context = {'form': form})


def demande_list(request):
    #user = request.user
    demandes = Demande.objects.all().order_by('-date_creation')
    myDemandeFilter = DemandeFilter(request.GET, queryset=demandes)
    demandes = myDemandeFilter.qs
    total_demande = demandes.count()
    context = {'demandes': demandes, 'total_demande': total_demande, 'myDemandeFilter': myDemandeFilter}
    return render(request, 'demande/demande_list.html', context)


def list_demande(request):
    user = request.user
    demandes = Demande.objects.filter(expediteur=user).order_by('-date_creation')
    myDemandeFilter = DemandeFilter(request.GET, queryset=demandes)
    demandes = myDemandeFilter.qs
    total_demande = demandes.count()
    context = {'demandes': demandes, 'total_demande': total_demande, 'myDemandeFilter': myDemandeFilter}
    return render(request, 'demande/demande_list.html', context)


def demande_detail(request, pk):
    demande = get_object_or_404(Demande, id=pk)
    #reponse = demande.reponse.set_all()
    #total_reponse = reponse.count()
    context = {
        'demande_id': demande.id,
        'demande': demande,
        }
    return render(request, 'demande/demande_detail.html', context)


# --------------------  LES REPONSES -------------------------
def answer_demande(request, pk):
    demande = get_object_or_404(Demande, id=pk)
    if request.method == "POST":
        form = ReponseForm(request.POST, request.FILES)
        if form.is_valid():
            reponse = form.save(commit=False)
            reponse.demande = demande
            #reponse.statut = True
            reponse.save()
            return redirect('list_demande')
    else:
        form = ReponseForm()
    return render(request, 'demande/answer_demande.html', {'form': form})


def list_reponses(request):
    reponses = Reponse.objects.all().order_by('-date_creation')
    myReponseFilter = ReponseFilter(request.GET, queryset=reponses)
    reponses = myReponseFilter.qs
    total_reponse = reponses.count()
    context = {'reponses': reponses, 'myReponseFilter': myReponseFilter, 'total_reponse': total_reponse, }
    return render(request, 'demande/list_reponses.html', context)


def repondant(request):
    user = request.user
    reponses = Reponse.objects.filter(destinataire=user).order_by('-date_creation')
    myReponseFilter = ReponseFilter(request.GET, queryset=reponses)
    reponses = myReponseFilter.qs
    total_reponse = reponses.count()
    context = {'reponses': reponses, 'myReponseFilter': myReponseFilter, 'total_reponse': total_reponse, }
    return render(request, 'users/repondant.html', context)


def detail_reponse(request, pk):
    reponse = get_object_or_404(Reponse, id=pk)
    context = {
        'reponse': reponse,
        }
    return render(request, 'demande/detail_reponse.html', context)


# -------------------------- Tableau de bord -----------------
def tableau_de_bord(request):
    demandes = Demande.objects.filter(destinataire=request.user).order_by('-date_creation')
    return render(request, 'demande/tableau_de_bord.html', {'demande': demandes})


# ---------------------------- Liste des statuts -------------------------
def attente_list(request):
    reponses = Reponse.objects.filter(statut='EN_ATTENTE').order_by('-date_creation')
    myReponseFilter = ReponseFilter(request.GET, queryset=reponses)
    reponses = myReponseFilter.qs
    total_reponse = reponses.count()
    context = {'reponses': reponses, 'myReponseFilter': myReponseFilter, 'total_reponse': total_reponse, }
    return render(request, 'demande/list_reponses.html', context)


def valide_list(request):
    reponses = Reponse.objects.filter(statut='VALIDEE').order_by('-date_creation')
    myReponseFilter = ReponseFilter(request.GET, queryset=reponses)
    reponses = myReponseFilter.qs
    total_reponse = reponses.count()
    context = {'reponses': reponses, 'myReponseFilter': myReponseFilter, 'total_reponse': total_reponse, }
    return render(request, 'demande/list_reponses.html', context)


def rejete_list(request):
    reponses = Reponse.objects.filter(statut='REJETEE').order_by('-date_creation')
    myReponseFilter = ReponseFilter(request.GET, queryset=reponses)
    reponses = myReponseFilter.qs
    total_reponse = reponses.count()
    context = {'reponses': reponses, 'myReponseFilter': myReponseFilter, 'total_reponse': total_reponse, }
    return render(request, 'demande/list_reponses.html', context)


def encours_list(request):
    reponses = Reponse.objects.filter(statut='EN_COURS').order_by('-date_creation')
    myReponseFilter = ReponseFilter(request.GET, queryset=reponses)
    reponses = myReponseFilter.qs
    total_reponse = reponses.count()
    context = {'reponses': reponses, 'myReponseFilter': myReponseFilter, 'total_reponse': total_reponse, }
    return render(request, 'demande/list_reponses.html', context)


def cloture_list(request):
    reponses = Reponse.objects.filter(statut='CLOTUREE').order_by('-date_creation')
    myReponseFilter = ReponseFilter(request.GET, queryset=reponses)
    reponses = myReponseFilter.qs
    total_reponse = reponses.count()
    context = {'reponses': reponses, 'myReponseFilter': myReponseFilter, 'total_reponse': total_reponse, }
    return render(request, 'demande/list_reponses.html', context)


# -----------------  ETAPES -----------------

#@login_required(login_url="/login/")
