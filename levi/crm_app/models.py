from django.db import models

class Contact(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    entreprise = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Vente(models.Model):
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE)
    produit = models.CharField(max_length=200)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_vente = models.DateField()
    statut = models.CharField(
        max_length=50,
        choices=[
            ('en cours', 'En cours'),
            ('gagné', 'Gagné'),
            ('perdu', 'Perdu'),
        ],
        default='en cours'
    )

    def __str__(self):
        return f"Vente de {self.produit} pour {self.contact}"