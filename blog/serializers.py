"""
Serializers for Blog API
"""

from rest_framework import serializers
from .models import BlogPostPage, BlogCategory


class BlogCategorySerializer(serializers.ModelSerializer):
    """
    Serializer pour les catégories de blog
    """
    class Meta:
        model = BlogCategory
        fields = ['id', 'name', 'slug', 'description', 'created_at']


class BlogPostSerializer(serializers.ModelSerializer):
    """
    Serializer pour la liste des articles
    """
    category_name = serializers.CharField(source='category.name', read_only=True)
    tags_list = serializers.SerializerMethodField()
    url = serializers.SerializerMethodField()

    class Meta:
        model = BlogPostPage
        fields = [
            'id',
            'title',
            'slug',
            'date',
            'intro',
            'featured_image_url',
            'author_name',
            'read_time',
            'category_name',
            'tags_list',
            'url',
            'first_published_at',
        ]

    def get_tags_list(self, obj):
        return [tag.name for tag in obj.tags.all()]

    def get_url(self, obj):
        return obj.url


class BlogPostDetailSerializer(serializers.ModelSerializer):
    """
    Serializer détaillé pour un article
    """
    category = BlogCategorySerializer(read_only=True)
    tags_list = serializers.SerializerMethodField()
    url = serializers.SerializerMethodField()
    parent_url = serializers.SerializerMethodField()

    class Meta:
        model = BlogPostPage
        fields = [
            'id',
            'title',
            'slug',
            'date',
            'intro',
            'body',
            'featured_image_url',
            'video_url',
            'author_name',
            'read_time',
            'category',
            'tags_list',
            'url',
            'parent_url',
            'first_published_at',
            'last_published_at',
        ]

    def get_tags_list(self, obj):
        return [tag.name for tag in obj.tags.all()]

    def get_url(self, obj):
        return obj.url

    def get_parent_url(self, obj):
        if obj.get_parent():
            return obj.get_parent().url
        return None
