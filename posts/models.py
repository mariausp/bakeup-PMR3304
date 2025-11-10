from django.conf import settings
from django.db import models
from django.utils import timezone

class Post(models.Model):
    titulo = models.CharField("Título", max_length=200)
    slug = models.SlugField(unique=True)
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts")
    conteudo = models.TextField("Conteúdo (HTML)")  # será renderizado com |safe
    data_postagem = models.DateTimeField("Data de postagem", default=timezone.now)
    publicado = models.BooleanField(default=True)

    class Meta:
        ordering = ["-data_postagem"]

    def __str__(self):
        return self.titulo
