"""
API Views for Blog app
"""

from rest_framework import generics, filters
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend

from .models import BlogPostPage, BlogCategory
from .serializers import (
    BlogPostSerializer,
    BlogPostDetailSerializer,
    BlogCategorySerializer,
)


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class BlogPostListView(generics.ListAPIView):
    """
    GET /api/v1/blog/posts/
    Liste tous les articles de blog publiés
    """
    queryset = BlogPostPage.objects.live().order_by('-date')
    serializer_class = BlogPostSerializer
    pagination_class = StandardPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'author_name']
    search_fields = ['title', 'intro', 'body']
    ordering_fields = ['date', 'title']


class BlogPostDetailView(generics.RetrieveAPIView):
    """
    GET /api/v1/blog/posts/{id}/
    Détails d'un article spécifique
    """
    queryset = BlogPostPage.objects.live()
    serializer_class = BlogPostDetailSerializer


class BlogPostBySlugView(generics.RetrieveAPIView):
    """
    GET /api/v1/blog/posts/slug/{slug}/
    Récupérer un article par son slug
    """
    queryset = BlogPostPage.objects.live()
    serializer_class = BlogPostDetailSerializer
    lookup_field = 'slug'


class BlogCategoryListView(generics.ListAPIView):
    """
    GET /api/v1/blog/categories/
    Liste toutes les catégories
    """
    queryset = BlogCategory.objects.all()
    serializer_class = BlogCategorySerializer
    pagination_class = StandardPagination


class BlogCategoryDetailView(generics.RetrieveAPIView):
    """
    GET /api/v1/blog/categories/{id}/
    Détails d'une catégorie
    """
    queryset = BlogCategory.objects.all()
    serializer_class = BlogCategorySerializer


class BlogTagListView(generics.ListAPIView):
    """
    GET /api/v1/blog/tags/
    Liste tous les tags
    """
    from taggit.models import Tag
    queryset = Tag.objects.all()
    serializer_class = BlogCategorySerializer  # Use same serializer for now
    pagination_class = StandardPagination


# Author endpoints removed - author_name is now a simple field
class AuthorListView(generics.ListAPIView):
    """Placeholder - Authors are stored as author_name field"""
    queryset = BlogPostPage.objects.none()
    serializer_class = BlogPostSerializer


class AuthorDetailView(generics.RetrieveAPIView):
    """Placeholder - Authors are stored as author_name field"""
    queryset = BlogPostPage.objects.none()
    serializer_class = BlogPostSerializer
