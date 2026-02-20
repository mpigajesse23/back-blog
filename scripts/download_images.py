#!/usr/bin/env python3
"""
Script pour télécharger les images depuis les URLs mockées
et les sauvegarder localement pour le script de population
"""

import os
import requests
from pathlib import Path
from typing import List, Dict
import json

def download_image(url: str, save_path: Path) -> bool:
    """Télécharge une image depuis une URL"""
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        save_path.parent.mkdir(parents=True, exist_ok=True)
        with open(save_path, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Téléchargé: {save_path.name}")
        return True
    except Exception as e:
        print(f"✗ Erreur pour {url}: {str(e)}")
        return False

def main():
    # Créer le dossier pour les images
    images_dir = Path(__file__).parent / "blog_images"
    images_dir.mkdir(exist_ok=True)
    
    # Charger les données mockées
    data_file = Path(__file__).parent / "blog_mock_data.json"
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    images_to_download = []
    
    # Collecter toutes les URLs d'images
    for post in data['posts']:
        if post['featured_image']:
            images_to_download.append({
                'url': post['featured_image'],
                'filename': f"post_{post['slug']}_featured.jpg"
            })
        
        for idx, img_url in enumerate(post.get('gallery_images', [])):
            images_to_download.append({
                'url': img_url,
                'filename': f"post_{post['slug']}_gallery_{idx + 1}.jpg"
            })
    
    # Télécharger les images
    print(f"\n📥 Téléchargement de {len(images_to_download)} images...\n")
    
    success = 0
    for img_data in images_to_download:
        save_path = images_dir / img_data['filename']
        if download_image(img_data['url'], save_path):
            success += 1
    
    print(f"\n✅ {success}/{len(images_to_download)} images téléchargées avec succès!")
    print(f"📁 Dossier: {images_dir}")

if __name__ == "__main__":
    main()
