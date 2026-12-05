from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.utils import timezone
from .models import Postagem, Servico, Produto, Aviso, Mensagem, Agendamento, HorarioDisponivel
from .forms import PostagemForm, ServicoForm, ProdutoForm, AvisoForm, MensagemForm, AgendamentoForm, SelecionarServicosForm, HorarioDisponivelForm
from datetime import datetime, timedelta
from django.db import transaction
from django.db.models import Q
from django.utils import timezone



def index(request):
    return render(request, "barbearia_seu_inacio/index.html")


def servicos(request):
    servicos = Servico.objects.order_by("-id")
    paginator = Paginator(servicos, 8)
    pagina = paginator.get_page(request.GET.get("pagina"))
    return render(request, "barbearia_seu_inacio/servicos.html", context={
        "servicos": pagina,
        "range_elided": paginator.get_elided_page_range(pagina.number, on_each_side=1, on_ends=1),
    })

@login_required
def servico(request, id_servico):
    if not request.user.has_perm("barbearia_seu_inacio.view_servico"):
        messages.error(request, "Você não tem permissão para visualizar este serviço.")
        return redirect("servicos")

    servico = get_object_or_404(Servico, id=id_servico)
    return render(request, "barbearia_seu_inacio/servico.html", context={
        "servico": servico,
    })

@login_required
def novo_servico(request):
    if not request.user.has_perm("barbearia_seu_inacio.add_servico"):
        messages.error(request, "Acesso negado: Você não tem permissão para criar serviços.")
        return redirect("servicos")

    if request.method == "POST":
        form = ServicoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Serviço cadastrado com sucesso!")
            return redirect("servicos")
    else:
        form = ServicoForm()

    return render(request, "barbearia_seu_inacio/form_servico.html", context={
        "form": form,
    })

@login_required
def editar_servico(request, id_servico):
    if not request.user.has_perm("barbearia_seu_inacio.change_servico"):
        messages.error(request, "Acesso negado: Você não tem permissão para editar serviços.")
        return redirect("servicos")

    servico = get_object_or_404(Servico, id=id_servico)
    if request.method == "POST":
        form = ServicoForm(request.POST, request.FILES, instance=servico)
        if form.is_valid():
            form.save()
            messages.success(request, "Serviço atualizado com sucesso!")
            return redirect("servicos")
    else:
        form = ServicoForm(instance=servico)

    return render(request, "barbearia_seu_inacio/form_servico.html", context={
        "form": form,
        "is_editar": True,
    })

@login_required
def remover_servico(request, id_servico):
    if not request.user.has_perm("barbearia_seu_inacio.delete_servico"):
        messages.error(request, "Acesso negado: Você não tem permissão para excluir serviços.")
        return redirect("servicos")

    servico = get_object_or_404(Servico, id=id_servico)
    if request.method == "POST":
        servico.delete()
        messages.success(request, "Serviço removido com sucesso!")
        return redirect("servicos")

    return render(request, "barbearia_seu_inacio/confirmar_remocao_servico.html", context={
        "servico": servico,
    })

def contato(request):
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.path)

        form = MensagemForm(request.POST)
        if form.is_valid():
            mensagem = form.save(commit=False)
            mensagem.autor = request.user
            mensagem.save()
            messages.success(request, "Mensagem enviada com sucesso!")
            return redirect("contato")
    else:
        form = MensagemForm()

    return render(request, "barbearia_seu_inacio/contato.html", context={
        "form": form,
    })

@login_required
def mural_mensagens(request):
    if not request.user.has_perm("barbearia_seu_inacio.view_mensagem"):
        messages.error(request, "Acesso negado: você não tem permissão para ver as mensagens.")
        return redirect("index")

    mensagens = Mensagem.objects.select_related("autor").order_by("-data_envio")
    return render(request, "barbearia_seu_inacio/mural_mensagens.html", context={
        "mensagens": mensagens,
    })

@login_required
def remover_mensagem(request, id_mensagem):
    if not request.user.has_perm("barbearia_seu_inacio.delete_mensagem"):
        messages.error(request, "Acesso negado: você não tem permissão para excluir mensagens.")
        return redirect("index")

    mensagem = get_object_or_404(Mensagem, id=id_mensagem)
    if request.method == "POST":
        mensagem.delete()
        messages.success(request, "Mensagem removida com sucesso!")
        return redirect("mural_mensagens")

    return render(request, "barbearia_seu_inacio/confirmar_remocao_mensagem.html", context={
        "mensagem": mensagem,
    })


def galeria(request):
    postagens = Postagem.objects.order_by("-id")
    paginator = Paginator(postagens, 3)
    pagina = paginator.get_page(request.GET.get("pagina"))
    return render(request, "barbearia_seu_inacio/galeria.html", context={
        "postagens": pagina,
        "range_elided": paginator.get_elided_page_range(pagina.number, on_each_side=1, on_ends=1),
    })


@login_required
def postagem(request, id_postagem):
    if not request.user.has_perm("barbearia_seu_inacio.view_postagem"):
        messages.error(request, "Você não tem permissão para visualizar esta postagem.")
        return redirect("galeria")

    postagem = get_object_or_404(Postagem, id=id_postagem)
    return render(request, "barbearia_seu_inacio/postagem.html", context={
        "postagem": postagem,
    })


@login_required
def nova_postagem(request):
    if not request.user.has_perm("barbearia_seu_inacio.add_postagem"):
        messages.error(request, "Acesso negado: Você não tem permissão para criar postagens.")
        return redirect("galeria")

    if request.method == "POST":
        form = PostagemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Postagem criada com sucesso!")
            return redirect("galeria")
    else:
        form = PostagemForm()

    return render(request, "barbearia_seu_inacio/form_postagem.html", context={
        "form": form,
    })


@login_required
def editar_postagem(request, id_postagem):
    if not request.user.has_perm("barbearia_seu_inacio.change_postagem"):
        messages.error(request, "Acesso negado: Você não tem permissão para editar postagens.")
        return redirect("galeria")

    postagem = get_object_or_404(Postagem, id=id_postagem)
    if request.method == "POST":
        form = PostagemForm(request.POST, request.FILES, instance=postagem)
        if form.is_valid():
            form.save()
            messages.success(request, "Postagem atualizada com sucesso!")
            return redirect("galeria")
    else:
        form = PostagemForm(instance=postagem)

    return render(request, "barbearia_seu_inacio/form_postagem.html", context={
        "form": form,
        "is_editar": True,
    })


@login_required
def remover_postagem(request, id_postagem):
    if not request.user.has_perm("barbearia_seu_inacio.delete_postagem"):
        messages.error(request, "Acesso negado: Você não tem permissão para excluir postagens.")
        return redirect("galeria")

    postagem = get_object_or_404(Postagem, id=id_postagem)
    if request.method == "POST":
        postagem.delete()
        messages.success(request, "Postagem removida com sucesso!")
        return redirect("galeria")

    return render(request, "barbearia_seu_inacio/confirmar_remocao_postagem.html", context={
        "postagem": postagem,
    })


@login_required
def agenda(request):
    # Quem tem permissão de gerenciar vê toda a agenda; clientes veem apenas os próprios horários
    if request.user.has_perm("barbearia_seu_inacio.change_agendamento") or request.user.is_staff:
        agendamentos = Agendamento.objects.all()
    else:
        agendamentos = Agendamento.objects.filter(cliente=request.user)

    return render(request, "barbearia_seu_inacio/agenda.html", context={
        "agendamentos": agendamentos,
    })


def sobre(request):
    return render(request, "barbearia_seu_inacio/sobre.html")


def atendimentos(request):
    return render(request, "barbearia_seu_inacio/atendimentos.html")


def loja(request):
    produtos = Produto.objects.all()
    return render(request, "barbearia_seu_inacio/loja.html", context={
        "produtos": produtos,
    })


@login_required
def novo_produto(request):
    if not request.user.has_perm("barbearia_seu_inacio.add_produto"):
        messages.error(request, "Acesso negado: Você não tem permissão para cadastrar produtos.")
        return redirect("loja")

    if request.method == "POST":
        form = ProdutoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Produto cadastrado com sucesso!")
            return redirect("loja")
    else:
        form = ProdutoForm()

    return render(request, "barbearia_seu_inacio/form_produto.html", context={
        "form": form,
    })


@login_required
def editar_produto(request, id_produto):
    if not request.user.has_perm("barbearia_seu_inacio.change_produto"):
        messages.error(request, "Acesso negado: Você não tem permissão para editar produtos.")
        return redirect("loja")

    produto = get_object_or_404(Produto, id=id_produto)
    if request.method == "POST":
        form = ProdutoForm(request.POST, request.FILES, instance=produto)
        if form.is_valid():
            form.save()
            messages.success(request, "Produto atualizado com sucesso!")
            return redirect("loja")
    else:
        form = ProdutoForm(instance=produto)

    return render(request, "barbearia_seu_inacio/form_produto.html", context={
        "form": form,
        "is_editar": True,
    })


@login_required
def remover_produto(request, id_produto):
    if not request.user.has_perm("barbearia_seu_inacio.delete_produto"):
        messages.error(request, "Acesso negado: Você não tem permissão para excluir produtos.")
        return redirect("loja")

    produto = get_object_or_404(Produto, id=id_produto)
    if request.method == "POST":
        produto.delete()
        messages.success(request, "Produto removido com sucesso!")
        return redirect("loja")

    return render(request, "barbearia_seu_inacio/confirmar_remocao_produto.html", context={
        "produto": produto,
    })

def mural(request):
    hoje = timezone.localdate()

    # Administradores/usuários com permissão veem todos; visitantes veem apenas os válidos
    if request.user.has_perm("barbearia_seu_inacio.change_aviso") or request.user.has_perm("barbearia_seu_inacio.delete_aviso"):
        avisos = Aviso.objects.all().order_by("data")
    else:
        avisos = Aviso.objects.filter(data__gte=hoje).order_by("data")

    return render(request, "barbearia_seu_inacio/mural.html", context={
        "avisos": avisos,
        "hoje": hoje,
    })


@login_required
def novo_aviso(request):
    if not request.user.has_perm("barbearia_seu_inacio.add_aviso"):
        messages.error(request, "Acesso negado: Você não tem permissão para criar avisos.")
        return redirect("mural")

    if request.method == "POST":
        form = AvisoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Aviso publicado com sucesso!")
            return redirect("mural")
    else:
        form = AvisoForm()

    return render(request, "barbearia_seu_inacio/form_aviso.html", context={
        "form": form,
    })


@login_required
def editar_aviso(request, id_aviso):
    if not request.user.has_perm("barbearia_seu_inacio.change_aviso"):
        messages.error(request, "Acesso negado: Você não tem permissão para editar avisos.")
        return redirect("mural")

    aviso = get_object_or_404(Aviso, id=id_aviso)
    if request.method == "POST":
        form = AvisoForm(request.POST, instance=aviso)
        if form.is_valid():
            form.save()
            messages.success(request, "Aviso atualizado com sucesso!")
            return redirect("mural")
    else:
        form = AvisoForm(instance=aviso)

    return render(request, "barbearia_seu_inacio/form_aviso.html", context={
        "form": form,
        "is_editar": True,
    })


@login_required
def remover_aviso(request, id_aviso):
    if not request.user.has_perm("barbearia_seu_inacio.delete_aviso"):
        messages.error(request, "Acesso negado: Você não tem permissão para excluir avisos.")
        return redirect("mural")

    aviso = get_object_or_404(Aviso, id=id_aviso)
    if request.method == "POST":
        aviso.delete()
        messages.success(request, "Aviso removido com sucesso!")
        return redirect("mural")

    return render(request, "barbearia_seu_inacio/confirmar_remocao_aviso.html", context={
        "aviso": aviso,
    })


@login_required
def novo_agendamento(request):
    if request.method == "POST":
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            agendamento = form.save(commit=False)
            agendamento.cliente = request.user
            # Clientes comuns iniciam sempre como Pendente
            if not request.user.has_perm("barbearia_seu_inacio.change_agendamento"):
                agendamento.status = "Pendente"
            agendamento.save()
            messages.success(request, "Horário agendado com sucesso!")
            return redirect("agenda")
    else:
        form = AgendamentoForm()
        # Oculta o campo 'status' se não for administrador/barbeiro
        if not request.user.has_perm("barbearia_seu_inacio.change_agendamento"):
            form.fields.pop("status", None)

    return render(request, "barbearia_seu_inacio/form_agendamento.html", context={
        "form": form,
    })


@login_required
def editar_agendamento(request, id_agendamento):
    agendamento = get_object_or_404(Agendamento, id=id_agendamento)

    # Permite editar apenas se for o dono do agendamento OU tiver permissão administrativa
    if agendamento.cliente != request.user and not request.user.has_perm("barbearia_seu_inacio.change_agendamento"):
        messages.error(request, "Acesso negado: Você não tem permissão para editar este agendamento.")
        return redirect("agenda")

    if request.method == "POST":
        form = AgendamentoForm(request.POST, instance=agendamento)
        if not request.user.has_perm("barbearia_seu_inacio.change_agendamento"):
            form.fields.pop("status", None)

        if form.is_valid():
            form.save()
            messages.success(request, "Agendamento atualizado com sucesso!")
            return redirect("agenda")
    else:
        form = AgendamentoForm(instance=agendamento)
        if not request.user.has_perm("barbearia_seu_inacio.change_agendamento"):
            form.fields.pop("status", None)

    return render(request, "barbearia_seu_inacio/form_agendamento.html", context={
        "form": form,
        "is_editar": True,
    })


@login_required
def remover_agendamento(request, id_agendamento):
    agendamento = get_object_or_404(Agendamento, id=id_agendamento)

    if agendamento.cliente != request.user and not request.user.has_perm("barbearia_seu_inacio.delete_agendamento"):
        messages.error(request, "Acesso negado: Você não tem permissão para cancelar este agendamento.")
        return redirect("agenda")

    if request.method == "POST":
        agendamento.delete()
        messages.success(request, "Agendamento cancelado/removido com sucesso!")
        return redirect("agenda")

    return render(request, "barbearia_seu_inacio/confirmar_remocao_agendamento.html", context={
        "agendamento": agendamento,
    })


@login_required
def selecionar_servicos(request):

    if request.method == "POST":
        form = SelecionarServicosForm(request.POST)

        if form.is_valid():
            servicos = form.cleaned_data["servicos"]
            quantidade = form.cleaned_data["quantidade_clientes"]

            # Calcula a duração total
            duracao = sum(
                servico.duracao_minutos
                for servico in servicos
            ) * quantidade

            # Guarda as informações na sessão
            request.session["servicos_ids"] = list(
                servicos.values_list("id", flat=True)
            )

            request.session["quantidade_clientes"] = quantidade

            # Avança para a seleção de horários
            return redirect("selecionar_horario")

    else:
        form = SelecionarServicosForm()

    return render(
        request,
        "barbearia_seu_inacio/selecionar_servicos.html",
        {"form": form}
    )


@login_required
def selecionar_horario(request):

    # Recupera os dados da etapa anterior
    servicos_ids = request.session.get("servicos_ids")
    quantidade = request.session.get("quantidade_clientes")

    if not servicos_ids or not quantidade:
        messages.warning(
            request,
            "Selecione os serviços antes de escolher um horário."
        )
        return redirect("selecionar_servicos")

    servicos = Servico.objects.filter(id__in=servicos_ids)

    duracao_total = sum(
        servico.duracao_minutos
        for servico in servicos
    ) * quantidade

    horarios = HorarioDisponivel.objects.filter(
        ativo=True,
        data__gte=timezone.localdate()
    ).order_by("data", "inicio")

    return render(
        request,
        "barbearia_seu_inacio/selecionar_horario.html",
        {
            "servicos": servicos,
            "quantidade_clientes": quantidade,
            "duracao_total": duracao_total,
            "horarios": horarios,
        }
    )


@login_required
def confirmar_agendamento(request):
    servicos_ids = request.session.get("servicos_ids")
    quantidade = request.session.get("quantidade_clientes")

    if not servicos_ids or not quantidade:
        messages.warning(
            request,
            "Selecione os serviços antes de confirmar o agendamento."
        )
        return redirect("selecionar_servicos")

    servicos = Servico.objects.filter(id__in=servicos_ids)

    if request.method == "POST":
        horario_id = request.POST.get("horario")

        if not horario_id:
            messages.error(request, "Selecione um horário.")
            return redirect("selecionar_horario")

        horario_disponivel = get_object_or_404(
            HorarioDisponivel,
            id=horario_id,
            ativo=True
        )

        duracao_total = sum(
            servico.duracao_minutos for servico in servicos
        ) * quantidade

        agendamento = Agendamento.objects.create(
            cliente=request.user,
            servico=", ".join(servico.nome for servico in servicos),
            data=horario_disponivel.data,
            horario=horario_disponivel.inicio,
            status="Pendente"
        )

        request.session.pop("servicos_ids", None)
        request.session.pop("quantidade_clientes", None)

        messages.success(request, "Agendamento realizado com sucesso!")
        return redirect("meus_agendamentos")

    return render(
        request,
        "barbearia_seu_inacio/confirmar_agendamento.html",
        {
            "servicos": servicos,
            "quantidade_clientes": quantidade,
        }
    )


@login_required
def meus_agendamentos(request):
    agendamentos = Agendamento.objects.filter(
        cliente=request.user
    ).order_by("-data", "-horario")

    return render(
        request,
        "barbearia_seu_inacio/meus_agendamentos.html",
        {
            "agendamentos": agendamentos
        }
    )


@login_required
def gerenciar_horarios(request):
    if not request.user.is_staff:
        messages.error(request, "Você não tem permissão para acessar esta página.")
        return redirect("agenda")

    horarios = HorarioDisponivel.objects.all().order_by(
        "data", "inicio"
    )

    return render(
        request,
        "barbearia_seu_inacio/gerenciar_horarios.html",
        {
            "horarios": horarios
        }
    )


@login_required
def novo_horario(request):
    if not request.user.is_staff:
        messages.error(request, "Você não tem permissão para cadastrar horários.")
        return redirect("agenda")

    if request.method == "POST":
        form = HorarioDisponivelForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Horário cadastrado com sucesso!")
            return redirect("gerenciar_horarios")
    else:
        form = HorarioDisponivelForm()

    return render(
        request,
        "barbearia_seu_inacio/novo_horario.html",
        {"form": form}
    )



@login_required
def editar_horario(request, id_horario):
    if not request.user.is_staff:
        messages.error(request, "Você não tem permissão para editar horários.")
        return redirect("agenda")

    horario = get_object_or_404(HorarioDisponivel, id=id_horario)

    if request.method == "POST":
        form = HorarioDisponivelForm(request.POST, instance=horario)

        if form.is_valid():
            form.save()
            messages.success(request, "Horário atualizado com sucesso!")
            return redirect("gerenciar_horarios")
    else:
        form = HorarioDisponivelForm(instance=horario)

    return render(
        request,
        "barbearia_seu_inacio/novo_horario.html",
        {
            "form": form,
            "is_editar": True,
        }
    )

    if not request.user.is_staff:
        messages.error(request, "Você não tem permissão para editar horários.")
        return redirect("agenda")

    horario = get_object_or_404(
        HorarioDisponivel,
        id=id_horario
    )

    if request.method == "POST":
        form = HorarioDisponivelForm(
            request.POST,
            instance=horario
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Horário atualizado com sucesso!")
            return redirect("gerenciar_horarios")
    else:
        form = HorarioDisponivelForm(instance=horario)

    return render(
        request,
        "barbearia_seu_inacio/editar_horario.html",
        {
            "form": form,
            "horario": horario
        }
    )


@login_required
def remover_horario(request, id_horario):
    if not request.user.is_staff:
        messages.error(
            request,
            "Você não tem permissão para remover horários."
        )
        return redirect("agenda")

    horario = get_object_or_404(
        HorarioDisponivel,
        id=id_horario
    )

    if request.method == "POST":
        horario.delete()
        messages.success(
            request,
            "Horário removido com sucesso!"
        )
        return redirect("gerenciar_horarios")

    return render(
        request,
        "barbearia_seu_inacio/remover_horario.html",
        {"horario": horario}
    )