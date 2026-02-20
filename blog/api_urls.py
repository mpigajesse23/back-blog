"""
API URLs for Blog app
"""

from django.urls import path
from . import api_views

app_name = 'blog_api'

urlpatterns = [
    # Blog Posts
    path('blog/posts/', api_views.BlogPostListView.as_view(), name='post-list'),
    path('blog/posts/<int:pk>/', api_views.BlogPostDetailView.as_view(), name='post-detail'),
    path('blog/posts/slug/<slug:slug>/', api_views.BlogPostBySlugView.as_view(), name='post-by-slug'),
    
    # Categories
    path('blog/categories/', api_views.BlogCategoryListView.as_view(), name='category-list'),
    path('blog/categories/<int:pk>/', api_views.BlogCategoryDetailView.as_view(), name='category-detail'),
    
    # Tags
    path('blog/tags/', api_views.BlogTagListView.as_view(), name='tag-list'),
    
    # Authors
    path('blog/authors/', api_views.AuthorListView.as_view(), name='author-list'),
    path('blog/authors/<int:pk>/', api_views.AuthorDetailView.as_view(), name='author-detail'),
]
