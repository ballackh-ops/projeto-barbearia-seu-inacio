from django.contrib import admin
from .models import Postagem, Servico, Produto, Aviso, Mensagem

@admin.register(Postagem)
class PostagemAdmin(admin.ModelAdmin):
    list_display = ("id", "descricao", "data", "imagem")

@admin.register(Servico)
class ServicoAdmin(admin.ModelAdmin):
    list_display = ("id", "descricao", "nome", "duracao_minutos", "imagem", "preco")

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "preco", "estoque", "data_criacao")
    search_fields = ("nome",)
    list_filter = ("data_criacao",)

@admin.register(Aviso)
class AvisoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "data")
    search_fields = ("nome", "descricao")
    list_filter = ("data",)

@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "autor", "data_envio")
    search_fields = ("titulo", "texto")
    list_filter = ("data_envio",)