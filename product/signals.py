
from django.db.models.signals import post_save
from dimg_cnt.product.models import Vente
from django.dispatch import receiver

"""@receiver(pre_save, sender=Vente)
def pre_save_create_code(sender, instance, **kwargs):
    self.prix_total = self.produit.prix_achat * self.quantite
    if instance.ref_vente == "":
        instance.ref_vente = str(uuid.uuid4()).replace('-', '').upper()[:10]
        instance.save()
        
    obj = Vente.objects.get(contact=instance.vente.contact)
    obj.active=True
    obj.save()
"""

@receiver(post_save, sender=Contact)
def post_save_create_code(sender, instance,created, **kwargs):
    self.prix_total = self.produit.prix_achat * self.quantite
    if instance.ref_vente == "":
        instance.ref_vente = str(uuid.uuid4()).replace('-', '').upper()[:10]
        instance.save()

    obj = Vente.objects.get(contact=instance.vente.contact)
    obj.active = True
    obj.save()