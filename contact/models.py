from django.db import models
from users.models import User

#from contact.models import Destinataire
"""
class Contact(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True)
    actif = models.BooleanField(default=False)

    def __str__(self):
        return str(self.user.service)
"""

class Demande(models.Model):
    date_creation = models.DateField(auto_now_add=True)
    expediteur = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    titre = models.CharField(max_length=150, null=True)
    fichier = models.FileField(upload_to='documents/', null=True, blank=True)  # Fichier joint (s'il existe)

    class Meta:
        verbose_name = 'Demande'

    def __str__(self):
        return f"{self.titre[:50]}"


# ----------------------------------------------------------------------------

class Reponse(models.Model):
    STATUTS = [
        ('EN_ATTENTE', 'En attente'),
        ('VALIDEE', 'Validée'),
        ('REJETEE', 'Rejetée'),
        ('EN_COURS', 'En cours de traitement'),
        ('CLOTUREE', 'Clôturée'),
        ]
    date_creation = models.DateField(auto_now_add=True)
    demande = models.OneToOneField(Demande, on_delete=models.SET_NULL, null=True)
    destinataire = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    statut = models.CharField(max_length=20, choices=STATUTS, default='EN_ATTENTE')
    observations = models.TextField(max_length=500)

    class Meta:
        verbose_name = 'Reponse'

    def __str__(self):
        return f"{self.date_creation} ({self.get_statut_display()})"