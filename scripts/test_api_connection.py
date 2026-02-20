#!/usr/bin/env python3
"""
Script de test pour vérifier la connexion à l'API Wagtail
avant de peupler les données
"""

import os
import requests
import sys
from dotenv import load_dotenv

def test_connection():
    """Teste la connexion à l'API Wagtail"""
    
    # Charger les variables d'environnement
    load_dotenv()
    
    api_base_url = os.getenv('API_BASE_URL', 'http://localhost:8000')
    api_url = f"{api_base_url}/api/v1"
    
    print("\n" + "="*60)
    print("🧪 TEST DE CONNEXION API WAGTAIL")
    print("="*60 + "\n")
    
    print(f"📍 URL API: {api_url}")
    
    # Test 1: Vérifier que l'API est accessible
    print("\n1️⃣ Test de l'API principale...")
    try:
        response = requests.get(f"{api_url}/pages/", timeout=10)
        if response.status_code == 200:
            print("   ✅ API accessible")
        else:
            print(f"   ⚠️  API retourne le code {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("   ❌ Impossible de se connecter à l'API")
        print("   💡 Assurez-vous que le serveur Wagtail est démarré:")
        print("      cd back-blog && python manage.py runserver")
        sys.exit(1)
    except Exception as e:
        print(f"   ❌ Erreur: {str(e)}")
        sys.exit(1)
    
    # Test 2: Vérifier l'endpoint du blog
    print("\n2️⃣ Test de l'endpoint blog...")
    try:
        response = requests.get(f"{api_url}/blog/posts/", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Endpoint blog accessible")
            print(f"   📊 {data.get('count', 0)} articles existants")
        elif response.status_code == 404:
            print("   ⚠️  Endpoint blog non trouvé")
            print("   💡 Vérifiez que l'app blog est installée dans Wagtail")
        else:
            print(f"   ⚠️  Retourne le code {response.status_code}")
    except Exception as e:
        print(f"   ❌ Erreur: {str(e)}")
    
    # Test 3: Vérifier l'authentification admin
    print("\n3️⃣ Test d'authentification admin...")
    admin_username = os.getenv('ADMIN_USERNAME', 'admin')
    admin_password = os.getenv('ADMIN_PASSWORD', 'admin')
    
    try:
        response = requests.post(
            f"{api_base_url}/admin/login/",
            data={
                'username': admin_username,
                'password': admin_password,
            },
            timeout=10,
            allow_redirects=False
        )
        
        if response.status_code in [200, 302]:
            print("   ✅ Authentification admin réussie")
        else:
            print(f"   ⚠️  Authentification échouée (code {response.status_code})")
            print("   💡 Vérifiez ADMIN_USERNAME et ADMIN_PASSWORD dans .env")
    except Exception as e:
        print(f"   ❌ Erreur: {str(e)}")
    
    # Test 4: Vérifier Cloudinary (optionnel)
    print("\n4️⃣ Test Cloudinary (optionnel)...")
    cloud_name = os.getenv('CLOUDINARY_CLOUD_NAME')
    if cloud_name:
        print(f"   ✅ Cloudinary configuré: {cloud_name}")
    else:
        print("   ⚠️  Cloudinary non configuré (les images seront en URL externe)")
    
    print("\n" + "="*60)
    print("✅ Tests terminés! Vous pouvez lancer le script de population.")
    print("="*60 + "\n")

if __name__ == "__main__":
    test_connection()
