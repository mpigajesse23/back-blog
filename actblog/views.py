from django.shortcuts import redirect

def home_redirect(request):
    '''Rediriger la page d accueil vers Wagtail admin'''
    return redirect('/wagtail-admin/')
