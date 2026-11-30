from django.db import models
from tinymce.models import HTMLField
from django.db import models
from django.conf import settings
from django.contrib.auth.models import User 

class Postagem(models.Model):
    imagem = models.ImageField(upload_to="galeria/")
    descricao = HTMLField()
    data = models.DateField(auto_now=True)

class Servico(models.Model):
    nome = models.CharField(max_length=100)
    imagem = models.ImageField(upload_to="servico/")
    descricao = HTMLField()
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    duracao_minutos = models.PositiveIntegerField(help_text="Duração em minutos")

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.PositiveIntegerField(default=0)
    imagem = models.ImageField(upload_to="produtos/", blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

class Aviso(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Título do Aviso")
    descricao = models.TextField(verbose_name="Descrição")
    data = models.DateField(verbose_name="Data de Expiração")

    def __str__(self):
        return self.nome
    
class Mensagem(models.Model):
    titulo = models.CharField(max_length=100, verbose_name="Título")
    texto = models.TextField(verbose_name="Mensagem")
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="mensagens_enviadas",
    )
    data_envio = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data_envio"]
        verbose_name_plural = "Mensagens"

    def __str__(self):
        return self.titulo


class Agendamento(models.Model):
    STATUS_CHOICES = [
        ("Pendente", "Pendente"),
        ("Confirmado", "Confirmado"),
        ("Concluído", "Concluído"),
        ("Cancelado", "Cancelado"),
    ]

    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="agendamentos", verbose_name="Cliente")
    servico = models.CharField(max_length=100, verbose_name="Serviço")
    barbeiro = models.CharField(max_length=100, blank=True, null=True, verbose_name="Barbeiro")
    data = models.DateField(verbose_name="Data")
    horario = models.TimeField(verbose_name="Horário")
    observacoes = models.TextField(blank=True, null=True, verbose_name="Observações")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pendente", verbose_name="Status")

    class Meta:
        ordering = ["data", "horario"]

    def __str__(self):
        return f"{self.servico} - {self.cliente.username} ({self.data} às {self.horario})"