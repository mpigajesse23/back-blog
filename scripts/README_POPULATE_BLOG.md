# 🚀 Scripts de Population du Blog ACT

Scripts Python pour peupler automatiquement la base de données Wagtail avec des articles de blog réalistes.

---

## 📦 Contenu du dossier

```
scripts/
├── populate_blog_data.py      # Script principal de population
├── blog_mock_data.json        # Données des articles à créer
├── test_api_connection.py     # Test de connexion API
├── download_images.py         # Téléchargement des images
├── requirements.txt           # Dépendances Python
├── .env.example              # Template de configuration
├── GUIDE_UTILISATION.md      # Guide complet (LIRE EN PREMIER!)
└── README_POPULATE_BLOG.md   # Ce fichier
```

---

## ⚡ Démarrage Rapide

### 1. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 2. Configurer l'environnement
```bash
cp .env.example .env
# Éditer .env avec vos identifiants
```

### 3. Tester la connexion
```bash
python test_api_connection.py
```

### 4. Lancer la population
```bash
python populate_blog_data.py
```

---

## 📋 Prérequis

- ✅ Python 3.8+
- ✅ Backend Wagtail opérationnel (`python manage.py runserver`)
- ✅ Identifiants admin Wagtail

---

## 📊 Ce qui sera créé

- **12 articles** de blog complets et réalistes
- **6 auteurs** (experts ACT)
- **9 catégories** (IA, E-commerce, SIG, etc.)
- **20+ tags** techniques

---

## 📚 Documentation complète

👉 **Consultez [GUIDE_UTILISATION.md](./GUIDE_UTILISATION.md)** pour:
- Instructions détaillées pas à pas
- Résolution des problèmes
- Personnalisation des données
- Commandes avancées

---

## 🎯 Objectif

Ces scripts permettent de:
1. ✅ Démarrer rapidement avec du contenu réaliste
2. ✅ Tester l'intégration frontend-backend
3. ✅ Démontrer les fonctionnalités du blog
4. ✅ Servir de base pour votre propre contenu

---

## 🔗 Liens utiles

- **Backend Wagtail**: https://github.com/mpigajesse23/back-blog.git
- **API Documentation**: `API_CONVENTIONS.md`
- **Frontend Integration**: `README_INTEGRATION_BACKEND.md`

---

**Africa Centred Technology (ACT)** - Engineering the Future 🚀
