from django.shortcuts import render, get_object_or_404, redirect
from .filters import VenteFilter, AchatFilter, ProduitFilter, StockFilter
from product.forms import ProduitForm, AchatForm, VenteForm
from .models import Produit, Achat, Vente, Stock


# Create your views here.


def dashboard(request):
    products = Produit.product.all()
    total_product = products.count()
    stocks = Stock.objects.all()
    total_stock = stocks.count()
    demandes = Demande.demande.all()
    total_demande = demandes.count()
    achats = Achat.objects.all()
    total_achat = achats.count()
    ventes = Vente.objects.all()
    total_vente = ventes.count()
    context = {'products': products,'total_product': total_product,
               'stocks': stocks,'total_stock': total_stock,
               'demande': demandes,'total_demande': total_demande,
               'ventes': ventes,'total_vente': total_vente,
               'achats': achats,'total_achat': total_achat,}
    return render(request, 'product/dashboard.html', context)


# -----------------          Page d'accueil           ---------------------

#@login_required(login_url="/login/")
"""def home1(request):
    produits = Produit.product.all()
    stocks = Stock.objects.all().order_by('-date_creation')[:4]
    for stock in stocks:
        stock.update_quantity()
    return render(request, 'product/home1.html', {'stocks': stocks, 'produits': produits})
"""

def product(request):
    products = Produit.objects.all().order_by('-date_creation')
    achats = Achat.objects.all().order_by('-date_creation')
    ventes = Vente.objects.all().order_by('-date_creation')
    context = {'products': products, 'achats': achats, 'ventes': ventes, }
    return render(request, 'product/product.html', context)


def listAchat(request):
    achats = Achat.objects.all().order_by('-date_creation')
    myAchatFilter = AchatFilter(request.GET, queryset=achats)
    achats = myAchatFilter.qs
    total_achat = achats.count()
    context = {'achats': achats, 'total_achat': total_achat, 'myAchatFilter': myAchatFilter,}
    return render(request, 'stock/list_achat.html', context)


def listVente(request):
    ventes = Vente.objects.all().order_by('-date_creation')
    myVenteFilter = VenteFilter(request.GET, queryset=ventes)
    ventes = myVenteFilter.qs
    total_vente = ventes.count()
    context = {'ventes': ventes, 'total_vente': total_vente,'myVenteFilter': myVenteFilter,}
    return render(request, 'stock/list_vente.html', context)


def listStock(request):
    stocks = Stock.objects.all().order_by('date_creation')
    myStockFilter = StockFilter(request.GET, queryset=stocks)
    stocks = myStockFilter.qs
    for stock in stocks:
        stock.update_quantity()
    context = {'stocks': stocks, 'myStockFilter': myStockFilter,}
    return render(request, 'stock/list_stock.html', context)


# ----------------------------------------------------------------------
def addAchat(request):
    form = AchatForm()
    if request.method == "POST":
        form = AchatForm(request.POST, request.FILES)
        if form.is_valid():
            produit = form.cleaned_data['produit']
            quantite = form.cleaned_data['quantite']
            form.save()
            stock, created = Stock.objects.get_or_create(
                produit=produit,
                quantite=quantite
                )
            return redirect('listAchat')
        context = {'form': form,'stock': stock}
    return render(request, 'stock/add_achat.html', {'form': form})


def addVente(request):
    form = VenteForm()
    if request.method == "POST":
        form = VenteForm(request.POST, request.FILES)
        if form.is_valid():
            produit = form.cleaned_data['produit']
            quantite = form.cleaned_data['quantite']
            form.save()
            stock, created = Stock.objects.get_or_create(
                produit=produit,
                quantite=quantite
                )
            return redirect('listVente')
        context = {'form': form,'stock': stock}
    return render(request, 'stock/add_vente.html', {'form': form})

# ----------------Produits------------------------

def addProduct(request):
    if request.method == "POST":
        form = ProduitForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('listProduct')
    else:
        form = ProduitForm()
    return render(request, 'product/add_product.html', {'form': form})


def listProduct(request):
    products = Produit.objects.all().order_by('-date_creation')
    myProduitFilter = ProduitFilter(request.GET, queryset=products)
    products = myProduitFilter.qs
    total_product = products.count()
    context = {'products': products, 'myProduitFilter': myProduitFilter, 'total_product': total_product }
    return render(request, 'product/list_product.html', context)


def detailProduct(request, pk):
    product = get_object_or_404(Produit, id=pk)
    achat = product.achat_set.all()
    myAchatFilter = AchatFilter(request.GET, queryset=achat)
    achat = myAchatFilter.qs
    total_achat = achat.count()
    context = {
        'product': product, 'achat': achat, 'total_achat': total_achat,
        'myAchatFilter': myAchatFilter,
        }
    return render(request, 'product/detail_product.html', context)


def detailAchat(request, pk):
    product = get_object_or_404(Achat, id=pk)
    context = { 'product': product,}
    return render(request, 'stock/detail_achat.html', context)


def detailVente(request, pk):
    product = get_object_or_404(Vente, id=pk)
    context = { 'product': product, }
    return render(request, 'stock/detail_vente.html', context)


def updateProduct(request, pk):
    product = Produit.objects.get(id=pk)
    form = ProduitForm(instance=product)
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('dimg')
    context = {'form': form}
    return render(request, 'product/update_product.html', context)


def deleteProduct(request, pk):
    product = Produit.objects.get(id=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('dimg')
    context = {'product': product}
    return render(request, 'product/delete_product.html', context)

#---------------------------------------------------------------------------

def user_steps(request):
    user = request.user
    etapes = Etape.objects.filter(assigned_to=user)
    return render(request, 'users/user_steps.html', {'etapes': etapes})


# --------   Rédiriger l'utilisateur vers sa page de procedure --------------------

def redirect_after_login(request):
    # Logique pour déterminer les étapes assignées à l'utilisateur
    user = request.user
    etapes = Etape.objects.filter(assigned_to=user)

    # Si des étapes sont trouvées, redirigez vers la page correspondante
    if etapes.exists():
        return redirect('user_steps')

    # Sinon, redirigez vers la page d'accueil ou une page par défaut
    return redirect('home')


# --------   -----------   # LES ETAPES ----- --------------------

def step_add(request, pk):
    activite = get_object_or_404(Activite, id=pk)
    if request.method == "POST":
        form = EtapeForm(request.POST, request.FILES)
        if form.is_valid():
            etape = form.save(commit=False)
            etape.activite = activite
            etape.save()
            return redirect('work_detail', activite.id)
    else:
        form = EtapeForm()
    return render(request, 'demande/step_add.html', {'form': form})


def step_list(request):
    etapes = Etape.objects.all().order_by('-date_creation')
    context = {'etapes': etapes}
    return render(request, 'procedures/step_list.html', context)


def step_detail(request, pk):
    etape = get_object_or_404(Etape, id=pk)
    context = {'etape': etape}
    return render(request, 'procedures/step_detail.html', context)


# from notifications.signals import notify

def complete_step(request, pk):
    etape = get_object_or_404(Etape, pk=pk)
    etape.completed = True
    etape.date_completed = timezone.now()
    etape.save()
    return redirect('work_detail', pk=etape.activite.pk)
