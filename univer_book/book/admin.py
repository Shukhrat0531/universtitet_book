from django.contrib import admin
from adminsortable2.admin import SortableInlineAdminMixin, SortableAdminBase
from django_summernote.admin import SummernoteModelAdminMixin
from .models import Book, Chapter, BookElement


class BookElementInline(SortableInlineAdminMixin, SummernoteModelAdminMixin, admin.TabularInline):
    model = BookElement
    extra = 1
    summernote_fields = ("content",)  

class ChapterInline(SortableInlineAdminMixin, admin.TabularInline):
    model = Chapter
    extra = 1


@admin.register(Book)
class BookAdmin(SortableAdminBase, admin.ModelAdmin):
    list_display = ("title_ru", "author")
    search_fields = ("title_ru", "title_kk", "title_en", "author")
    fieldsets = (
        ("Русский", {"fields": ("title_ru", "description_ru")}),
        ("Казахский", {"fields": ("title_kk", "description_kk")}),
        ("English", {"fields": ("title_en", "description_en")}),
        ("Дополнительно", {"fields": ("author", "cover")}),
    )
    inlines = [ChapterInline]


@admin.register(Chapter)
class ChapterAdmin(SortableAdminBase, admin.ModelAdmin):
    list_display = ("title_ru", "book", "order")
    list_filter = ("book",)
    search_fields = ("title_ru", "title_kk", "book__title_ru")
    fieldsets = (
        ("Основная информация", {"fields": ("book", "order")}),
        ("Русский", {"fields": ("title_ru",)}),
        ("Казахский", {"fields": ("title_kk",)}),
    )
    inlines = [BookElementInline]
