import django_filters
from .models import Demande, Reponse
from users.models import User


class ContactFilter(django_filters.FilterSet):
    class Meta:
        model = User
        fields = ['service', 'telephone']


class DemandeFilter(django_filters.FilterSet):
    class Meta:
        model = Demande
        fields = ['id','expediteur']


class ReponseFilter(django_filters.FilterSet):
    class Meta:
        model = Reponse
        fields = ['destinataire', 'statut']
