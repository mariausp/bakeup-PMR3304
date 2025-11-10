from django.urls import path
from . import views

urlpatterns = [
    path("", views.post_list, name="list"),
    path("novo/", views.post_create, name="create"),
    path("<slug:slug>/", views.post_detail, name="detail"),
    path("<slug:slug>/editar/", views.post_update, name="update"),
    path("<slug:slug>/remover/", views.post_delete, name="delete"),

    # Parte 2 (Comentários) – só funcionarão quando você criar o branch comments
    path("<slug:slug>/comentar/", views.comment_create, name="comment_create"),
    # Parte 3 (Categorias) – só depois do branch categories
    path("categorias/", views.category_list, name="categories"),
    path("categorias/<slug:slug>/", views.category_detail, name="category_detail"),
]
