# Modèles Wagtail CMS - ACT Blog Backend

## 📋 Architecture des Modèles

Ce fichier contient les définitions complètes des modèles Django/Wagtail pour le backend du blog ACT.

---

## 🗂️ Modèle: Author (Auteur)

```python
from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from cloudinary.models import CloudinaryField

class Author(models.Model):
    """Modèle pour les auteurs d'articles"""
    
    name = models.CharField(max_length=255, verbose_name="Nom complet")
    slug = models.SlugField(max_length=255, unique=True)
    avatar = CloudinaryField(
        'image',
        folder='blog/authors',
        blank=True,
        null=True,
        verbose_name="Photo de profil"
    )
    bio = RichTextField(
        blank=True,
        verbose_name="Biographie",
        help_text="Courte biographie de l'auteur"
    )
    role = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Rôle/Titre",
        help_text="Ex: Fondateur & CEO, CTO, etc."
    )
    email = models.EmailField(blank=True)
    linkedin = models.URLField(blank=True, verbose_name="LinkedIn")
    twitter = models.URLField(blank=True, verbose_name="Twitter/X")
    is_founder = models.BooleanField(
        default=False,
        verbose_name="Membre fondateur"
    )
    order = models.IntegerField(
        default=0,
        verbose_name="Ordre d'affichage"
    )
    
    panels = [
        FieldPanel('name'),
        FieldPanel('slug'),
        FieldPanel('avatar'),
        FieldPanel('bio'),
        FieldPanel('role'),
        FieldPanel('email'),
        FieldPanel('linkedin'),
        FieldPanel('twitter'),
        FieldPanel('is_founder'),
        FieldPanel('order'),
    ]
    
    class Meta:
        verbose_name = "Auteur"
        verbose_name_plural = "Auteurs"
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name
    
    @property
    def posts_count(self):
        """Nombre d'articles publiés par cet auteur"""
        return self.blog_posts.live().count()


# Créer les auteurs par défaut
FOUNDERS = [
    {
        'name': 'SOHIAB BAROUD',
        'slug': 'sohiab-baroud',
        'role': 'Fondateur & CEO',
        'bio': 'Visionnaire et leader, SOHIAB BAROUD a fondé Africa Centred Technology avec la mission de transformer les entreprises africaines en leaders technologiques mondiaux.',
        'is_founder': True,
        'order': 1,
    },
    {
        'name': 'MPIGA-ODOUMBA JESSE',
        'slug': 'mpiga-odoumba-jesse',
        'role': 'Membre fondateur',
        'bio': 'Co-créateur d\'ACT, engagé pour l\'innovation africaine et l\'impact technologique.',
        'is_founder': True,
        'order': 2,
    },
    {
        'name': 'Aldrin, Bruno Junior DJOUROBI OMANDA',
        'slug': 'aldrin-djourobi-omanda',
        'role': 'Membre fondateur',
        'bio': 'Expert en développement logiciel et architecture système.',
        'is_founder': True,
        'order': 3,
    },
    {
        'name': 'Elvis-Theo AKIEME OYONO',
        'slug': 'elvis-theo-akieme-oyono',
        'role': 'Membre fondateur',
        'bio': 'Spécialiste en solutions technologiques et innovation.',
        'is_founder': True,
        'order': 4,
    },
]
```

---

## 📂 Modèle: BlogCategory (Catégorie)

```python
from django.db import models
from wagtail.snippets.models import register_snippet
from wagtail.admin.panels import FieldPanel

@register_snippet
class BlogCategory(models.Model):
    """Catégories pour les articles de blog"""
    
    name = models.CharField(max_length=100, unique=True, verbose_name="Nom")
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(
        blank=True,
        verbose_name="Description",
        help_text="Description de la catégorie"
    )
    color = models.CharField(
        max_length=7,
        default="#F39C12",
        verbose_name="Couleur",
        help_text="Couleur hex (ex: #F39C12)"
    )
    icon = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="Icône",
        help_text="Nom de l'icône Lucide React (ex: brain, shopping-cart)"
    )
    order = models.IntegerField(
        default=0,
        verbose_name="Ordre d'affichage"
    )
    
    panels = [
        FieldPanel('name'),
        FieldPanel('slug'),
        FieldPanel('description'),
        FieldPanel('color'),
        FieldPanel('icon'),
        FieldPanel('order'),
    ]
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name
    
    @property
    def posts_count(self):
        """Nombre d'articles dans cette catégorie"""
        return self.blog_posts.live().count()


# Catégories par défaut
DEFAULT_CATEGORIES = [
    {'name': 'IA', 'slug': 'ia', 'color': '#F39C12', 'icon': 'brain', 'order': 1},
    {'name': 'E-commerce', 'slug': 'e-commerce', 'color': '#D35400', 'icon': 'shopping-cart', 'order': 2},
    {'name': 'SIG', 'slug': 'sig', 'color': '#1B3022', 'icon': 'map', 'order': 3},
    {'name': 'Média', 'slug': 'media', 'color': '#C0392B', 'icon': 'video', 'order': 4},
    {'name': 'FinTech', 'slug': 'fintech', 'color': '#27AE60', 'icon': 'dollar-sign', 'order': 5},
    {'name': 'Innovation', 'slug': 'innovation', 'color': '#3498DB', 'icon': 'lightbulb', 'order': 6},
    {'name': 'Sécurité', 'slug': 'securite', 'color': '#E74C3C', 'icon': 'shield', 'order': 7},
    {'name': 'Startups', 'slug': 'startups', 'color': '#9B59B6', 'icon': 'rocket', 'order': 8},
    {'name': 'Réalisations', 'slug': 'realisations', 'color': '#16A085', 'icon': 'award', 'order': 9},
]
```

---

## 🏷️ Modèle: BlogTag (Tag)

```python
from django.db import models
from wagtail.snippets.models import register_snippet
from wagtail.admin.panels import FieldPanel

@register_snippet
class BlogTag(models.Model):
    """Tags pour les articles de blog"""
    
    name = models.CharField(max_length=100, unique=True, verbose_name="Nom")
    slug = models.SlugField(max_length=100, unique=True)
    is_popular = models.BooleanField(
        default=False,
        verbose_name="Tag populaire",
        help_text="Afficher dans les tags populaires"
    )
    
    panels = [
        FieldPanel('name'),
        FieldPanel('slug'),
        FieldPanel('is_popular'),
    ]
    
    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Tags"
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def posts_count(self):
        """Nombre d'articles avec ce tag"""
        return self.blogpostpage_set.live().count()
```

---

## 📝 Modèle: BlogPostPage (Article)

```python
from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.search import index
from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock
from cloudinary.models import CloudinaryField
from modelcluster.fields import ParentalKey, ParentalManyToManyField
from modelcluster.contrib.taggit import ClusterTaggableManager
from taggit.models import TaggedItemBase

class BlogPostPage(Page):
    """Page d'article de blog"""
    
    # Champs de base
    excerpt = models.TextField(
        max_length=500,
        verbose_name="Extrait",
        help_text="Résumé court de l'article (max 500 caractères)"
    )
    featured_image = CloudinaryField(
        'image',
        folder='blog/featured',
        blank=True,
        null=True,
        verbose_name="Image à la une"
    )
    
    # Contenu
    body = StreamField([
        ('heading', blocks.CharBlock(classname="full title", icon="title")),
        ('paragraph', blocks.RichTextBlock(icon="pilcrow")),
        ('image', ImageChooserBlock(icon="image")),
        ('quote', blocks.BlockQuoteBlock(icon="openquote")),
        ('code', blocks.TextBlock(icon="code")),
        ('embed', blocks.URLBlock(icon="media")),
    ], use_json_field=True, blank=True)
    
    # Métadonnées
    author = models.ForeignKey(
        'Author',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='blog_posts',
        verbose_name="Auteur"
    )
    category = models.ForeignKey(
        'BlogCategory',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='blog_posts',
        verbose_name="Catégorie"
    )
    tags = ParentalManyToManyField(
        'BlogTag',
        blank=True,
        verbose_name="Tags"
    )
    
    # Médias
    video_url = models.URLField(
        blank=True,
        verbose_name="URL YouTube",
        help_text="Lien YouTube complet (ex: https://www.youtube.com/watch?v=dQw4w9WgXcQ)"
    )
    
    # Options
    featured = models.BooleanField(
        default=False,
        verbose_name="Article mis en avant",
        help_text="Afficher cet article dans les articles à la une"
    )
    read_time = models.IntegerField(
        default=5,
        verbose_name="Temps de lecture (minutes)",
        help_text="Calculé automatiquement ou saisie manuelle"
    )
    
    # Stats
    views_count = models.IntegerField(
        default=0,
        editable=False,
        verbose_name="Nombre de vues"
    )
    likes_count = models.IntegerField(
        default=0,
        editable=False,
        verbose_name="Nombre de likes"
    )
    shares_count = models.IntegerField(
        default=0,
        editable=False,
        verbose_name="Nombre de partages"
    )
    
    # SEO
    meta_title = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Meta Title",
        help_text="Titre pour les moteurs de recherche (max 100 caractères)"
    )
    meta_description = models.TextField(
        max_length=160,
        blank=True,
        verbose_name="Meta Description",
        help_text="Description pour les moteurs de recherche (max 160 caractères)"
    )
    
    # Panels de l'interface admin
    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel('author'),
            FieldPanel('category'),
            FieldPanel('tags'),
        ], heading="Classification"),
        
        FieldPanel('excerpt'),
        FieldPanel('featured_image'),
        FieldPanel('body'),
        
        MultiFieldPanel([
            FieldPanel('video_url'),
            InlinePanel('gallery_images', label="Images de galerie"),
        ], heading="Médias"),
        
        MultiFieldPanel([
            FieldPanel('featured'),
            FieldPanel('read_time'),
        ], heading="Options"),
    ]
    
    promote_panels = [
        MultiFieldPanel([
            FieldPanel('meta_title'),
            FieldPanel('meta_description'),
        ], heading="SEO"),
    ]
    
    # Index de recherche
    search_fields = Page.search_fields + [
        index.SearchField('excerpt'),
        index.SearchField('body'),
        index.FilterField('category'),
        index.FilterField('author'),
        index.FilterField('first_published_at'),
    ]
    
    class Meta:
        verbose_name = "Article de blog"
        verbose_name_plural = "Articles de blog"
    
    def save(self, *args, **kwargs):
        # Calculer le temps de lecture automatiquement
        if self.body:
            word_count = len(str(self.body).split())
            self.read_time = max(1, round(word_count / 200))  # 200 mots/minute
        
        # Auto-générer meta title si vide
        if not self.meta_title:
            self.meta_title = f"{self.title} - ACT Blog"
        
        # Auto-générer meta description si vide
        if not self.meta_description and self.excerpt:
            self.meta_description = self.excerpt[:160]
        
        super().save(*args, **kwargs)
    
    @property
    def related_posts(self):
        """Articles liés (même catégorie, max 3)"""
        return BlogPostPage.objects.live().filter(
            category=self.category
        ).exclude(id=self.id).order_by('-first_published_at')[:3]


class BlogPostGalleryImage(models.Model):
    """Images de galerie pour un article"""
    
    page = ParentalKey(
        BlogPostPage,
        on_delete=models.CASCADE,
        related_name='gallery_images'
    )
    image = CloudinaryField(
        'image',
        folder='blog/gallery',
        verbose_name="Image"
    )
    caption = models.CharField(
        max_length=250,
        blank=True,
        verbose_name="Légende"
    )
    order = models.IntegerField(
        default=0,
        verbose_name="Ordre"
    )
    
    panels = [
        FieldPanel('image'),
        FieldPanel('caption'),
        FieldPanel('order'),
    ]
    
    class Meta:
        ordering = ['order']
        verbose_name = "Image de galerie"
        verbose_name_plural = "Images de galerie"
```

---

## 📰 Modèle: NewsletterSubscriber

```python
from django.db import models
from wagtail.admin.panels import FieldPanel

class NewsletterSubscriber(models.Model):
    """Abonnés à la newsletter"""
    
    email = models.EmailField(unique=True, verbose_name="Email")
    first_name = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Prénom"
    )
    last_name = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Nom"
    )
    subscribed_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date d'inscription"
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Actif"
    )
    
    panels = [
        FieldPanel('email'),
        FieldPanel('first_name'),
        FieldPanel('last_name'),
        FieldPanel('is_active'),
    ]
    
    class Meta:
        verbose_name = "Abonné newsletter"
        verbose_name_plural = "Abonnés newsletter"
        ordering = ['-subscribed_at']
    
    def __str__(self):
        return self.email
```

---

## 🏠 Modèle: BlogIndexPage

```python
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel

class BlogIndexPage(Page):
    """Page d'index du blog (liste des articles)"""
    
    intro = RichTextField(
        blank=True,
        verbose_name="Introduction",
        help_text="Texte d'introduction pour la page blog"
    )
    
    content_panels = Page.content_panels + [
        FieldPanel('intro'),
    ]
    
    # Limiter à une seule instance
    max_count = 1
    
    def get_context(self, request):
        context = super().get_context(request)
        
        # Récupérer tous les articles publiés
        blog_posts = BlogPostPage.objects.live().order_by('-first_published_at')
        
        context['blog_posts'] = blog_posts
        context['categories'] = BlogCategory.objects.all()
        context['popular_tags'] = BlogTag.objects.filter(is_popular=True)
        
        return context
    
    class Meta:
        verbose_name = "Index du blog"
```

---

## 🔧 Commandes de Gestion Django

### create_default_categories.py
```python
# blog/management/commands/create_default_categories.py
from django.core.management.base import BaseCommand
from blog.models import BlogCategory, DEFAULT_CATEGORIES

class Command(BaseCommand):
    help = 'Créer les catégories par défaut'

    def handle(self, *args, **options):
        for cat_data in DEFAULT_CATEGORIES:
            category, created = BlogCategory.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Catégorie créée: {category.name}')
                )
            else:
                self.stdout.write(f'Catégorie existe déjà: {category.name}')
```

### import_authors.py
```python
# blog/management/commands/import_authors.py
from django.core.management.base import BaseCommand
from blog.models import Author, FOUNDERS

class Command(BaseCommand):
    help = 'Importer les auteurs fondateurs'

    def handle(self, *args, **options):
        for author_data in FOUNDERS:
            author, created = Author.objects.get_or_create(
                slug=author_data['slug'],
                defaults=author_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Auteur créé: {author.name}')
                )
            else:
                self.stdout.write(f'Auteur existe déjà: {author.name}')
```

---

**Documentation créée le:** 17 février 2026  
**Projet:** Africa Centred Technology - Blog Backend
