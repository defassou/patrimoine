import uuid
from django.db import models
from provider.models import Fournisseur
#from contact.models import Contact
from users.models import User


# Create your models here.

class Produit(models.Model):
    date_creation = models.DateField(auto_now_add=True)
    picture = models.ImageField(null=False)
    fournisseurs = models.ForeignKey(Fournisseur, on_delete=models.CASCADE, blank=True, null=True)
    nom = models.CharField('Nom', max_length=100, null=False)
    prix_achat = models.PositiveIntegerField(null=True)
    prix_vente = models.PositiveIntegerField(null=True, default=prix_achat)
    description = models.TextField('Description', max_length=500, null=False)
    available = models.BooleanField('Disponibilité', default=True, max_length=100)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"


class Achat(models.Model):
    date_creation = models.DateField(auto_now_add=True)
    ref_achat = models.CharField('Référence', max_length=25, blank=True)
    fournisseur = models.ForeignKey(Fournisseur, on_delete=models.CASCADE, null=True)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, null=True)
    quantite = models.PositiveIntegerField(null=False, default=1)
    prix_total = models.PositiveIntegerField()

    def __str__(self):
        return '%s' % self.produit.nom

    class Meta:
        verbose_name = "Entrée"
        verbose_name_plural = "Entrées"

    def save(self, *args, **kwargs):
        self.prix_total = self.produit.prix_achat * self.quantite
        if self.ref_achat == "":
            self.ref_achat = str(uuid.uuid4()).replace('-', '').upper()[:10]
        return super().save(*args, **kwargs)


class Vente(models.Model):
    date_creation = models.DateField(auto_now_add=True)
    ref_vente = models.CharField('Référence', max_length=25, blank=True)
    contact = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, null=True)
    quantite = models.PositiveIntegerField(null=True, default=1)
    prix_total = models.PositiveIntegerField(null=True)

    def __str__(self):
        return '%s' % self.produit

    class Meta:
        verbose_name = "Sortie"
        verbose_name_plural = "Sorties"

    def save(self, *args, **kwargs):
        self.prix_total = self.produit.prix_achat * self.quantite
        if self.ref_vente == "":
            self.ref_vente = str(uuid.uuid4()).replace('-', '').upper()[:10]
        return super().save(*args, **kwargs)


class Stock(models.Model):
    date_creation = models.DateField(auto_now_add=True)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, null=False)
    quantite = models.PositiveIntegerField(null=True, blank=True)
    #marge = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"Stock de {self.produit.nom}"

    def update_quantity(self):
        # Calculer la quantité restante en fonction des achats et des ventes
        achats = Achat.objects.filter(produit=self.produit)
        ventes = Vente.objects.filter(produit=self.produit)
        quantite_achetee = sum(achat.quantite for achat in achats)
        quantite_vendue = sum(vente.quantite for vente in ventes)
        self.quantite = quantite_achetee - quantite_vendue
        self.save()

    def get_quantity(self):
        return self.quantite