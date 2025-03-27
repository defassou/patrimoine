import django_filters
from .models import Produit, Vente, Achat, Stock


class VenteFilter(django_filters.FilterSet):
    class Meta:
        model = Vente
        fields = ['produit', 'contact']


class AchatFilter(django_filters.FilterSet):
    class Meta:
        model = Achat
        fields = ['ref_achat', 'produit', 'fournisseur']



class StockFilter(django_filters.FilterSet):
    class Meta:
        model = Stock
        fields = ['produit', 'quantite']


class ProduitFilter(django_filters.FilterSet):
    class Meta:
        model = Produit
        fields = ['nom','available']