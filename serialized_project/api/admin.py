from django.contrib import admin

# Register your models here.
from api.models import Author, Book, Review

a1 = Author.objects.create(name="J.K. Rowling", bio="Author of Harry Potter")
b1 = Book.objects.create(title="Harry Potter and the Philosopher's Stone", published_year=1997, author=a1)
Review.objects.create(book=b1, reviewer="Alice", rating=5, comment="Fantastic book!")
Review.objects.create(book=b1, reviewer="Bob", rating=4, comment="Great story.")
