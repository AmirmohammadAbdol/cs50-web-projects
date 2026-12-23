from django.urls import path

from . import views

urlpatterns = [
    path("wiki/", views.index, name="index"),
    path("wiki/<str:title>/", views.entry, name="entry"),
    path("wiki/search", views.search, name="search"),
    path("wiki/newpage", views.newpage, name="newpage"),
    path("wiki/edit", views.edit, name="edit"),
    path("wiki/save", views.save, name="save"),
    path("wiki/random_entry", views.random_entry, name="random_entry")
]
