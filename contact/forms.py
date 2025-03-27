from django.forms import ModelForm
from .models import Demande, Reponse
from users.models import User

class ContactForm(ModelForm):
    class Meta:
        model = User
        fields = ['telephone','service']


class DemandeForm(ModelForm):
    class Meta:
        model = Demande
        fields = '__all__'


class ReponseForm(ModelForm):
    class Meta:
        model = Reponse
        fields = '__all__'