from django.db import models
from django.utils.text import slugify
import os


def upload_book_cover(instance, filename):
    base, ext = os.path.splitext(filename)
    return f"book_covers/{slugify(base)}{ext}"


class Book(models.Model):
    title_ru = models.CharField(max_length=255, verbose_name="Название книги (RU)", default="")
    title_kk = models.CharField(max_length=255, verbose_name="Название книги (KK)", blank=True, null=True)
    title_en = models.CharField(max_length=255, verbose_name="Название книги (EN)", blank=True, null=True)
    
    author = models.CharField(max_length=255, blank=True, null=True, verbose_name="Автор")
    
    description_ru = models.TextField(blank=True, null=True, verbose_name="Описание (RU)")
    description_kk = models.TextField(blank=True, null=True, verbose_name="Описание (KK)")
    description_en = models.TextField(blank=True, null=True, verbose_name="Описание (EN)")
    
    cover = models.ImageField(upload_to=upload_book_cover, blank=True, null=True, verbose_name="Обложка")
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def title(self):
        from django.utils import translation
        lang = translation.get_language()
        if lang == 'kk' and self.title_kk: return self.title_kk
        if lang == 'en' and self.title_en: return self.title_en
        return self.title_ru

    @property
    def description(self):
        from django.utils import translation
        lang = translation.get_language()
        if lang == 'kk' and self.description_kk: return self.description_kk
        if lang == 'en' and self.description_en: return self.description_en
        return self.description_ru

    def __str__(self):
        return self.title_ru


class Chapter(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="chapters")
    title_ru = models.CharField(max_length=255, verbose_name="Название главы (RU)", default="")
    title_kk = models.CharField(max_length=255, verbose_name="Название главы (KK)", blank=True, null=True)
    
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    @property
    def title(self):
        from django.utils import translation
        lang = translation.get_language()
        if lang == 'kk' and self.title_kk: return self.title_kk
        return self.title_ru

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.book.title_ru} - {self.title_ru}"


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

    # элементы обычно на одном языке (русском)
    content = models.TextField(verbose_name="Контент", default="")

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.chapter.title_ru} — блок {self.order}"
