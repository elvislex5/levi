from django.contrib import admin
from .models import Contact, Vente

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['prenom', 'nom', 'email', 'telephone', 'entreprise']
    search_fields = ['nom', 'prenom', 'email', 'entreprise']
    list_filter = ['entreprise']

@admin.register(Vente)
class VenteAdmin(admin.ModelAdmin):
    list_display = ['produit', 'contact', 'montant', 'date_vente', 'statut']
    search_fields = ['produit', 'contact__nom', 'contact__prenom']
    list_filter = ['statut', 'date_vente']
    date_hierarchy = 'date_vente'
