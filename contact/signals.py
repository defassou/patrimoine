"""
import uuid

from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from users.models import User
from contact.models import Contact


@receiver(post_save, sender=User)
def post_save_create_contact(sender, instance, created, **kwargs):
    print('sender:', sender)
    print('instance:', instance)
    print('created:', created)
    if created:
        Contact.objects.create(user=instance)
        #obj.actif = True
        #obj.save()

"""