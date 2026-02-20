# 📚 Guide d'Utilisation - Scripts de Population du Blog

Ce guide vous explique comment utiliser les scripts Python pour peupler automatiquement votre base de données Wagtail avec des articles de blog.

---

## 📋 Prérequis

### 1. Backend Wagtail opérationnel
```bash
# Cloner le repository backend
git clone https://github.com/mpigajesse23/back-blog.git
cd back-blog

# Installer les dépendances
pip install -r requirements.txt

# Lancer le serveur
python manage.py runserver
```

### 2. Python 3.8+ installé
```bash
python --version  # Doit afficher Python 3.8 ou supérieur
```

---

## 🚀 Installation

### 1. Installer les dépendances
```bash
cd scripts
pip install -r requirements.txt
```

### 2. Configurer les variables d'environnement
```bash
# Copier le fichier d'exemple
cp .env.example .env

# Éditer .env avec vos valeurs
nano .env
```

**Contenu du `.env` :**
```bash
API_BASE_URL=http://localhost:8000
ADMIN_USERNAME=admin
ADMIN_PASSWORD=votre_mot_de_passe
CLOUDINARY_CLOUD_NAME=dbxlgjplu
```

---

## 🧪 Étape 1: Tester la connexion

Avant de peupler, vérifiez que tout fonctionne:

```bash
python test_api_connection.py
```

**Résultat attendu:**
```
🧪 TEST DE CONNEXION API WAGTAIL
==================================================

1️⃣ Test de l'API principale...
   ✅ API accessible

2️⃣ Test de l'endpoint blog...
   ✅ Endpoint blog accessible
   📊 0 articles existants

3️⃣ Test d'authentification admin...
   ✅ Authentification admin réussie

4️⃣ Test Cloudinary (optionnel)...
   ✅ Cloudinary configuré: dbxlgjplu

✅ Tests terminés! Vous pouvez lancer le script de population.
```

---

## 📝 Étape 2: Peupler la base de données

### Lancer le script principal

```bash
python populate_blog_data.py
```

**Ce script va:**
1. ✅ S'authentifier auprès de l'API Wagtail
2. ✅ Créer 6 auteurs (experts ACT)
3. ✅ Créer 9 catégories (IA, E-commerce, SIG, etc.)
4. ✅ Créer 20+ tags techniques
5. ✅ Créer 12 articles de blog complets

**Résultat attendu:**
```
🚀 POPULATION DE LA BASE DE DONNÉES BLOG
==================================================

🔐 Authentification...
✅ Authentifié!

👤 Création des auteurs...
   ✓ Auteur créé: Dr. Amina Diallo
   ✓ Auteur créé: Jean-Pierre Kouassi
   ... (6 auteurs)

📊 6 auteurs créés/trouvés

📁 Création des catégories...
   ✓ Catégorie créée: IA
   ✓ Catégorie créée: E-commerce
   ... (9 catégories)

📊 9 catégories créées/trouvées

🏷️  Création des tags...
   ✓ Tag créé: Python
   ✓ Tag créé: Django
   ... (20 tags)

📊 20 tags créés/trouvés

📝 Création des articles...
   ✓ Article créé: CODRescue : La tech au service de l'urgence
   ✓ Article créé: Système RAG Multi-Sources : L'IA qui comprend vos documents
   ... (12 articles)

==================================================
✅ 12/12 articles créés avec succès!
==================================================
```

---

## 🖼️ Étape 3 (Optionnel): Télécharger les images

Si vous voulez télécharger les images localement:

```bash
python download_images.py
```

Cela créera un dossier `blog_images/` avec toutes les images référencées.

---

## 📊 Contenu créé

### **Articles (12)**
1. **CODRescue** - Application d'urgence médicale
2. **Système RAG Multi-Sources** - IA et documents
3. **GAM (Génies Afrique Médias)** - Plateforme média
4. **GreenSIG** - SIG écologique
5. **IA dans l'E-commerce** - Transformation digitale
6. **Blockchain en Afrique** - FinTech
7. **IoT Agricole** - AgriTech
8. **Cybersécurité** - Sécurité des données
9. **Applications Flutter** - Mobile
10. **Big Data** - Analytics
11. **Cloud Computing** - Infrastructure
12. **DevOps** - CI/CD

### **Catégories (9)**
- IA
- E-commerce
- SIG
- Média
- FinTech
- AgriTech
- Sécurité
- Mobile
- Cloud

### **Tags (20+)**
- Python, Django, Wagtail
- React, Next.js, TypeScript
- IA, Machine Learning, NLP
- PostgreSQL, Redis
- Docker, Kubernetes
- Et plus...

---

## 🔧 Personnalisation

### Modifier les données

Éditez `blog_mock_data.json` pour:
- Ajouter/modifier des articles
- Changer les auteurs
- Personnaliser les catégories

**Structure d'un article:**
```json
{
  "title": "Titre de l'article",
  "slug": "titre-de-larticle",
  "excerpt": "Résumé court...",
  "content": "<p>Contenu HTML...</p>",
  "author_email": "auteur@a-ct.ma",
  "category": "IA",
  "tags": ["Python", "Django"],
  "featured_image": "https://...",
  "reading_time": 8,
  "published_date": "2025-01-15",
  "is_featured": true
}
```

---

## ⚠️ Résolution des problèmes

### Erreur: "Impossible de se connecter à l'API"
```bash
# Vérifier que le serveur Wagtail est démarré
cd back-blog
python manage.py runserver
```

### Erreur: "Authentification échouée"
```bash
# Vérifier les identifiants dans .env
# Créer un superuser si nécessaire
python manage.py createsuperuser
```

### Erreur: "Endpoint blog non trouvé"
```bash
# Vérifier que l'app blog est installée
python manage.py migrate
python manage.py makemigrations blog
```

### Articles déjà existants
Le script détecte automatiquement les doublons et ne recrée pas les articles existants.

---

## 📝 Commandes utiles

```bash
# Tester la connexion
python test_api_connection.py

# Peupler la base de données
python populate_blog_data.py

# Télécharger les images
python download_images.py

# Voir les logs détaillés
python populate_blog_data.py --verbose

# Mode dry-run (simulation)
python populate_blog_data.py --dry-run
```

---

## 🎯 Prochaines étapes

Après avoir peuplé la base de données:

1. **Vérifier dans l'admin Wagtail**: http://localhost:8000/admin/
2. **Tester le frontend**: http://localhost:3000/blog
3. **Personnaliser le contenu** via l'interface admin
4. **Ajouter vos propres articles**

---

## 📞 Support

Pour toute question:
- 📧 Email: contact@a-ct.ma
- 📚 Documentation: voir `README_POPULATE_BLOG.md`
- 🐛 Issues: Repository GitHub

---

**Créé avec ❤️ par Africa Centred Technology (ACT)**
