# ACT Blog Backend - Wagtail CMS

> Backend Django/Wagtail pour le blog d'Africa Centred Technology

## ⭐ COMMENCEZ ICI

**📘 [START_HERE.md](./START_HERE.md)** - Guide de démarrage en 10 minutes (RECOMMANDÉ)

## 📚 Documentation Complète

| Fichier | Description |
|---------|-------------|
| **[START_HERE.md](./START_HERE.md)** | ⭐ Guide de démarrage rapide (COMMENCEZ ICI!) |
| **[INSTALL_COMMANDS.md](./INSTALL_COMMANDS.md)** | Commandes d'installation étape par étape |
| **[SETUP_GUIDE.md](./SETUP_GUIDE.md)** | Guide complet de configuration |
| **[SUPABASE_CONFIG.md](./SUPABASE_CONFIG.md)** | Configuration Supabase PostgreSQL |
| **[WAGTAIL_MODELS.md](./WAGTAIL_MODELS.md)** | Modèles Django/Wagtail détaillés |
| **[configure_settings.ps1](./configure_settings.ps1)** | Script de configuration automatique |

## 🚀 Installation Rapide

### Étapes (vous êtes ici ✅)

```powershell
✅ 1. Dossier cloné depuis GitHub
✅ 2. Environnement virtuel créé (env)
✅ 3. Environnement activé
```

### Prochaines étapes

```powershell
# 1. Installer les dépendances
pip install -r requirements.txt

# 2. Initialiser Wagtail
wagtail start blog .

# 3. Configurer automatiquement
.\configure_settings.ps1

# 4. Créer le fichier .env avec mot de passe Supabase
Copy-Item backend.env.example .env
notepad .env

# 5. Migrer la base de données
python manage.py migrate

# 6. Créer un superutilisateur
python manage.py createsuperuser

# 7. Lancer le serveur
python manage.py runserver
```

**📖 Pour plus de détails, consultez [START_HERE.md](./START_HERE.md)**

### Accès

- 🔐 **Admin Wagtail:** http://localhost:8000/admin
- 📡 **API REST:** http://localhost:8000/api/v1/blog/
- 🏠 **Site:** http://localhost:8000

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

**Base de données - Supabase PostgreSQL:**
- Host: `aws-1-eu-west-1.pooler.supabase.com`
- Port: `6543` (Pooler)
- Database: `postgres`
- User: `postgres.gprlojibgmljvyoxugxx`
- Password: `[Voir fichier .env]`

**Cloudinary (Images):**
- Cloud name: `dbxlgjplu`
- API Key: `962446733367741`
- API Secret: `JQ2FWhwZGS9zb_DW02j-Q5Dgobc`
- Folder mode: Dynamic folders

**Vidéos:**
- Plateforme: YouTube
- Intégration: Via URL dans Wagtail admin

**Contact:**
- Email: hello@reallygreatsite.com
- Téléphone: +123-456-7890
- Adresse: 123 Anywhere St., Any City, Maroc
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
