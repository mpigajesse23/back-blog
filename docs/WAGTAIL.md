# Documentation Backend Wagtail CMS - ACT Blog

## 📋 Vue d'ensemble du Projet

**Nom du projet:** back-blog  
**Framework:** Django + Wagtail CMS  
**Repository:** https://github.com/mpigajesse23/back-blog.git  
**Frontend:** Next.js (ce repository)  

### Architecture
```
Frontend (Next.js) ←→ API REST ←→ Backend (Wagtail CMS)
                                      ↓
                            Cloudinary (Images)
                            YouTube (Vidéos)
```

---

## 🎯 Objectifs du Backend

1. **Gestion de contenu** via Wagtail Admin
2. **API REST** pour le frontend Next.js
3. **Intégration Cloudinary** pour les images
4. **Intégration YouTube** pour les vidéos
5. **SEO optimisé** avec meta tags
6. **Newsletter** (gestion des abonnés)

---

## 🚀 Stack Technique

### Core
- **Python:** 3.11+
- **Django:** 5.0+
- **Wagtail:** 6.0+
- **Django REST Framework:** 3.14+

### Storage & Media
- **Cloudinary:** Pour les images
- **YouTube:** Pour les vidéos (liens uniquement)

### Base de données
- **Development:** SQLite
- **Production:** PostgreSQL

### Déploiement
- **Platform:** Railway / Heroku / DigitalOcean
- **CORS:** django-cors-headers

---

## 📦 Installation et Configuration

### 1. Cloner le repository
```bash
cd D:\Africa-Centred-Technology-ACT-
git clone https://github.com/mpigajesse23/back-blog.git
cd back-blog
```

### 2. Créer l'environnement virtuel
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

### 3. Installer les dépendances
```bash
pip install django wagtail djangorestframework django-cors-headers cloudinary python-dotenv
```

### 4. Créer le fichier `.env`
```env
# Django Settings
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,.a-ct.ma

# Database (Production)
DATABASE_URL=postgresql://user:password@host:port/dbname

# Cloudinary Settings
CLOUDINARY_CLOUD_NAME=dbxlgjplu
CLOUDINARY_API_KEY=962446733367741
CLOUDINARY_API_SECRET=JQ2FWhwZGS9zb_DW02j-Q5Dgobc

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:3001,https://www.a-ct.ma

# Email Settings (Newsletter)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

---

## 📁 Structure du Projet

```
back-blog/
├── blog/                      # App principale du blog
│   ├── models.py             # Modèles Wagtail
│   ├── api.py                # Endpoints API
│   ├── serializers.py        # Serializers DRF
│   └── migrations/
├── home/                      # App home (Wagtail default)
├── settings/
│   ├── base.py               # Settings communs
│   ├── dev.py                # Settings développement
│   └── production.py         # Settings production
├── static/
├── media/
├── templates/
├── manage.py
├── requirements.txt
└── .env
```

---

## 🏗️ Modèles Wagtail

Voir le fichier séparé pour les détails complets des modèles.

### Principaux modèles:
1. **BlogIndexPage** - Page d'index du blog
2. **BlogPostPage** - Article de blog
3. **BlogCategory** - Catégories
4. **BlogTag** - Tags
5. **Author** - Auteurs
6. **NewsletterSubscriber** - Abonnés newsletter

---

## 🔌 Intégrations

### Cloudinary (Images)
- **Cloud name:** dbxlgjplu
- **Folder mode:** Dynamic folders
- **Usage:** Toutes les images (featured, gallery, avatars)

### YouTube (Vidéos)
- Stockage du lien YouTube complet uniquement
- Pas de téléversement de vidéos
- Format: `https://www.youtube.com/watch?v={video_id}`

---

## 🌐 API Endpoints

Voir `API_CONVENTIONS.md` pour la documentation complète des endpoints.

### Principaux endpoints:
- `GET /api/v1/blog/posts/` - Liste des articles
- `GET /api/v1/blog/posts/{slug}/` - Détail article
- `GET /api/v1/blog/categories/` - Liste catégories
- `GET /api/v1/blog/tags/` - Liste tags
- `POST /api/v1/blog/newsletter/subscribe/` - Inscription newsletter

---

## 👨‍💼 Administration Wagtail

### Accès admin
```
URL: http://localhost:8000/admin/
```

### Créer un superuser
```bash
python manage.py createsuperuser
```

### Fonctionnalités admin:
- ✅ Création/édition d'articles
- ✅ Upload d'images vers Cloudinary
- ✅ Gestion des catégories et tags
- ✅ Gestion des auteurs
- ✅ Preview avant publication
- ✅ Workflow de publication
- ✅ SEO meta tags

---

## 🎨 Catégories Prédéfinies

| Nom | Slug | Couleur | Icon |
|-----|------|---------|------|
| IA | ia | #F39C12 | brain |
| E-commerce | e-commerce | #D35400 | shopping-cart |
| SIG | sig | #1B3022 | map |
| Média | media | #C0392B | video |
| FinTech | fintech | #27AE60 | dollar-sign |
| Innovation | innovation | #3498DB | lightbulb |
| Sécurité | securite | #E74C3C | shield |
| Startups | startups | #9B59B6 | rocket |
| Réalisations | realisations | #16A085 | award |

---

## 📝 Commandes Utiles

```bash
# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superuser
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver

# Collecter les fichiers statiques
python manage.py collectstatic

# Créer les catégories par défaut
python manage.py create_default_categories

# Importer les auteurs
python manage.py import_authors
```

---

## 🔄 Workflow de Développement

1. **Backend (Wagtail):**
   - Créer/modifier les modèles
   - Configurer l'admin
   - Tester les APIs

2. **Frontend (Next.js):**
   - Consommer les APIs
   - Afficher le contenu
   - Gérer le cache

---

## 📚 Documentation de Référence

- [Wagtail Docs](https://docs.wagtail.org/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Cloudinary Python SDK](https://cloudinary.com/documentation/django_integration)
- [API Conventions](./API_CONVENTIONS.md)

---

**Créé le:** 17 février 2026  
**Équipe:** Africa Centred Technology (ACT)
