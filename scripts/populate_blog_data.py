#!/usr/bin/env python3
"""
Script de population de la base de données Wagtail Blog
Utilise les données mockées pour créer des articles de blog via l'API REST
"""

import os
import sys
import json
import requests
from pathlib import Path
from typing import Dict, List, Optional
from dotenv import load_dotenv
import time

# Charger les variables d'environnement
load_dotenv()

# Configuration
API_BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:8000')
API_URL = f"{API_BASE_URL}/api/v1"
ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'admin')

class WagtailBlogPopulator:
    def __init__(self):
        self.session = requests.Session()
        self.headers = {'Content-Type': 'application/json'}
        
    def authenticate(self) -> bool:
        """S'authentifier auprès de l'API Wagtail"""
        try:
            response = self.session.post(
                f"{API_BASE_URL}/wagtail-admin/login/",
                data={
                    'username': ADMIN_USERNAME,
                    'password': ADMIN_PASSWORD,
                },
                timeout=10
            )
            return response.status_code in [200, 302]
        except Exception as e:
            print(f"❌ Erreur d'authentification: {str(e)}")
            return False
    
    def get_or_create_author(self, author_data: Dict) -> Optional[int]:
        """Créer ou récupérer un auteur"""
        try:
            # Vérifier si l'auteur existe
            response = self.session.get(
                f"{API_URL}/blog/authors/",
                params={'email': author_data['email']},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('count', 0) > 0:
                    author_id = data['results'][0]['id']
                    print(f"   ✓ Auteur existant: {author_data['name']}")
                    return author_id
            
            # Créer l'auteur
            response = self.session.post(
                f"{API_URL}/blog/authors/",
                json=author_data,
                headers=self.headers,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                author_id = response.json()['id']
                print(f"   ✓ Auteur créé: {author_data['name']}")
                return author_id
            else:
                print(f"   ⚠️  Erreur création auteur: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"   ❌ Erreur auteur: {str(e)}")
            return None
    
    def get_or_create_category(self, category_name: str) -> Optional[int]:
        """Créer ou récupérer une catégorie"""
        try:
            # Vérifier si la catégorie existe
            response = self.session.get(
                f"{API_URL}/blog/categories/",
                params={'name': category_name},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('count', 0) > 0:
                    return data['results'][0]['id']
            
            # Créer la catégorie
            response = self.session.post(
                f"{API_URL}/blog/categories/",
                json={'name': category_name, 'slug': category_name.lower().replace(' ', '-')},
                headers=self.headers,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                return response.json()['id']
            
        except Exception as e:
            print(f"   ❌ Erreur catégorie: {str(e)}")
        
        return None
    
    def get_or_create_tag(self, tag_name: str) -> Optional[int]:
        """Créer ou récupérer un tag"""
        try:
            response = self.session.get(
                f"{API_URL}/blog/tags/",
                params={'name': tag_name},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('count', 0) > 0:
                    return data['results'][0]['id']
            
            response = self.session.post(
                f"{API_URL}/blog/tags/",
                json={'name': tag_name},
                headers=self.headers,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                return response.json()['id']
                
        except Exception as e:
            print(f"   ❌ Erreur tag: {str(e)}")
        
        return None
    
    def create_post(self, post_data: Dict) -> bool:
        """Créer un article de blog"""
        try:
            # Vérifier si l'article existe déjà
            response = self.session.get(
                f"{API_URL}/blog/posts/{post_data['slug']}/",
                timeout=10
            )
            
            if response.status_code == 200:
                print(f"   ⚠️  Article existant: {post_data['title']}")
                return True
            
            # Créer l'article
            response = self.session.post(
                f"{API_URL}/blog/posts/",
                json=post_data,
                headers=self.headers,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                print(f"   ✓ Article créé: {post_data['title']}")
                return True
            else:
                print(f"   ❌ Erreur création: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"   ❌ Erreur: {str(e)}")
            return False
    
    def populate(self, data_file: Path):
        """Peupler la base de données avec les données du fichier JSON"""
        # Charger les données
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print("\n" + "="*60)
        print("🚀 POPULATION DE LA BASE DE DONNÉES BLOG")
        print("="*60 + "\n")
        
        # Authentification
        print("🔐 Authentification...")
        if not self.authenticate():
            print("❌ Échec de l'authentification")
            sys.exit(1)
        print("✅ Authentifié!\n")
        
        # Créer les auteurs
        print("👤 Création des auteurs...")
        author_ids = {}
        for author in data.get('authors', []):
            author_id = self.get_or_create_author(author)
            if author_id:
                author_ids[author['email']] = author_id
        
        print(f"\n📊 {len(author_ids)} auteurs créés/trouvés\n")
        
        # Créer les catégories
        print("📁 Création des catégories...")
        category_ids = {}
        for category in data.get('categories', []):
            category_id = self.get_or_create_category(category)
            if category_id:
                category_ids[category] = category_id
        
        print(f"\n📊 {len(category_ids)} catégories créées/trouvées\n")
        
        # Créer les tags
        print("🏷️  Création des tags...")
        tag_ids = {}
        for tag in data.get('tags', []):
            tag_id = self.get_or_create_tag(tag)
            if tag_id:
                tag_ids[tag] = tag_id
        
        print(f"\n📊 {len(tag_ids)} tags créés/trouvés\n")
        
        # Créer les articles
        print("📝 Création des articles...")
        success_count = 0
        
        for post in data.get('posts', []):
            # Mapper les IDs
            if post.get('author_email') and post['author_email'] in author_ids:
                post['author'] = author_ids[post['author_email']]
            
            if post.get('category') and post['category'] in category_ids:
                post['category'] = category_ids[post['category']]
            
            if post.get('tags'):
                post['tags'] = [tag_ids[tag] for tag in post['tags'] if tag in tag_ids]
            
            # Supprimer le champ temporaire
            post.pop('author_email', None)
            
            if self.create_post(post):
                success_count += 1
            
            time.sleep(0.5)  # Éviter de surcharger l'API
        
        print(f"\n" + "="*60)
        print(f"✅ {success_count}/{len(data.get('posts', []))} articles créés avec succès!")
        print("="*60 + "\n")

def main():
    # Chemin du fichier de données
    data_file = Path(__file__).parent / "blog_mock_data.json"
    
    if not data_file.exists():
        print(f"❌ Fichier non trouvé: {data_file}")
        sys.exit(1)
    
    # Créer le populateur et lancer
    populator = WagtailBlogPopulator()
    populator.populate(data_file)

if __name__ == "__main__":
    main()
