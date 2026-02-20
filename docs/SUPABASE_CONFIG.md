# Configuration Supabase pour ACT Blog Backend

## 📊 Informations de Base de Données

### Connexion PostgreSQL Supabase

**Connection String:**
```
postgresql://postgres.gprlojibgmljvyoxugxx:[YOUR-PASSWORD]@aws-1-eu-west-1.pooler.supabase.com:6543/postgres
```

**Détails de connexion:**
- **Host:** `aws-1-eu-west-1.pooler.supabase.com`
- **Port:** `6543` (Pooler)
- **Database:** `postgres`
- **User:** `postgres.gprlojibgmljvyoxugxx`
- **Password:** `[YOUR-PASSWORD]` (à remplacer par votre mot de passe Supabase)

---

## ⚙️ Configuration Django

### 1. Installation des dépendances

```bash
pip install psycopg2-binary dj-database-url
```

### 2. Configuration dans `settings.py`

```python
import dj_database_url
import os

# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

if os.getenv('DATABASE_URL'):
    DATABASES = {
        'default': dj_database_url.config(
            default=os.getenv('DATABASE_URL'),
            conn_max_age=600,
            conn_health_checks=True,
        )
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.getenv('DB_NAME', 'postgres'),
            'USER': os.getenv('DB_USER', 'postgres.gprlojibgmljvyoxugxx'),
            'PASSWORD': os.getenv('DB_PASSWORD'),
            'HOST': os.getenv('DB_HOST', 'aws-1-eu-west-1.pooler.supabase.com'),
            'PORT': os.getenv('DB_PORT', '6543'),
            'OPTIONS': {
                'sslmode': 'require',
            }
        }
    }
```

### 3. Fichier `.env`

Créez un fichier `.env` à la racine du projet backend:

```env
# Database Supabase
DATABASE_URL=postgresql://postgres.gprlojibgmljvyoxugxx:VOTRE_MOT_DE_PASSE_ICI@aws-1-eu-west-1.pooler.supabase.com:6543/postgres

# Alternative (variables séparées)
DB_NAME=postgres
DB_USER=postgres.gprlojibgmljvyoxugxx
DB_PASSWORD=VOTRE_MOT_DE_PASSE_ICI
DB_HOST=aws-1-eu-west-1.pooler.supabase.com
DB_PORT=6543
```

---

## 🔐 Sécurité

### Variables d'environnement à ne JAMAIS commiter

⚠️ **IMPORTANT:** Ne committez JAMAIS le fichier `.env` dans Git!

Le fichier `.gitignore` doit contenir:
```
.env
*.env
.env.local
```

### Obtenir le mot de passe Supabase

1. Connectez-vous à [supabase.com](https://supabase.com)
2. Allez dans votre projet
3. **Settings** → **Database**
4. Cherchez "Connection string" ou "Database password"
5. Copiez le mot de passe et remplacez `[YOUR-PASSWORD]` dans le `.env`

---

## 🚀 Migration et Initialisation

### 1. Tester la connexion

```bash
python manage.py dbshell
```

Si vous vous connectez sans erreur, la configuration est correcte!

### 2. Créer les tables Wagtail

```bash
# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser
```

### 3. Peupler la base avec des données initiales (optionnel)

```bash
python manage.py loaddata initial_data.json
```

---

## 📋 Tables créées par Wagtail

Après `python manage.py migrate`, les tables suivantes seront créées:

### Tables principales du blog
- `blog_blogindexpage` - Page d'index du blog
- `blog_blogpostpage` - Articles de blog
- `blog_category` - Catégories
- `blog_tag` - Tags
- `blog_author` - Auteurs

### Tables Wagtail Core
- `wagtailcore_page` - Arbre des pages
- `wagtailimages_image` - Images
- `wagtaildocs_document` - Documents
- `wagtailsearch_query` - Historique de recherche

---

## 🔍 Vérification de la connexion

### Script Python pour tester

Créez un fichier `test_db_connection.py`:

```python
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

try:
    conn = psycopg2.connect(os.getenv('DATABASE_URL'))
    print("✅ Connexion à Supabase réussie!")
    
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    version = cursor.fetchone()
    print(f"📊 PostgreSQL version: {version[0]}")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"❌ Erreur de connexion: {e}")
```

Exécutez:
```bash
python test_db_connection.py
```

---

## 🌐 Configuration CORS pour l'API

Pour permettre au frontend Next.js de communiquer avec le backend:

```python
# settings.py

INSTALLED_APPS = [
    # ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # En premier!
    'django.middleware.common.CommonMiddleware',
    # ...
]

# Autoriser le frontend ACT
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:3001",
    "https://www.a-ct.ma",
    "https://a-ct.ma",
]

# En développement (plus permissif)
CORS_ALLOW_ALL_ORIGINS = True  # À désactiver en production!
```

---

## 📊 Monitoring et Performance

### Connection Pooling (déjà configuré)

Le port `6543` utilise le **Supabase Pooler** qui gère automatiquement:
- ✅ Pool de connexions
- ✅ Réutilisation des connexions
- ✅ Timeout automatique
- ✅ Optimisation des performances

### Port direct vs Pooler

- **Port 6543** (Pooler) - **Recommandé pour production**
  - Gère automatiquement les connexions
  - Meilleure performance sous charge
  
- **Port 5432** (Direct) - Pour développement/debug
  - Connexion directe à PostgreSQL
  - Limité en nombre de connexions

---

## 🔄 Backup et Restauration

### Backup de la base

```bash
# Via Supabase Dashboard
# Settings → Database → Backups → Create Backup

# Ou via pg_dump
pg_dump postgresql://postgres.gprlojibgmljvyoxugxx:[PASSWORD]@aws-1-eu-west-1.pooler.supabase.com:6543/postgres > backup.sql
```

### Restauration

```bash
psql postgresql://postgres.gprlojibgmljvyoxugxx:[PASSWORD]@aws-1-eu-west-1.pooler.supabase.com:6543/postgres < backup.sql
```

---

## 📝 Checklist de Configuration

- [ ] Installer `psycopg2-binary` et `dj-database-url`
- [ ] Créer le fichier `.env` avec les credentials Supabase
- [ ] Configurer `settings.py` avec la connexion Supabase
- [ ] Ajouter `.env` au `.gitignore`
- [ ] Tester la connexion avec `python manage.py dbshell`
- [ ] Exécuter les migrations `python manage.py migrate`
- [ ] Créer un superutilisateur `python manage.py createsuperuser`
- [ ] Configurer CORS pour le frontend
- [ ] Tester l'API depuis le frontend Next.js

---

## 🆘 Troubleshooting

### Erreur: "could not connect to server"

1. Vérifiez que le mot de passe est correct
2. Vérifiez que SSL est requis: `?sslmode=require`
3. Vérifiez le firewall/proxy

### Erreur: "too many connections"

1. Utilisez le port 6543 (Pooler) au lieu de 5432
2. Configurez `conn_max_age` dans Django
3. Vérifiez le plan Supabase (limite de connexions)

### Erreur: "SSL required"

Ajoutez dans `settings.py`:
```python
DATABASES = {
    'default': {
        # ...
        'OPTIONS': {
            'sslmode': 'require',
        }
    }
}
```

---

## 📞 Support

- **Supabase Docs:** https://supabase.com/docs/guides/database
- **Django Database:** https://docs.djangoproject.com/en/stable/ref/databases/
- **Wagtail Database:** https://docs.wagtail.org/en/stable/advanced_topics/settings.html

