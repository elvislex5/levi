from django.test import TestCase
from django.urls import reverse
from .models import Contact, Vente
from datetime import date

class ContactModelTest(TestCase):
    def setUp(self):
        self.contact = Contact.objects.create(
            nom='Dupont',
            prenom='Jean',
            email='jean.dupont@example.com',
            telephone='0123456789',
            entreprise='Test Corp'
        )

    def test_contact_creation(self):
        self.assertEqual(self.contact.nom, 'Dupont')
        self.assertEqual(self.contact.prenom, 'Jean')
        self.assertEqual(str(self.contact), 'Jean Dupont')

    def test_contact_email_can_be_blank(self):
        contact = Contact.objects.create(nom='Test', prenom='User')
        self.assertIsNone(contact.email)

class VenteModelTest(TestCase):
    def setUp(self):
        self.contact = Contact.objects.create(
            nom='Dupont',
            prenom='Jean',
            email='jean@example.com'
        )
        self.vente = Vente.objects.create(
            contact=self.contact,
            produit='Produit Test',
            montant=1000.00,
            date_vente=date.today(),
            statut='en cours'
        )

    def test_vente_creation(self):
        self.assertEqual(self.vente.produit, 'Produit Test')
        self.assertEqual(self.vente.montant, 1000.00)
        self.assertEqual(self.vente.statut, 'en cours')

    def test_vente_contact_relationship(self):
        self.assertEqual(self.vente.contact, self.contact)
        self.assertEqual(self.contact.vente_set.count(), 1)

    def test_vente_deletion_with_contact(self):
        contact_id = self.contact.pk
        self.contact.delete()
        self.assertFalse(Vente.objects.filter(contact_id=contact_id).exists())

class ContactViewsTest(TestCase):
    def setUp(self):
        self.contact = Contact.objects.create(
            nom='Dupont',
            prenom='Jean',
            email='jean@example.com',
            telephone='0123456789'
        )

    def test_contact_list_view(self):
        response = self.client.get(reverse('contact_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jean Dupont')

    def test_contact_detail_view(self):
        response = self.client.get(reverse('contact_detail', args=[self.contact.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jean')
        self.assertContains(response, 'Dupont')

    def test_add_contact_view_get(self):
        response = self.client.get(reverse('add_contact'))
        self.assertEqual(response.status_code, 200)

    def test_add_contact_view_post(self):
        data = {
            'nom': 'Martin',
            'prenom': 'Pierre',
            'email': 'pierre@example.com',
            'telephone': '0987654321',
            'entreprise': 'New Corp'
        }
        response = self.client.post(reverse('add_contact'), data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Contact.objects.filter(nom='Martin').exists())

    def test_edit_contact_view(self):
        data = {
            'nom': 'Dupont',
            'prenom': 'Jean-Claude',
            'email': 'jc@example.com',
            'telephone': '0123456789',
            'entreprise': 'Updated Corp'
        }
        response = self.client.post(reverse('edit_contact', args=[self.contact.pk]), data)
        self.assertEqual(response.status_code, 302)
        self.contact.refresh_from_db()
        self.assertEqual(self.contact.prenom, 'Jean-Claude')

    def test_delete_contact_view(self):
        response = self.client.post(reverse('delete_contact', args=[self.contact.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Contact.objects.filter(pk=self.contact.pk).exists())

class VenteViewsTest(TestCase):
    def setUp(self):
        self.contact = Contact.objects.create(
            nom='Dupont',
            prenom='Jean',
            email='jean@example.com'
        )
        self.vente = Vente.objects.create(
            contact=self.contact,
            produit='Produit Test',
            montant=1000.00,
            date_vente=date.today(),
            statut='en cours'
        )

    def test_vente_list_view(self):
        response = self.client.get(reverse('vente_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Produit Test')

    def test_add_vente_view_post(self):
        data = {
            'contact': self.contact.pk,
            'produit': 'Nouveau Produit',
            'montant': '2000.00',
            'date_vente': date.today().strftime('%Y-%m-%d'),
            'statut': 'gagné'
        }
        response = self.client.post(reverse('add_vente'), data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Vente.objects.filter(produit='Nouveau Produit').exists())
