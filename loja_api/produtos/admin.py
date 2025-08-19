from django.contrib import admin
from .models import Categoria, Produto
from django.utils.html import format_html



from django.contrib import admin
from .models import Produto

admin.site.register(Produto)

# Register your models here.
(admin.register(Categoria))
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nome",)

(admin.register(Produto))
class ProdutoAdmin(admin.ModelAdmin):
    list_display = {
        "nome",
        "categoria",
        "preco",
        "promocao",
        "imagem_preview",
        "data_criacao"
    }

list_filter = ("categoria", "promocao")
search_fields = ("nome", "descricao")