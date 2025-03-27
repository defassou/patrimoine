
from django.db.models.signals import post_save
from dimg_cnt.provider.models import Fournisseur
from django.dispatch import receiver
from dimg_cnt.users.models import User

@receiver(post_save, sender=User)
def post_save_provider(sender, instance, created, **kwargs):
    print('sender: ', sender)
    print('instance: ', instance)
    print('created: ', created)
    if created:
        Fournisseur.objects.create(user=instance)