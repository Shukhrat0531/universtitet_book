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
    list_display = ("title", "author")
    search_fields = ("title", "author")
    inlines = [ChapterInline]


@admin.register(Chapter)
class ChapterAdmin(SortableAdminBase, admin.ModelAdmin):
    list_display = ("title", "book", "order")
    list_filter = ("book",)
    search_fields = ("title", "book__title")
    inlines = [BookElementInline]
