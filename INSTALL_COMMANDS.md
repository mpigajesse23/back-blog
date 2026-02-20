# 🚀 Commandes d'Installation - ACT Blog Backend

## Étape par Étape

### ✅ Étape 1: Environnement virtuel (FAIT)
```powershell
cd back-blog
python -m venv env
.\env\Scripts\activate
```

### 📦 Étape 2: Installer les dépendances
```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

### 🎯 Étape 3: Initialiser le projet Wagtail
```powershell
wagtail start blog .
```

**Note:** Si Wagtail demande de confirmer car le dossier n'est pas vide, tapez `yes`

### 🔧 Étape 4: Créer le fichier .env
```powershell
Copy-Item .env.example .env
```

Ensuite, ouvrez `.env` et remplacez `[YOUR-PASSWORD]` par votre vrai mot de passe Supabase.

### 🗄️ Étape 5: Configurer la base de données Supabase

Modifiez `blog/settings/base.py` pour ajouter:

```python
import dj_database_url
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# ... (garder les autres configurations) ...

# DATABASES - Remplacer la configuration existante
DATABASES = {
    'default': dj_database_url.config(
        default=os.getenv('DATABASE_URL'),
        conn_max_age=600,
        conn_health_checks=True,
    )
}
```

### 🔄 Étape 6: Créer les tables dans Supabase
```powershell
python manage.py migrate
```

### 👤 Étape 7: Créer un superutilisateur
```powershell
python manage.py createsuperuser
```

Entrez:
- Username: `admin`
- Email: `hello@reallygreatsite.com`
- Password: (votre mot de passe sécurisé)

### 🚀 Étape 8: Lancer le serveur
```powershell
python manage.py runserver
```

Accédez à: http://localhost:8000/admin

---

## 🎯 Commandes Rapides (Copier-Coller)

```powershell
# 1. Installer les dépendances
pip install --upgrade pip
pip install -r requirements.txt

# 2. Initialiser Wagtail
wagtail start blog .

# 3. Créer le fichier .env
Copy-Item .env.example .env
notepad .env

# 4. Migrer la base de données
python manage.py migrate

# 5. Créer un superutilisateur
python manage.py createsuperuser

# 6. Lancer le serveur
python manage.py runserver
```

---

## ⚠️ IMPORTANT: Configurer settings.py

Après `wagtail start blog .`, vous DEVEZ modifier `blog/settings/base.py`:

### 1. Ajouter les imports en haut du fichier:
```python
import dj_database_url
import os
from dotenv import load_dotenv

# Charger .env
load_dotenv()
```

### 2. Remplacer la section DATABASES:
```python
# DATABASES
DATABASES = {
    'default': dj_database_url.config(
        default=os.getenv('DATABASE_URL'),
        conn_max_age=600,
        conn_health_checks=True,
    )
}
```

### 3. Ajouter CORS et Cloudinary dans INSTALLED_APPS:
```python
INSTALLED_APPS = [
    # ... apps existants ...
    'corsheaders',
    'rest_framework',
    'cloudinary_storage',
    'cloudinary',
]
```

### 4. Ajouter CORS dans MIDDLEWARE (en premier):
```python
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # EN PREMIER!
    'django.middleware.security.SecurityMiddleware',
    # ... autres middlewares ...
]
```

### 5. Ajouter la configuration CORS:
```python
# CORS Configuration
CORS_ALLOWED_ORIGINS = os.getenv('CORS_ALLOWED_ORIGINS', '').split(',')
CORS_ALLOW_CREDENTIALS = True
```

### 6. Ajouter la configuration Cloudinary:
```python
# Cloudinary Configuration
import cloudinary

cloudinary.config(
    cloud_name=os.getenv('CLOUDINARY_CLOUD_NAME'),
    api_key=os.getenv('CLOUDINARY_API_KEY'),
    api_secret=os.getenv('CLOUDINARY_API_SECRET'),
)

DEFAULT_FILE_STORAGE = 'cloudinary_storage.storage.MediaCloudinaryStorage'
```

---

## 🧪 Vérifier que tout fonctionne

### Tester la connexion Supabase:
```powershell
python manage.py dbshell
```

Si vous voyez `postgres=#`, c'est bon! Tapez `\q` pour quitter.

### Vérifier les migrations:
```powershell
python manage.py showmigrations
```

Tous les `[X]` doivent être cochés.

### Tester le serveur:
```powershell
python manage.py runserver
```

Ouvrez: http://localhost:8000

---

## 📝 Checklist Complète

- [ ] Environnement virtuel créé et activé
- [ ] Requirements installés (`pip install -r requirements.txt`)
- [ ] Projet Wagtail initialisé (`wagtail start blog .`)
- [ ] Fichier `.env` créé et configuré avec le mot de passe Supabase
- [ ] `blog/settings/base.py` modifié avec Supabase/CORS/Cloudinary
- [ ] Migrations exécutées (`python manage.py migrate`)
- [ ] Superutilisateur créé (`python manage.py createsuperuser`)
- [ ] Serveur démarre sans erreur (`python manage.py runserver`)
- [ ] Admin accessible sur http://localhost:8000/admin

---

Bonne chance! 🚀
