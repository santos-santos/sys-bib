from django.db import models
from categorias.models import Categoria
from django.conf import settings
from django.utils import timezone

STATUS_EXEMPLAR = [
    ("disponivel","Disponível"),
    ("emprestado", "Emprestado"),
    ("manutencao","Manutençao"),
]

class Livro(models.Model):
    titulo= models.CharField(
        verbose_name= 'titulo do livro',     
        max_length=200
    )
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT, 
    )
    descricao = models.TextField(
        verbose_name='descrição do livro'
    )
    data_publicacao = models.DateField(
        verbose_name='data da publicação'
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
    ) 
    estoque = models.PositiveIntegerField(
        default=0,
        verbose_name="Quantidade em estoque"
    )
    def __str__(self):
        return f'{self.id} - {self.titulo} - {self.autor}'

class Emprestimo(models.Model):
    livro = models.ForeignKey(
        Livro,
        on_delete=models.CASCADE,
        related_name="emprestimo"

    )
    cliente = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    data_emprestimo = models.DateField(
        default = timezone.now
    )
    data_devolucao = models.DateField(
      null = True,
      blank= True  
    )
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.livro.titulo} - {self.Cliente.get_full_name()}"