from django.db import models
from django.utils.text import slugify
import os


def upload_book_cover(instance, filename):
    base, ext = os.path.splitext(filename)
    return f"book_covers/{slugify(base)}{ext}"


class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название книги")
    author = models.CharField(max_length=255, blank=True, null=True, verbose_name="Автор")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    cover = models.ImageField(upload_to=upload_book_cover, blank=True, null=True, verbose_name="Обложка")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Chapter(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="chapters")
    title = models.CharField(max_length=255, verbose_name="Название главы")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.book.title} - {self.title}"


class BookElement(models.Model):
    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.CASCADE,
        related_name="elements",
        null=True,
        blank=True,
        verbose_name="Глава",
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок", db_index=True)

    # одно поле с rich-text контентом (заголовки, текст, картинки — всё тут)
    content = models.TextField(verbose_name="Контент")

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.chapter.title} — блок {self.order}"
