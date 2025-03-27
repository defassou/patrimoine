from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.


class User(AbstractUser):
    service = models.CharField(max_length=200, null=True)
    telephone = models.CharField(max_length=20, null=True)

    is_dimg = models.BooleanField(default=False)
    is_fournisseur = models.BooleanField(default=False)
    is_producteur = models.BooleanField(default=False)
    is_acheteur = models.BooleanField(default=False)
    is_livreur = models.BooleanField(default=False)
    is_financier = models.BooleanField(default=False)
    is_demandeur = models.BooleanField(default=True)

    #is_contact = models.BooleanField(default=True)
    #activite = models.CharField()

    class Meta:
        verbose_name = 'Utilisateur'

    def __str__(self):
        return str(self.service)
