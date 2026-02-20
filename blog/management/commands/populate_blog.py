"""
Management command pour peupler la base de données blog avec des données de test
Usage: python manage.py populate_blog
"""

import json
from pathlib import Path
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify
from wagtail.models import Page
from blog.models import BlogCategory, BlogPostPage, BlogIndexPage
from taggit.models import Tag


class Command(BaseCommand):
    help = 'Peupler la base de données blog avec des données de test'

    def handle(self, *args, **options):
        self.stdout.write('='*60)
        self.stdout.write(' POPULATION DE LA BASE DE DONNÉES BLOG')
        self.stdout.write('='*60 + '\n')

        # Charger les données JSON
        json_file = Path(__file__).parent.parent.parent.parent / 'scripts' / 'blog_mock_data.json'
        
        if not json_file.exists():
            self.stdout.write(self.style.ERROR(f'Fichier non trouvé: {json_file}'))
            return

        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        self.stdout.write(f'Données chargées:')
        self.stdout.write(f'  ✓ {len(data.get("categories", []))} catégories')
        self.stdout.write(f'  ✓ {len(data.get("tags", []))} tags')
        self.stdout.write(f'  ✓ {len(data.get("posts", []))} articles\n')

        # Obtenir la page index du blog
        try:
            blog_index = BlogIndexPage.objects.first()
            if not blog_index:
                self.stdout.write(self.style.ERROR('✗ BlogIndexPage non trouvée!'))
                self.stdout.write('Lancez d''abord: python manage.py create_blog_index')
                return
            else:
                self.stdout.write(self.style.SUCCESS(f'✓ BlogIndexPage trouvée: "{blog_index.title}" (ID: {blog_index.id})'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Erreur récupération BlogIndexPage: {e}'))
            return

        # Créer les catégories
        self.stdout.write('\n📁 Création des catégories...')
        categories_map = {}
        for cat_data in data.get('categories', []):
            # Supporter les catégories en string ou en dict
            if isinstance(cat_data, str):
                cat_name = cat_data
                cat_slug = slugify(cat_data)
            else:
                cat_name = cat_data.get('name')
                cat_slug = cat_data.get('slug', slugify(cat_name))

            category, created = BlogCategory.objects.get_or_create(
                name=cat_name,
                defaults={'slug': cat_slug}
            )
            categories_map[cat_name] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {category.name} créée'))
            else:
                self.stdout.write(f'  ℹ️  {category.name} existe déjà')

        # Créer les tags
        self.stdout.write('\n🏷️  Création des tags...')
        tags_map = {}
        for tag_name in data.get('tags', []):
            tag, created = Tag.objects.get_or_create(name=tag_name)
            tags_map[tag_name] = tag
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(tags_map)} tags créés/récupérés'))

        # Créer les articles
        self.stdout.write('\n📝 Création des articles...')
        created_count = 0
        for post_data in data.get('posts', []):
            # Vérifier si l'article existe déjà
            if BlogPostPage.objects.filter(slug=post_data['slug']).exists():
                self.stdout.write(f'  ℹ️  Article "{post_data["title"]}" existe déjà')
                continue

            try:
                # Créer l'article en tant que page Wagtail
                post = BlogPostPage(
                    title=post_data['title'],
                    slug=post_data['slug'],
                    intro=post_data['excerpt'],
                    body=post_data['content'],
                    featured_image_url=post_data.get('featured_image', ''),
                    author_name=post_data.get('author', 'ACT Team'),
                    category=categories_map.get(post_data.get('category')),
                    read_time=post_data.get('read_time', 5),
                    date=timezone.now(),
                    live=True,
                    show_in_menus=False,
                )

                # Debug
                if blog_index is None:
                    raise Exception("blog_index est None!")
                
                # Recharger blog_index depuis la DB pour éviter les problèmes
                blog_index = BlogIndexPage.objects.get(id=blog_index.id)
                
                # Ajouter comme enfant de BlogIndexPage
                blog_index.add_child(instance=post)
                
                # Ajouter les tags
                for tag_name in post_data.get('tags', []):
                    if tag_name in tags_map:
                        post.tags.add(tag_name)

                # Publier l'article
                revision = post.save_revision()
                revision.publish()

                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'  ✓ "{post.title}" créé et publié'))
                
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  ✗ Erreur création "{post_data["title"]}": {e}'))
                import traceback
                traceback.print_exc()

        # Résumé
        self.stdout.write('\n' + '='*60)
        self.stdout.write(' RÉSUMÉ')
        self.stdout.write('='*60)
        self.stdout.write(self.style.SUCCESS(f'✓ Catégories: {len(categories_map)}'))
        self.stdout.write(self.style.SUCCESS(f'✓ Tags: {len(tags_map)}'))
        self.stdout.write(self.style.SUCCESS(f'✓ Articles créés: {created_count}/{len(data.get("posts", []))}'))
        self.stdout.write('='*60 + '\n')

        self.stdout.write(self.style.SUCCESS('Population terminée avec succès! 🎉'))
        self.stdout.write(f'\nAccédez à Wagtail admin: http://127.0.0.1:8000/wagtail-admin/')
        self.stdout.write(f'Vérifiez l\'API: http://127.0.0.1:8000/api/v1/blog/posts/')
