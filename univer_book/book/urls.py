from django.urls import path
from . import views

urlpatterns = [
    path("", views.book_list, name="book_list"),
    path("book/<int:book_id>/", views.book_detail, name="book_detail"),
    path("chapter/<int:chapter_id>/", views.chapter_detail, name="chapter_detail"),
]
