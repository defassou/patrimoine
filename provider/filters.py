import django_filters
from .models import Fournisseur



class FournisseurFilter(django_filters.FilterSet):
    class Meta:
        model = Fournisseur
        fields = ['nom', 'contact']
