from django.shortcuts import render, get_object_or_404, redirect
from product.filters import AchatFilter
from provider.filters import FournisseurFilter
from provider.forms import FournisseurForm
from provider.models import Fournisseur


# ------------- Fournisseur -------------------

def addProvider(request):
    if request.method == "POST":
        form = FournisseurForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('provider')
    else:
        form = FournisseurForm()
    return render(request, 'provider/add_provider.html', {'form': form})



def provider(request):
    providers = Fournisseur.objects.all().order_by('nom')[:4]
    myFournisseurFilter = FournisseurFilter(request.GET, queryset=providers)
    providers = myFournisseurFilter.qs
    total_provider = providers.count()
    context = {'providers': providers,'myFournisseurFilter': myFournisseurFilter, 'total_provider': total_provider,}
    return render(request, 'provider/provider.html', context)


def listProvider(request):
    providers = Fournisseur.objects.all().order_by('nom')
    myFournisseurFilter = FournisseurFilter(request.GET, queryset=providers)
    providers = myFournisseurFilter.qs
    total_provider = providers.count()
    context = {'providers': providers,'myFournisseurFilter': myFournisseurFilter, 'total_provider': total_provider,}
    return render(request, 'provider/list_provider.html', context)


def detailProvider(request, pk):
    provider = get_object_or_404(Fournisseur, id=pk)
    achat = provider.achat_set.all()
    myAchatFilter = AchatFilter(request.GET, queryset=achat)
    achat = myAchatFilter.qs
    total_achat = achat.count()
    context = {
        'provider': provider, 'achat': achat, 'total_achat': total_achat,
        'myAchatFilter': myAchatFilter,
        }
    return render(request, 'provider/detail_provider.html', context)


def updateProvider(request, pk):
    provider = Fournisseur.objects.get(id=pk)
    form = FournisseurForm(instance=provider)
    if request.method == 'POST':
        form = FournisseurForm(request.POST, instance=provider)
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {'form': form}
    return render(request, 'provider/update_provider.html', context)


def deleteProvider(request, pk):
    provider = Fournisseur.objects.get(id=pk)
    if request.method == 'POST':
        provider.delete()
        return redirect('home')
    context = {'provider': provider}
    return render(request, 'provider/delete_provider.html', context)

