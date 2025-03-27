from django.db import models
import datetime


# Create your models here.

"""class FournisseurManager(models.Manager):
    def get_queryset(self, *args, **kwargs):
        return super().get_queryset(*args, **kwargs)

"""
class Fournisseur(models.Model):

    #fournisseur = FournisseurManager()
    date_creation = models.DateField(auto_now_add=True)
    type_fournisseur = models.CharField(max_length=200,null=True)
    nom = models.CharField('Nom', max_length=200)
    adresse = models.CharField('Adresse', max_length=100)
    contact = models.CharField('Téléphone', max_length=14, null=True, unique=True)

    def __str__(self):
        return self.nom