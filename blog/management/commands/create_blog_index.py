"""
Management command pour créer la page BlogIndexPage
Usage: python manage.py create_blog_index
"""

from django.core.management.base import BaseCommand
from wagtail.models import Page, Site
from blog.models import BlogIndexPage


class Command(BaseCommand):
    help = 'Créer la page Blog Index sous la racine'

    def handle(self, *args, **options):
        self.stdout.write('='*60)
        self.stdout.write(' CRÉATION DE LA PAGE BLOG INDEX')
        self.stdout.write('='*60 + '\n')

        # Vérifier si BlogIndexPage existe déjà
        if BlogIndexPage.objects.exists():
            blog_index = BlogIndexPage.objects.first()
            self.stdout.write(self.style.SUCCESS(f'✓ BlogIndexPage existe déjà: "{blog_index.title}"'))
            self.stdout.write(f'  ID: {blog_index.id}')
            self.stdout.write(f'  Slug: {blog_index.slug}')
            self.stdout.write(f'  URL: {blog_index.url}')
            return

        # Obtenir la page racine (Home)
        try:
            # Essayer d'obtenir la page racine du site par défaut
            site = Site.objects.get(is_default_site=True)
            root_page = site.root_page
            self.stdout.write(f'✓ Page racine trouvée: "{root_page.title}" (ID: {root_page.id})')
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Erreur récupération page racine: {e}'))
            return

        # Créer BlogIndexPage
        try:
            blog_index = BlogIndexPage(
                title="Blog",
                slug="blog",
                intro="Découvrez les dernières actualités et innovations d'Africa Centred Technology",
                show_in_menus=True,
                live=True,
            )
            
            # Ajouter comme enfant de la racine
            root_page.add_child(instance=blog_index)
            
            # Publier
            revision = blog_index.save_revision()
            revision.publish()
            
            self.stdout.write(self.style.SUCCESS(f'\n✓ BlogIndexPage créée avec succès!'))
            self.stdout.write(f'  Titre: {blog_index.title}')
            self.stdout.write(f'  ID: {blog_index.id}')
            self.stdout.write(f'  Slug: {blog_index.slug}')
            self.stdout.write(f'  URL: {blog_index.url}')
            self.stdout.write(f'\n✓ Vous pouvez maintenant lancer: python manage.py populate_blog')
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Erreur création BlogIndexPage: {e}'))
            import traceback
            traceback.print_exc()

        self.stdout.write('\n' + '='*60)
