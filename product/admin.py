from django.contrib import admin
from .models import Produit, Achat, Vente, Stock


# Register your models here.
admin.site.register(Produit)

admin.site.register(Achat)
admin.site.register(Vente)

admin.site.register(Stock)
