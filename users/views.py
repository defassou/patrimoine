from django.contrib import messages
from django.contrib.auth import logout, authenticate, login
from .forms import UserForm
from django.shortcuts import render, get_object_or_404, redirect
from provider.models import Fournisseur
from product.models import Produit, Achat,Vente, Stock
from users.models import User
from contact.models import Demande, Reponse
from product.filters import AchatFilter, VenteFilter, ProduitFilter
from contact.filters import DemandeFilter
from provider.filters import FournisseurFilter

# --------------  Authentification -----------------

def register(request):
    form = UserForm()
    if request.method == 'POST':
        form = UserForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {'form': form}
    return render(request, 'users/register.html', context)


def home(request):
    form = UserForm()
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password1']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_dimg:
                return redirect('dimg')
            elif user.is_fournisseur:
                return redirect('fournisseur')
            elif user.is_producteur:
                return redirect('producteur')
            elif user.is_acheteur:
                return redirect('acheteur')
            elif user.is_livreur:
                return redirect('livreur')
            elif user.is_financier:
                return redirect('financier')
            elif user.is_demandeur:
                return redirect('demandeur')
            elif user.is_contact:
                return redirect('contact')
        else:
            messages.info(request, "Cet utilisateur n'existe pas")
    context = {'form': form}
    return render(request, 'users/login.html', context)


def dashboard(request):
    users = User.objects.all()
    total_user = users.count()

    providers = Fournisseur.objects.all()
    total_provider = providers.count()

    contacts = User.objects.all()
    total_contact = contacts.count()
    products = Produit.objects.all()
    total_product = products.count()
    stocks = Stock.objects.all()
    total_stock = stocks.count()
    demandes = Demande.objects.all()
    total_demande = demandes.count()
    achats = Achat.objects.all()
    total_achat = achats.count()
    ventes = Vente.objects.all()
    total_vente = ventes.count()

    clotures = Reponse.objects.filter(statut='CLOTUREE')
    total_cloture = clotures.count()

    valides = Reponse.objects.filter(statut='VALIDEE')
    total_valide = valides.count()

    encours = Reponse.objects.filter(statut='EN_COURS')
    total_encour = encours.count()

    attentes = Reponse.objects.filter(statut='EN_ATTENTE')
    total_attente = attentes.count()

    rejets = Reponse.objects.filter(statut='REJETEE')
    total_rejet = rejets.count()

    context = {
        'valides': valides, 'total_valide': total_valide,
        'encours': encours, 'total_encour': total_encour,
        'attentes': attentes, 'total_attente': total_attente,
        'clotures': clotures, 'total_cloture': total_cloture,
        'rejets': rejets, 'total_rejet': total_rejet,
        'providers': providers, 'total_provider': total_provider,
        'products': products,'total_product': total_product,
       'stocks': stocks,'total_stock': total_stock,
       'demande': demandes,'total_demande': total_demande,
       'ventes': ventes,'total_vente': total_vente,
       'achats': achats,'total_achat': total_achat,
        'users': users,'total_user': total_user,
        'contacts': contacts,'total_contact': total_contact,}
    return render(request, 'users/dashboard.html', context)


def dimg(request):
    products = Produit.objects.all().order_by('nom')
    achats = Achat.objects.all().order_by('-date_creation')[:5]
    ventes = Vente.objects.all().order_by('-date_creation')[:5]
    stocks = Stock.objects.all().order_by('-quantite')
    for stock in stocks:
        stock.update_quantity()

    providers = Fournisseur.objects.all().order_by('nom')
    contacts = User.objects.all().all().order_by('id')
    demandes = Demande.objects.all().order_by('-date_creation')
    reponses = Reponse.objects.all().order_by('-date_creation')

    context = {'providers': providers, 'products': products, 'contacts': contacts,
        'achats': achats, 'ventes': ventes, 'stocks': stocks,'demandes': demandes,
        'reponses': reponses,}
    return render(request, 'users/dimg.html',context)


def fournisseur(request):
    providers = Fournisseur.objects.all().order_by('nom')
    myFournisseurFilter = FournisseurFilter(request.GET, queryset=providers)
    providers = myFournisseurFilter.qs
    total_provider = providers.count()
    context = {'providers': providers, 'total_provider': total_provider,'myFournisseurFilter': myFournisseurFilter,}
    return render(request, 'provider/provider.html',context)


def producteur(request):
    achats = Achat.objects.all().order_by('-date_creation')
    ventes = Vente.objects.all().order_by('-date_creation')
    products = Produit.objects.all().order_by('nom')
    myProduitFilter = ProduitFilter(request.GET, queryset=products)
    products = myProduitFilter.qs
    total_product = products.count()
    context = {'achats': achats, 'ventes': ventes,
               'products': products, 'total_product': total_product,'myProduitFilter': myProduitFilter,}
    return render(request, 'product/product.html',context)


def acheteur(request):
    achats = Achat.objects.all().order_by('-date_creation')
    myAchatFilter = AchatFilter(request.GET, queryset=achats)
    achats = myAchatFilter.qs
    total_achat = achats.count()
    context = {
        'achats': achats, 'total_achat': total_achat, 'myAchatFilter': myAchatFilter,
        }
    return render(request, 'users/acheteur.html',context)


def livreur(request):
    ventes = Vente.objects.all().order_by('-date_creation')
    myVenteFilter = VenteFilter(request.GET, queryset=ventes)
    ventes = myVenteFilter.qs
    total_vente = ventes.count()
    context = {
        'ventes': ventes, 'myVenteFilter': myVenteFilter, 'total_vente': total_vente,
        }
    return render(request, 'users/livreur.html',context)

def financier(request):
    user = request.user
    demandes = Demande.objects.all().order_by('-date_creation')
    myDemandeFilter = DemandeFilter(request.GET, queryset=demandes)
    demandes = myDemandeFilter.qs
    total_demande = demandes.count()
    stocks = Stock.objects.all().order_by('-quantite')
    reponses = Reponse.objects.filter(destinataire=request.user).order_by('-date_creation')
    context = {
        'stocks': stocks, 'reponses': reponses,
        'demandes': demandes, 'myDemandeFilter': myDemandeFilter, 'total_demande': total_demande,
        }
    return render(request, 'users/financier.html',context)

def demandeur(request):
    user = request.user
    demandes = Demande.objects.filter(expediteur=user).order_by('-date_creation')
    myDemandeFilter = DemandeFilter(request.GET, queryset=demandes)
    demandes = myDemandeFilter.qs
    total_demande = demandes.count()
    context = {
        'demandes': demandes, 'myDemandeFilter': myDemandeFilter, 'total_demande': total_demande,
        }
    return render(request, 'users/demandeur.html',context)


def logoutUser(request):
    logout(request)
    return redirect('home')


def user_list(request):
    users = User.objects.all().order_by('id')
    context = {'users': users}
    return render(request, 'users/user_list.html', context)


def user_detail(request, pk):
    user = get_object_or_404(User, id=pk)
    #activite = user.activite_set.all()
    #context = {'user': user, 'activite': activite}
    return render(request, 'users/user_detail.html', context)


def user_steps(request):
    user = request.user
    etapes = User.objects.filter(assigned_to=user)
    return render(request, 'users/user_steps.html', {'etapes': etapes})


# --------   Rédiriger l'utilisateur vers sa page de procedure --------------------

def redirect_after_login(request):
    # Logique pour déterminer les étapes assignées à l'utilisateur
    user = request.user
    etapes = User.objects.filter(assigned_to=user)

    # Si des étapes sont trouvées, redirigez vers la page correspondante
    if etapes.exists():
        return redirect('user_steps')

    # Sinon, redirigez vers la page d'accueil ou une page par défaut
    return redirect('home')


# --------   -----------   # LES ETAPES ----- --------------------

"""


#@login_required(login_url="/login/")
def receive_box(request):
    user = request.user
    activites = Activite.objects.filter(destinataire=user).order_by('-date_creation')
    total_activite = activites.count()
    newactivities = Activite.objects.filter(lecture=False, destinataire=user).order_by('-date_creation')
    total_newactivitie = newactivities.count()
    reponses = Reponse.objects.filter(expediteur=user, traite=True).order_by('-date_creation')
    total_reponse = reponses.count()
    brouillons = Reponse.objects.filter(expediteur=user, traite=False).order_by('-date_creation')
    total_brouillon = brouillons.count()
    context = {
        'activites': activites, 'total_activite': total_activite,
        'newactivities': newactivities, 'total_newactivitie': total_newactivitie,
        'reponses': reponses, 'total_reponse': total_reponse,
        'brouillons': brouillons, 'total_brouillon': total_brouillon,
        }
    return render(request, 'users/receive_box.html', context)


#@login_required(login_url="/login/")
def send_box_demande(request):
    user = request.user
    activites = Activite.objects.filter(destinataire=user).order_by('-date_creation')
    total_activite = activites.count()
    newactivities = Activite.objects.filter(lecture=False, destinataire=user).order_by('-date_creation')
    total_newactivitie = newactivities.count()
    reponses = Reponse.objects.filter(expediteur=user, traite=True).order_by('-date_creation')
    total_reponse = reponses.count()
    brouillons = Reponse.objects.filter(expediteur=user, traite=False).order_by('-date_creation')
    total_brouillon = brouillons.count()
    context = {
        'activites': activites, 'total_activite': total_activite,
        'newactivities': newactivities, 'total_newactivitie': total_newactivitie,
        'reponses': reponses, 'total_reponse': total_reponse,
        'brouillons': brouillons, 'total_brouillon': total_brouillon,
        }
    return render(request, 'users/send_box.html', context)


# --------------------------------------


"""