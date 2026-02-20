# Guide de Configuration Backend - ACT Blog (Wagtail)

## 🚀 Configuration Initiale

### 1. Structure du Projet Django

```bash
cd D:\Africa-Centred-Technology-ACT-\back-blog

# Créer le projet Django avec Wagtail
wagtail start actblog .

# Créer l'app blog
python manage.py startapp blog
```

### 2. Installation des Dépendances

Créer `requirements.txt`:

```txt
Django==5.0.2
wagtail==6.0.1
djangorestframework==3.14.0
django-cors-headers==4.3.1
cloudinary==1.38.0
python-dotenv==1.0.1
psycopg2-binary==2.9.9
gunicorn==21.2.0
whitenoise==6.6.0
django-filter==24.1
```

Installer:
```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration Django Settings

### actblog/settings/base.py

```python
import os
from pathlib import Path
from dotenv import load_dotenv
import cloudinary
import cloudinary.uploader
import cloudinary.api

# Load environment variables
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')

DEBUG = os.getenv('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# Application definition
INSTALLED_APPS = [
    'blog',  # Notre app blog
    
    'wagtail.contrib.forms',
    'wagtail.contrib.redirects',
    'wagtail.embeds',
    'wagtail.sites',
    'wagtail.users',
    'wagtail.snippets',
    'wagtail.documents',
    'wagtail.images',
    'wagtail.search',
    'wagtail.admin',
    'wagtail',
    
    'modelcluster',
    'taggit',
    
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # REST Framework
    'rest_framework',
    'corsheaders',
    
    # Cloudinary
    'cloudinary',
]

MIDDLEWARE = [
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # CORS avant CommonMiddleware
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    
    'wagtail.contrib.redirects.middleware.RedirectMiddleware',
]

ROOT_URLCONF = 'actblog.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            os.path.join(BASE_DIR, 'templates'),
        ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'actblog.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Casablanca'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Wagtail settings
WAGTAIL_SITE_NAME = 'ACT Blog'
WAGTAIL_I18N_ENABLED = True
WAGTAIL_CONTENT_LANGUAGES = LANGUAGES = [
    ('fr', 'Français'),
]

# Base URL to use when referring to full URLs within the Wagtail admin backend
WAGTAILADMIN_BASE_URL = 'http://localhost:8000'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# CORS Settings
CORS_ALLOWED_ORIGINS = os.getenv(
    'CORS_ALLOWED_ORIGINS',
    'http://localhost:3000,http://localhost:3001'
).split(',')

CORS_ALLOW_CREDENTIALS = True

# REST Framework Settings
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
}

# Cloudinary Configuration
cloudinary.config(
    cloud_name=os.getenv('CLOUDINARY_CLOUD_NAME', 'dbxlgjplu'),
    api_key=os.getenv('CLOUDINARY_API_KEY', '962446733367741'),
    api_secret=os.getenv('CLOUDINARY_API_SECRET', 'JQ2FWhwZGS9zb_DW02j-Q5Dgobc'),
    secure=True
)

# Email Configuration (pour newsletter)
EMAIL_BACKEND = os.getenv('EMAIL_BACKEND', 'django.core.mail.backends.console.EmailBackend')
EMAIL_HOST = os.getenv('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.getenv('EMAIL_PORT', '587'))
EMAIL_USE_TLS = os.getenv('EMAIL_USE_TLS', 'True') == 'True'
EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', '')
DEFAULT_FROM_EMAIL = os.getenv('DEFAULT_FROM_EMAIL', 'hello@reallygreatsite.com')
```

---

## 🔌 Configuration des URLs

### actblog/urls.py

```python
from django.conf import settings
from django.urls import path, include, re_path
from django.contrib import admin

from wagtail.admin import urls as wagtailadmin_urls
from wagtail import urls as wagtail_urls
from wagtail.documents import urls as wagtaildocs_urls

from blog.api import api_router

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('admin/', include(wagtailadmin_urls)),
    path('documents/', include(wagtaildocs_urls)),
    
    # API endpoints
    path('api/v1/', include(api_router.urls)),
    
    # Wagtail pages (doit être en dernier)
    re_path(r'', include(wagtail_urls)),
]

if settings.DEBUG:
    from django.conf.urls.static import static
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    # Serve static and media files from development server
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## 🌐 Configuration API (DRF)

### blog/serializers.py

```python
from rest_framework import serializers
from .models import BlogPostPage, Author, BlogCategory, BlogTag, NewsletterSubscriber

class AuthorSerializer(serializers.ModelSerializer):
    posts_count = serializers.IntegerField(read_only=True)
    avatar_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Author
        fields = [
            'id', 'name', 'slug', 'avatar_url', 'bio', 'role',
            'linkedin', 'twitter', 'posts_count', 'is_founder'
        ]
    
    def get_avatar_url(self, obj):
        if obj.avatar:
            return obj.avatar.url
        return None


class CategorySerializer(serializers.ModelSerializer):
    posts_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = BlogCategory
        fields = ['id', 'name', 'slug', 'description', 'color', 'icon', 'posts_count', 'order']


class TagSerializer(serializers.ModelSerializer):
    posts_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = BlogTag
        fields = ['id', 'name', 'slug', 'posts_count', 'is_popular']


class BlogPostListSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    featured_image_url = serializers.SerializerMethodField()
    published_date = serializers.DateTimeField(source='first_published_at', read_only=True)
    
    class Meta:
        model = BlogPostPage
        fields = [
            'id', 'title', 'slug', 'excerpt', 'featured_image_url',
            'author', 'published_date', 'read_time', 'category', 'tags',
            'featured', 'video_url', 'views_count', 'likes_count',
            'created_at', 'updated_at'
        ]
    
    def get_featured_image_url(self, obj):
        if obj.featured_image:
            return obj.featured_image.url
        return None


class BlogPostDetailSerializer(BlogPostListSerializer):
    related_posts = BlogPostListSerializer(many=True, read_only=True)
    gallery_images = serializers.SerializerMethodField()
    content = serializers.SerializerMethodField()
    
    class Meta(BlogPostListSerializer.Meta):
        fields = BlogPostListSerializer.Meta.fields + [
            'content', 'gallery_images', 'related_posts',
            'meta_title', 'meta_description'
        ]
    
    def get_content(self, obj):
        # Convertir StreamField en HTML
        return str(obj.body)
    
    def get_gallery_images(self, obj):
        return [
            {
                'id': img.id,
                'image': img.image.url if img.image else None,
                'caption': img.caption,
                'order': img.order
            }
            for img in obj.gallery_images.all()
        ]


class NewsletterSubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscriber
        fields = ['email', 'first_name', 'last_name']
    
    def create(self, validated_data):
        subscriber, created = NewsletterSubscriber.objects.get_or_create(
            email=validated_data['email'],
            defaults=validated_data
        )
        if not created and not subscriber.is_active:
            subscriber.is_active = True
            subscriber.save()
        return subscriber
```

### blog/api.py

```python
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.routers import DefaultRouter
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q

from .models import BlogPostPage, Author, BlogCategory, BlogTag, NewsletterSubscriber
from .serializers import (
    BlogPostListSerializer,
    BlogPostDetailSerializer,
    AuthorSerializer,
    CategorySerializer,
    TagSerializer,
    NewsletterSubscriberSerializer
)


class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    """API ViewSet pour les articles de blog"""
    
    queryset = BlogPostPage.objects.live().order_by('-first_published_at')
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category__slug', 'author__slug', 'featured']
    search_fields = ['title', 'excerpt', 'body']
    ordering_fields = ['first_published_at', 'views_count', 'likes_count']
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return BlogPostDetailSerializer
        return BlogPostListSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtrer par tag
        tag = self.request.query_params.get('tag', None)
        if tag:
            queryset = queryset.filter(tags__slug=tag)
        
        return queryset
    
    @action(detail=True, methods=['post'])
    def stats(self, request, slug=None):
        """Enregistrer une action (view, like, share)"""
        post = self.get_object()
        action_type = request.data.get('action', 'view')
        
        if action_type == 'view':
            post.views_count += 1
        elif action_type == 'like':
            post.likes_count += 1
        elif action_type == 'share':
            post.shares_count += 1
        
        post.save()
        
        return Response({
            'success': True,
            'views_count': post.views_count,
            'likes_count': post.likes_count,
            'shares_count': post.shares_count
        })


class AuthorViewSet(viewsets.ReadOnlyModelViewSet):
    """API ViewSet pour les auteurs"""
    
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    lookup_field = 'slug'


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """API ViewSet pour les catégories"""
    
    queryset = BlogCategory.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    """API ViewSet pour les tags"""
    
    queryset = BlogTag.objects.all()
    serializer_class = TagSerializer
    lookup_field = 'slug'
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtrer tags populaires
        popular = self.request.query_params.get('popular', None)
        if popular and popular.lower() == 'true':
            queryset = queryset.filter(is_popular=True)
        
        return queryset


class NewsletterViewSet(viewsets.GenericViewSet):
    """API ViewSet pour la newsletter"""
    
    serializer_class = NewsletterSubscriberSerializer
    
    @action(detail=False, methods=['post'])
    def subscribe(self, request):
        """Inscription à la newsletter"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'success': True,
            'message': 'Merci ! Vous êtes maintenant inscrit à notre newsletter.',
            'email': serializer.data['email']
        }, status=status.HTTP_201_CREATED)


# Router
api_router = DefaultRouter()
api_router.register(r'blog/posts', BlogPostViewSet, basename='blogpost')
api_router.register(r'blog/authors', AuthorViewSet, basename='author')
api_router.register(r'blog/categories', CategoryViewSet, basename='category')
api_router.register(r'blog/tags', TagViewSet, basename='tag')
api_router.register(r'blog/newsletter', NewsletterViewSet, basename='newsletter')
```

---

## 📝 Commandes de Démarrage

```bash
# 1. Appliquer les migrations
python manage.py makemigrations
python manage.py migrate

# 2. Créer un superuser
python manage.py createsuperuser

# 3. Créer les catégories par défaut
python manage.py create_default_categories

# 4. Importer les auteurs fondateurs
python manage.py import_authors

# 5. Lancer le serveur
python manage.py runserver
```

---

## 🧪 Tester les APIs

```bash
# Liste des articles
curl http://localhost:8000/api/v1/blog/posts/

# Détail d'un article
curl http://localhost:8000/api/v1/blog/posts/systeme-rag-multi-sources/

# Catégories
curl http://localhost:8000/api/v1/blog/categories/

# Tags populaires
curl http://localhost:8000/api/v1/blog/tags/?popular=true

# S'inscrire à la newsletter
curl -X POST http://localhost:8000/api/v1/blog/newsletter/subscribe/ \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "first_name": "Test"}'
```

---

## 📚 Accès Admin Wagtail

```
URL: http://localhost:8000/admin/
```

**Fonctionnalités disponibles:**
- ✅ Créer/éditer des articles
- ✅ Gérer les catégories et tags
- ✅ Upload d'images vers Cloudinary
- ✅ Gestion des auteurs
- ✅ Newsletter subscribers
- ✅ Preview avant publication

---

**Documentation créée le:** 17 février 2026  
**Équipe:** Africa Centred Technology (ACT)
