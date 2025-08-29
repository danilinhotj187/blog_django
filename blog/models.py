from django.db import models
from django.contrib.auth.models import User

# Post (notícia ou artigo sobre o Santos)
class Post(models.Model):
    titulo = models.CharField(max_length=200)
    resumo = models.TextField(max_length=300, blank=True, help_text="Resumo curto da notícia")
    conteudo = models.TextField()
    imagem = models.ImageField(upload_to="posts/", blank=True, null=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    publicado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titulo
    
    class Meta:
        verbose_name_plural='Posts'
