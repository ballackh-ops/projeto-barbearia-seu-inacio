from .models import Postagem, Servico, Produto, Aviso, Mensagem, Agendamento 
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