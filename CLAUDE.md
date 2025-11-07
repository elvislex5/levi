# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Django-based CRM (Customer Relationship Management) application named "Levi". The project is a basic CRM system for managing contacts and sales (ventes), with French language UI elements.

## Project Structure

```
levi/                      # Main Django project directory
├── levi/                  # Project configuration
│   ├── settings.py       # Django settings
│   ├── urls.py           # Root URL configuration
│   ├── wsgi.py           # WSGI config
│   └── asgi.py           # ASGI config
├── crm_app/              # Main CRM application
│   ├── models.py         # Contact and Vente models
│   ├── views.py          # View functions
│   ├── urls.py           # App-specific URLs
│   ├── forms.py          # Django ModelForms
│   ├── templates/        # HTML templates
│   │   └── crm_app/      # App-namespaced templates
│   └── migrations/       # Database migrations
├── manage.py             # Django management script
└── db.sqlite3            # SQLite database
```

## Core Models

The application has two main models in `crm_app/models.py`:

1. **Contact**: Stores contact information (nom, prenom, email, telephone, entreprise)
2. **Vente**: Sales records linked to contacts with ForeignKey relationship
   - Fields: contact, produit, montant, date_vente, statut
   - Status choices: 'en cours', 'gagné', 'perdu'

## Common Development Commands

All commands should be run from the `/teamspace/studios/this_studio/levi` directory.

### Running the Development Server
```bash
cd /teamspace/studios/this_studio/levi
python manage.py runserver 0.0.0.0:8000
```

### Database Operations
```bash
# Create new migrations after model changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Create a superuser for admin access
python manage.py createsuperuser

# Open Django shell for testing
python manage.py shell

# Access database shell
python manage.py dbshell
```

### Testing
```bash
# Run all tests
python manage.py test

# Run tests for specific app
python manage.py test crm_app

# Run specific test case
python manage.py test crm_app.tests.TestCaseName
```

### Other Useful Commands
```bash
# Check for project issues
python manage.py check

# Show current migrations status
python manage.py showmigrations

# Dump data to JSON
python manage.py dumpdata crm_app > backup.json

# Load data from JSON
python manage.py loaddata backup.json
```

## URL Routing

- Root admin: `/admin/`
- CRM app base: `/crm/`

### Contact URLs
  - Contact list: `/crm/` → `contact_list` view
  - Add contact: `/crm/contact/add/` → `add_contact` view
  - Contact detail: `/crm/contact/<pk>/` → `contact_detail` view (shows contact info and related sales)
  - Edit contact: `/crm/contact/<pk>/edit/` → `edit_contact` view
  - Delete contact: `/crm/contact/<pk>/delete/` → `delete_contact` view

### Vente (Sales) URLs
  - Vente list: `/crm/ventes/` → `vente_list` view
  - Add vente: `/crm/vente/add/` → `add_vente` view (supports `?contact=<id>` query param for pre-selection)
  - Edit vente: `/crm/vente/<pk>/edit/` → `edit_vente` view
  - Delete vente: `/crm/vente/<pk>/delete/` → `delete_vente` view

## Configuration Notes

- **Database**: SQLite (`db.sqlite3`) - suitable for development only
- **Debug Mode**: Currently enabled (`DEBUG = True`)
- **Allowed Hosts**: Set to `['*']` for development
- **CSRF Trusted Origins**: Configured for Lightning AI cloud environment
- **Secret Key**: Using development key (should be changed for production)
- **Language**: UI elements are in French

## Development Workflow

1. When modifying models, always create and run migrations
2. Templates follow Django's app-namespaced pattern in `crm_app/templates/crm_app/`
3. Forms use Django's ModelForm for automatic form generation from models
4. Views currently use function-based views (could be refactored to class-based views)
5. The project uses Django 5.2.8

## Architecture Notes

- The project follows standard Django app structure
- Implements complete CRUD operations for both Contacts and Ventes (Sales)
- Admin interface is configured with both Contact and Vente models registered (see `crm_app/admin.py:4-15`)
  - Contact admin includes search by name/email/company and filtering by company
  - Vente admin includes search, status filtering, and date hierarchy
- All views use function-based views with standard patterns:
  - List views use `Model.objects.all()` with optional `select_related()` for optimization
  - Detail/edit/delete views use `get_object_or_404()` for safety
  - Forms use POST/redirect/GET pattern to prevent duplicate submissions
- Templates are organized in `crm_app/templates/crm_app/` following Django app-namespaced pattern
  - Base template exists at `base.html` for inheritance
  - All templates are functional but minimal without CSS framework
- Key relationships:
  - Vente has ForeignKey to Contact with `on_delete=CASCADE` (deleting contact deletes all related sales)
  - Contact detail view uses reverse relation `contact.vente_set.all()` to display related sales
  - Vente list view uses `select_related('contact')` to optimize database queries
