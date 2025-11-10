from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Post

def post_list(request):
    posts = Post.objects.filter(publicado=True)
    return render(request, "posts/post_list.html", {"posts": posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, publicado=True)
    return render(request, "posts/post_detail.html", {"post": post})

@login_required
def post_create(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo", "").strip()
        slug = request.POST.get("slug", "").strip()
        conteudo = request.POST.get("conteudo", "")
        publicado = bool(request.POST.get("publicado"))
        post = Post.objects.create(
            titulo=titulo, slug=slug, conteudo=conteudo, publicado=publicado,
            autor=request.user, data_postagem=timezone.now(),
        )
        return redirect("posts:detail", slug=post.slug)
    return render(request, "posts/post_form.html", {"title":"Novo post","values":{}})

@login_required
def post_update(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.user != post.autor and not request.user.is_staff:
        raise Http404()
    if request.method == "POST":
        post.titulo = request.POST.get("titulo", post.titulo)
        post.slug = request.POST.get("slug", post.slug)
        post.conteudo = request.POST.get("conteudo", post.conteudo)
        post.publicado = bool(request.POST.get("publicado"))
        post.save()
        return redirect("posts:detail", slug=post.slug)
    return render(request, "posts/post_form.html", {"title":"Editar post","values":post.__dict__})

@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.user != post.autor and not request.user.is_staff:
        raise Http404()
    if request.method == "POST":
        post.delete()
        return redirect("posts:list")
    return render(request, "posts/post_confirm_delete.html", {"post": post})

# Placeholders (parte 2/3)
def comment_create(*args, **kwargs): raise Http404()
def category_list(*args, **kwargs):  raise Http404()
def category_detail(*args, **kwargs):raise Http404()
