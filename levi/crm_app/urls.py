from django.urls import path
from . import views

urlpatterns = [
    # Dashboard et recherche
    path('dashboard/', views.dashboard, name='dashboard'),
    path('search/', views.search, name='search'),

    # URLs pour les contacts
    path('', views.contact_list, name='contact_list'),
    path('contact/add/', views.add_contact, name='add_contact'),
    path('contact/<int:pk>/', views.contact_detail, name='contact_detail'),
    path('contact/<int:pk>/edit/', views.edit_contact, name='edit_contact'),
    path('contact/<int:pk>/delete/', views.delete_contact, name='delete_contact'),

    # URLs pour les ventes
    path('ventes/', views.vente_list, name='vente_list'),
    path('vente/add/', views.add_vente, name='add_vente'),
    path('vente/<int:pk>/edit/', views.edit_vente, name='edit_vente'),
    path('vente/<int:pk>/delete/', views.delete_vente, name='delete_vente'),
]