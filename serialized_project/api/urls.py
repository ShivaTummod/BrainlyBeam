from django.urls import path
from .views import get_authors

urlpatterns = [
    path('authors/', get_authors, name='author-list'),
]
