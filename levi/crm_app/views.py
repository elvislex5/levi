from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.db.models import Sum, Count, Q
from django.utils import timezone
from datetime import timedelta
from .models import Contact, Vente
from .forms import ContactForm, VenteForm

def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, 'crm_app/contact_list.html', {'contacts': contacts})

def add_contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'crm_app/add_contact.html', {'form': form})

def contact_detail(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    ventes = contact.vente_set.all()
    return render(request, 'crm_app/contact_detail.html', {'contact': contact, 'ventes': ventes})

def edit_contact(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect('contact_detail', pk=pk)
    else:
        form = ContactForm(instance=contact)
    return render(request, 'crm_app/edit_contact.html', {'form': form, 'contact': contact})

def delete_contact(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        contact.delete()
        return redirect('contact_list')
    return render(request, 'crm_app/delete_contact.html', {'contact': contact})

def vente_list(request):
    ventes = Vente.objects.all().select_related('contact')
    return render(request, 'crm_app/vente_list.html', {'ventes': ventes})

def add_vente(request):
    contact_id = request.GET.get('contact')
    initial = {}
    if contact_id:
        initial['contact'] = contact_id

    if request.method == 'POST':
        form = VenteForm(request.POST)
        if form.is_valid():
            vente = form.save()
            return redirect('contact_detail', pk=vente.contact.pk)
    else:
        form = VenteForm(initial=initial)
    return render(request, 'crm_app/add_vente.html', {'form': form})

def edit_vente(request, pk):
    vente = get_object_or_404(Vente, pk=pk)
    if request.method == 'POST':
        form = VenteForm(request.POST, instance=vente)
        if form.is_valid():
            form.save()
            return redirect('contact_detail', pk=vente.contact.pk)
    else:
        form = VenteForm(instance=vente)
    return render(request, 'crm_app/edit_vente.html', {'form': form, 'vente': vente})

def delete_vente(request, pk):
    vente = get_object_or_404(Vente, pk=pk)
    contact_pk = vente.contact.pk
    if request.method == 'POST':
        vente.delete()
        return redirect('contact_detail', pk=contact_pk)
    return render(request, 'crm_app/delete_vente.html', {'vente': vente})

def dashboard(request):
    # Statistiques générales
    total_contacts = Contact.objects.count()
    total_ventes = Vente.objects.count()

    # Statistiques de ventes
    ventes_stats = Vente.objects.aggregate(
        total_revenu=Sum('montant'),
        ventes_en_cours=Count('id', filter=Q(statut='en cours')),
        ventes_gagnees=Count('id', filter=Q(statut='gagné')),
        ventes_perdues=Count('id', filter=Q(statut='perdu'))
    )

    # Ventes récentes (dernières 5)
    ventes_recentes = Vente.objects.select_related('contact').order_by('-date_vente')[:5]

    # Contacts récents (derniers 5)
    contacts_recents = Contact.objects.order_by('-id')[:5]

    # Données pour les graphiques
    # Ventes par mois (6 derniers mois)
    today = timezone.now().date()
    six_months_ago = today - timedelta(days=180)
    ventes_par_mois = []
    mois_labels = []

    for i in range(6):
        month_start = today - timedelta(days=30*i)
        month_end = today - timedelta(days=30*(i-1)) if i > 0 else today

        ventes_count = Vente.objects.filter(
            date_vente__gte=month_start,
            date_vente__lte=month_end
        ).count()

        ventes_par_mois.insert(0, ventes_count)
        mois_labels.insert(0, month_start.strftime('%b'))

    # Statistiques par statut pour graphique
    statut_data = [
        ventes_stats['ventes_en_cours'],
        ventes_stats['ventes_gagnees'],
        ventes_stats['ventes_perdues']
    ]

    context = {
        'total_contacts': total_contacts,
        'total_ventes': total_ventes,
        'total_revenu': ventes_stats['total_revenu'] or 0,
        'ventes_en_cours': ventes_stats['ventes_en_cours'],
        'ventes_gagnees': ventes_stats['ventes_gagnees'],
        'ventes_perdues': ventes_stats['ventes_perdues'],
        'ventes_recentes': ventes_recentes,
        'contacts_recents': contacts_recents,
        'ventes_par_mois': ventes_par_mois,
        'mois_labels': mois_labels,
        'statut_data': statut_data,
    }

    return render(request, 'crm_app/dashboard.html', context)

def search(request):
    query = request.GET.get('q', '')
    contacts = []
    ventes = []

    if query:
        # Recherche dans les contacts
        contacts = Contact.objects.filter(
            Q(nom__icontains=query) |
            Q(prenom__icontains=query) |
            Q(email__icontains=query) |
            Q(entreprise__icontains=query) |
            Q(telephone__icontains=query)
        )

        # Recherche dans les ventes
        ventes = Vente.objects.filter(
            Q(produit__icontains=query) |
            Q(contact__nom__icontains=query) |
            Q(contact__prenom__icontains=query)
        ).select_related('contact')

    context = {
        'query': query,
        'contacts': contacts,
        'ventes': ventes,
    }

    return render(request, 'crm_app/search_results.html', context)