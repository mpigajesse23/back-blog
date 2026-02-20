# 🚀 Guide de Démarrage Rapide - Backend ACT Blog

## ⚡ Installation en 5 Minutes

### Étape 1: Préparer le Projet
```bash
cd D:\Africa-Centred-Technology-ACT-\back-blog

# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
.\venv\Scripts\activate
```

### Étape 2: Installer Wagtail et Créer le Projet
```bash
# Installer Wagtail
pip install wagtail

# Créer le projet Wagtail (dans le dossier actuel)
wagtail start actblog .

# Installer les dépendances supplémentaires
pip install djangorestframework django-cors-headers cloudinary python-dotenv django-filter psycopg2-binary gunicorn whitenoise
```

### Étape 3: Créer requirements.txt
```bash
pip freeze > requirements.txt
```

### Étape 4: Copier les Fichiers de Documentation
```bash
# Depuis le projet frontend, copier ces fichiers vers back-blog/docs/
# - wagtail.md
# - API_CONVENTIONS.md
# - WAGTAIL_MODELS.md
# - BACKEND_SETUP.md

# Créer le dossier docs
mkdir docs
```

### Étape 5: Configurer .env
Créer le fichier `.env` à la racine de `back-blog`:

```env
SECRET_KEY=django-insecure-change-this-in-production-123456789
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,.a-ct.ma

CLOUDINARY_CLOUD_NAME=dbxlgjplu
CLOUDINARY_API_KEY=962446733367741
CLOUDINARY_API_SECRET=JQ2FWhwZGS9zb_DW02j-Q5Dgobc

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:3001,https://www.a-ct.ma

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
DEFAULT_FROM_EMAIL=hello@reallygreatsite.com
```

### Étape 6: Créer l'App Blog
```bash
python manage.py startapp blog
```

### Étape 7: Configurer les Settings
Modifier `actblog/settings/base.py`:

```python
# Ajouter en haut du fichier
import os
from dotenv import load_dotenv
import cloudinary

load_dotenv()

# Dans INSTALLED_APPS, ajouter:
INSTALLED_APPS = [
    'blog',  # <-- AJOUTER ICI
    
    'wagtail.contrib.forms',
    # ... reste des apps Wagtail
    
    'rest_framework',      # <-- AJOUTER
    'corsheaders',         # <-- AJOUTER
    'cloudinary',          # <-- AJOUTER
]

# Dans MIDDLEWARE, ajouter après SessionMiddleware:
MIDDLEWARE = [
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # <-- AJOUTER ICI
    # ... reste du middleware
]

# À la fin du fichier, ajouter:

# CORS Settings
CORS_ALLOWED_ORIGINS = os.getenv(
    'CORS_ALLOWED_ORIGINS',
    'http://localhost:3000'
).split(',')

# REST Framework
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}

# Cloudinary
cloudinary.config(
    cloud_name=os.getenv('CLOUDINARY_CLOUD_NAME', 'dbxlgjplu'),
    api_key=os.getenv('CLOUDINARY_API_KEY'),
    api_secret=os.getenv('CLOUDINARY_API_SECRET'),
    secure=True
)
```

### Étape 8: Créer les Modèles
Copier le contenu de `WAGTAIL_MODELS.md` dans `blog/models.py`

### Étape 9: Créer les Serializers et APIs
Créer `blog/serializers.py` et `blog/api.py` (voir BACKEND_SETUP.md)

### Étape 10: Configurer les URLs
Modifier `actblog/urls.py`:

```python
from django.conf import settings
from django.urls import path, include, re_path
from django.contrib import admin

from wagtail.admin import urls as wagtailadmin_urls
from wagtail import urls as wagtail_urls
from wagtail.documents import urls as wagtaildocs_urls

from blog.api import api_router

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('admin/', include(wagtailadmin_urls)),
    path('documents/', include(wagtaildocs_urls)),
    
    # API endpoints
    path('api/v1/', include(api_router.urls)),
    
    # Wagtail pages
    re_path(r'', include(wagtail_urls)),
]
```

### Étape 11: Créer les Commandes de Gestion
Créer `blog/management/commands/create_default_categories.py`
Créer `blog/management/commands/import_authors.py`

(Voir WAGTAIL_MODELS.md pour le code complet)

### Étape 12: Lancer les Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Étape 13: Créer le Superuser
```bash
python manage.py createsuperuser
# Username: admin
# Email: hello@reallygreatsite.com
# Password: [votre mot de passe]
```

### Étape 14: Initialiser les Données
```bash
# Créer les catégories par défaut
python manage.py create_default_categories

# Importer les auteurs fondateurs
python manage.py import_authors
```

### Étape 15: Lancer le Serveur
```bash
python manage.py runserver
```

## ✅ Vérifications

### 1. Admin Wagtail
Ouvrir: http://localhost:8000/admin/
- Se connecter avec le superuser
- Vérifier que les catégories sont créées
- Vérifier que les auteurs sont importés

### 2. API REST
Tester les endpoints:

```bash
# Liste des articles
http://localhost:8000/api/v1/blog/posts/

# Catégories
http://localhost:8000/api/v1/blog/categories/

# Auteurs
http://localhost:8000/api/v1/blog/authors/

# Tags
http://localhost:8000/api/v1/blog/tags/
```

### 3. Créer un Premier Article
1. Aller sur http://localhost:8000/admin/
2. Pages → Ajouter une page enfant
3. Choisir "Blog Post Page"
4. Remplir les informations:
   - Titre: "Bienvenue sur le blog ACT"
   - Extrait: "Notre premier article..."
   - Auteur: SOHIAB BAROUD
   - Catégorie: Innovation
   - Ajouter une image depuis Cloudinary
5. Publier

## 🎯 Prochaines Étapes

### Backend
- [ ] Créer plus d'articles de blog
- [ ] Configurer les images Cloudinary
- [ ] Tester l'intégration YouTube
- [ ] Configurer l'email pour la newsletter

### Frontend
- [ ] Mettre à jour les URLs API dans le frontend
- [ ] Tester la connexion Frontend ↔ Backend
- [ ] Remplacer les données mock par les vraies APIs
- [ ] Implémenter la pagination

### Déploiement
- [ ] Choisir la plateforme (Railway, Heroku, DigitalOcean)
- [ ] Configurer PostgreSQL
- [ ] Configurer les variables d'environnement
- [ ] Déployer le backend
- [ ] Tester en production

## 📋 Checklist Complète

```
✅ Environnement virtuel créé
✅ Wagtail installé
✅ Projet créé
✅ App blog créée
✅ Settings configurés
✅ Modèles créés
✅ APIs créées
✅ URLs configurées
✅ Migrations appliquées
✅ Superuser créé
✅ Catégories importées
✅ Auteurs importés
✅ Serveur démarré
✅ Admin accessible
✅ APIs testées
```

## 🆘 Problèmes Courants

### Erreur: Module 'cloudinary' not found
```bash
pip install cloudinary
```

### Erreur: CORS headers
Vérifier que `corsheaders` est dans INSTALLED_APPS et MIDDLEWARE

### Erreur: No module named 'rest_framework'
```bash
pip install djangorestframework
```

### Images ne s'affichent pas
Vérifier les credentials Cloudinary dans .env

## 📞 Support

**Équipe ACT:**
- Email: hello@reallygreatsite.com
- Téléphone: +123-456-7890
- Site: www.a-ct.ma

---

**Créé le:** 17 février 2026  
**Version:** 1.0.0
