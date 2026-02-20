"""
Blog models for ACT Blog
"""

from django.db import models
from django.utils import timezone
from wagtail.models import Page
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.search import index
from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock
from wagtail.images import get_image_model
from modelcluster.fields import ParentalKey
from modelcluster.contrib.taggit import ClusterTaggableManager
from taggit.models import TaggedItemBase


class BlogCategory(models.Model):
    """
    Blog Category Model
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Blog Category"
        verbose_name_plural = "Blog Categories"
        ordering = ['name']

    def __str__(self):
        return self.name


class BlogPageTag(TaggedItemBase):
    """
    Tag for blog posts
    """
    content_object = ParentalKey(
        'BlogPostPage',
        related_name='tagged_items',
        on_delete=models.CASCADE
    )


class BlogIndexPage(Page):
    """
    Blog Index Page - List all blog posts
    """
    intro = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel('intro'),
    ]

    def get_context(self, request):
        context = super().get_context(request)
        blogposts = self.get_children().live().order_by('-first_published_at')
        context['blogposts'] = blogposts
        return context


class BlogPostPage(Page):
    """
    Blog Post Page Model
    """
    # Basic fields
    date = models.DateField("Post date", default=timezone.now)
    intro = models.CharField(max_length=250, help_text="Introduction courte pour les listes")
    body = RichTextField(blank=True, help_text="Contenu principal de l'article")
    
    # Media fields
    featured_image = models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text="Image principale (upload direct)"
    )
    featured_image_url = models.URLField(
        blank=True,
        help_text="URL Cloudinary de l'image principale"
    )
    video_url = models.URLField(
        blank=True,
        help_text="URL YouTube de la vidéo (optionnel)"
    )
    
    # Metadata
    author_name = models.CharField(max_length=100, default="ACT Team")
    read_time = models.IntegerField(default=5, help_text="Temps de lecture en minutes")
    
    # Relations
    category = models.ForeignKey(
        BlogCategory,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='posts'
    )
    tags = ClusterTaggableManager(through=BlogPageTag, blank=True)
    
    # Search
    search_fields = Page.search_fields + [
        index.SearchField('intro'),
        index.SearchField('body'),
    ]

    # Admin panels
    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel('date'),
            FieldPanel('author_name'),
            FieldPanel('read_time'),
        ], heading="Métadonnées de l'article"),
        FieldPanel('category'),
        FieldPanel('tags'),
        FieldPanel('intro'),
        FieldPanel('body'),
        MultiFieldPanel([
            FieldPanel('featured_image'),
            FieldPanel('featured_image_url'),
            FieldPanel('video_url'),
        ], heading="Médias"),
    ]

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.title
