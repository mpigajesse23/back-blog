"""
URL configuration for ACT Blog
"""

from django.conf import settings
from django.urls import include, path
from django.contrib import admin
from django.shortcuts import redirect

from wagtail.admin import urls as wagtailadmin_urls
from wagtail import urls as wagtail_urls
from wagtail.documents import urls as wagtaildocs_urls

from search import views as search_views


def home_redirect(request):
    """Rediriger la page d'accueil vers Wagtail admin"""
    return redirect('/wagtail-admin/')


urlpatterns = [
    path('', home_redirect, name='home'),  # Redirection page d'accueil
    path("admin/", admin.site.urls),
    path("wagtail-admin/", include(wagtailadmin_urls)),
    path("documents/", include(wagtaildocs_urls)),
    path("search/", search_views.search, name="search"),
    
    # API endpoints
    path("api/v1/", include("blog.api_urls")),
]


if settings.DEBUG:
    from django.conf.urls.static import static
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    # Serve static and media files from development server
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Commenté car on utilise la redirection maintenant
# urlpatterns = urlpatterns + [
#     path("", include(wagtail_urls)),
# ]
