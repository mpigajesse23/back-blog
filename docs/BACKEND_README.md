# ACT Blog Backend - Wagtail CMS

> Backend Django/Wagtail pour le blog d'Africa Centred Technology

## 📚 Documentation Complète

Ce projet contient le backend CMS pour le blog ACT. La documentation complète se trouve dans les fichiers suivants (à copier dans le projet `back-blog`):

- **[wagtail.md](./wagtail.md)** - Vue d'ensemble et architecture du projet
- **[API_CONVENTIONS.md](./API_CONVENTIONS.md)** - Documentation complète des APIs REST
- **[WAGTAIL_MODELS.md](./WAGTAIL_MODELS.md)** - Modèles Django/Wagtail détaillés
- **[BACKEND_SETUP.md](./BACKEND_SETUP.md)** - Guide de configuration complet

## 🚀 Démarrage Rapide

### 1. Prérequis
```bash
- Python 3.11+
- pip
- Git
```

### 2. Installation

```bash
# Cloner le repository (déjà fait)
cd D:\Africa-Centred-Technology-ACT-\back-blog

# Créer l'environnement virtuel
python -m venv venv
.\venv\Scripts\activate

# Installer Wagtail
pip install wagtail

# Créer le projet Wagtail
wagtail start actblog .

# Installer les autres dépendances
pip install djangorestframework django-cors-headers cloudinary python-dotenv django-filter
```

### 3. Configuration

Créer le fichier `.env`:
```env
SECRET_KEY=your-secret-key-change-me
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

CLOUDINARY_CLOUD_NAME=dbxlgjplu
CLOUDINARY_API_KEY=962446733367741
CLOUDINARY_API_SECRET=JQ2FWhwZGS9zb_DW02j-Q5Dgobc

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:3001
```

### 4. Base de données

```bash
# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superuser
python manage.py createsuperuser
```

### 5. Lancer le serveur

```bash
python manage.py runserver
```

Accéder à:
- **Frontend API:** http://localhost:8000/api/v1/blog/posts/
- **Admin Wagtail:** http://localhost:8000/admin/

## 🎯 Endpoints Principaux

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/api/v1/blog/posts/` | GET | Liste des articles |
| `/api/v1/blog/posts/{slug}/` | GET | Détail d'un article |
| `/api/v1/blog/categories/` | GET | Liste des catégories |
| `/api/v1/blog/tags/` | GET | Liste des tags |
| `/api/v1/blog/authors/` | GET | Liste des auteurs |
| `/api/v1/blog/newsletter/subscribe/` | POST | Inscription newsletter |

## 🔐 Informations de Connexion

**Cloudinary:**
- Cloud name: `dbxlgjplu`
- API Key: `962446733367741`
- Folder mode: Dynamic folders

**Contact:**
- Email: hello@reallygreatsite.com
- Téléphone: +123-456-7890
- Site: www.a-ct.ma

## 📦 Structure du Projet

```
back-blog/
├── actblog/              # Projet Django
│   ├── settings/
│   ├── urls.py
│   └── wsgi.py
├── blog/                 # App principale
│   ├── models.py        # Modèles Wagtail
│   ├── api.py           # ViewSets API
│   ├── serializers.py   # Serializers DRF
│   └── management/      # Commandes Django
├── .env                 # Variables d'environnement
├── requirements.txt     # Dépendances Python
└── manage.py
```

## 🛠️ Commandes Utiles

```bash
# Créer les catégories par défaut
python manage.py create_default_categories

# Importer les auteurs fondateurs
python manage.py import_authors

# Collecter les fichiers statiques
python manage.py collectstatic

# Créer un article de test
python manage.py shell
```

## 🎨 Catégories Disponibles

1. **IA** - Intelligence Artificielle (#F39C12)
2. **E-commerce** - Commerce électronique (#D35400)
3. **SIG** - Systèmes d'Information Géographique (#1B3022)
4. **Média** - Médias digitaux (#C0392B)
5. **FinTech** - Technologies financières (#27AE60)
6. **Innovation** - Innovations technologiques (#3498DB)
7. **Sécurité** - Cybersécurité (#E74C3C)
8. **Startups** - Écosystème startup (#9B59B6)
9. **Réalisations** - Projets réalisés (#16A085)

## 👥 Auteurs Fondateurs

1. **SOHIAB BAROUD** - Fondateur & CEO
2. **MPIGA-ODOUMBA JESSE** - Membre fondateur
3. **Aldrin, Bruno Junior DJOUROBI OMANDA** - Membre fondateur
4. **Elvis-Theo AKIEME OYONO** - Membre fondateur

## 📝 Prochaines Étapes

1. ✅ Copier les fichiers de documentation dans `back-blog/docs/`
2. ✅ Créer l'app `blog` avec les modèles
3. ✅ Configurer Cloudinary dans settings
4. ✅ Implémenter les APIs REST
5. ✅ Tester les endpoints
6. ✅ Créer des articles de test
7. ✅ Intégrer avec le frontend Next.js

## 🔗 Liens Utiles

- [Documentation Wagtail](https://docs.wagtail.org/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Cloudinary Django](https://cloudinary.com/documentation/django_integration)
- [Frontend Repository](https://github.com/mpigajesse23/Africa-Centred-Technology-ACT-)

---

**Projet:** Africa Centred Technology (ACT)  
**Date:** 17 février 2026  
**Version:** 1.0.0
