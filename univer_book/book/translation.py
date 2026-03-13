from modeltranslation.translator import register, TranslationOptions
from .models import Book, Chapter, BookElement

@register(Book)
class BookTranslationOptions(TranslationOptions):
    fields = ('title', 'description',)

@register(Chapter)
class ChapterTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(BookElement)
class BookElementTranslationOptions(TranslationOptions):
    fields = ('content',)
