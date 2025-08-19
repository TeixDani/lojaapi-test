from django.db import models

# Create your models here.
class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=200)
    imagem = models.ImageField(upload_to='produtos', blank=True, null=True)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)  # corrigido max_digits
    estoque = models.IntegerField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)  # corrigido 'forelgekey' para 'ForeignKey'
    promocao = models.BooleanField(default=False)
    data_criacao = models.DateTimeField(auto_now_add=True)  # corrigido DeleTimeField para DateTimeField

    def __str__(self):
        return self.nome

