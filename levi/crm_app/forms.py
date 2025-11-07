from django import forms
from .models import Contact, Vente

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['nom', 'prenom', 'email', 'telephone', 'entreprise']

class VenteForm(forms.ModelForm):
    class Meta:
        model = Vente
        fields = ['contact', 'produit', 'montant', 'date_vente', 'statut']
        widgets = {
            'date_vente': forms.DateInput(attrs={'type': 'date'}),
        }