from django.shortcuts import render, get_object_or_404
from .models import Book, Chapter


def book_list(request):
    books = Book.objects.all()
    return render(request, "book_list.html", {"books": books})


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    chapters = book.chapters.all()
    return render(request, "book_detail.html", {"book": book, "chapters": chapters})


def chapter_detail(request, chapter_id):
    chapter = get_object_or_404(Chapter, id=chapter_id)
    return render(request, "chapter_detail.html", {"chapter": chapter})
