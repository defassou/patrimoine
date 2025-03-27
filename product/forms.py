from django.forms import ModelForm
from .models import Produit, Achat, Vente


class AchatForm(ModelForm):
    class Meta:
        model = Achat
        fields = '__all__'
        #exclude=['prix_total']


class VenteForm(ModelForm):
    class Meta:
        model = Vente
        fields = '__all__'
        #exclude = ['prix_total']


class ProduitForm(ModelForm):
    class Meta:
        model = Produit
        fields = '__all__'