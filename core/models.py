from django.db import models

class Autor(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    biografia = models.TextField(blank=True)
    
    def __str__(self):
        return self.nome
      
class Post(models.Model):
    STATUS_CHOICES = (
        ('racunho', 'Rascunho'),
        ('publicado', 'Publicado'),
        ('arquivado', 'Arquivado'),
    )
    
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    data_publicacao = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='posts')
    
    def __str__(self):
        return self.titulo