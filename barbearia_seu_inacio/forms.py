from django.contrib import admin
from .models import (
    Postagem,
    Servico,
    Produto,
    Aviso,
    Mensagem,
    Agendamento,
    HorarioDisponivel,
)
from django import forms

class PostagemForm(forms.ModelForm):

    class Meta:
        model = Postagem
        fields = "__all__"

class ServicoForm(forms.ModelForm):

    class Meta:
        model = Servico
        fields = "__all__"

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ["nome", "descricao", "preco", "estoque", "imagem"]

class AvisoForm(forms.ModelForm):
    class Meta:
        model = Aviso
        fields = ["nome", "descricao", "data"]
        widgets = {
            "data": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

class MensagemForm(forms.ModelForm):
    class Meta:
        model = Mensagem
        fields = ["titulo", "texto"]
        widgets = {
            "texto": forms.Textarea(attrs={"rows": 5}),
        }

class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ["servico", "barbeiro", "data", "horario", "observacoes", "status"]
        widgets = {
            "data": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "horario": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
        }

class SelecionarServicosForm(forms.Form):

    servicos = forms.ModelMultipleChoiceField(
        queryset=Servico.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        label="Selecione os serviços"
    )

    quantidade_clientes = forms.IntegerField(
        min_value=1,
        max_value=3,
        initial=1,
        label="Quantidade de clientes"
    )

class HorarioDisponivelForm(forms.ModelForm):

    class Meta:
        model = HorarioDisponivel

        fields = [
            "data",
            "inicio",
            "fim",
            "ativo"
        ]

        widgets = {
            "data": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d"
            ),

            "inicio": forms.TimeInput(
                attrs={"type": "time"},
                format="%H:%M"
            ),

            "fim": forms.TimeInput(
                attrs={"type": "time"},
                format="%H:%M"
            ),
        }