from django.conf import settings
from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_safe

from .cadastro import (
    AtivoInexistente,
    CadastroAtivos,
    CadastroInvalido,
    CAMPOS_COMPLEMENTARES,
    CAMPOS_FILTRAVEIS,
    CAMPOS_OBRIGATORIOS,
    OPCOES,
)
from .repositorio import RepositorioAtivos


def _cadastro():
    return CadastroAtivos(
        RepositorioAtivos(settings.ARQUIVO_ATIVOS, settings.BASE_DIR / "ativos" / "ativos_iniciais.json")
    )


def _buscar(cadastro, ativo_id):
    try:
        return cadastro.obter(ativo_id)
    except AtivoInexistente as erro:
        raise Http404("Ativo não encontrado.") from erro


@require_safe
def lista(request):
    filtros = {campo: request.GET.get(campo, "") for campo in CAMPOS_FILTRAVEIS}
    campos = [
        {"nome": campo, "rotulo": CAMPOS_OBRIGATORIOS[campo], "opcoes": OPCOES[campo], "valor": filtros[campo]}
        for campo in OPCOES
    ]
    return render(
        request,
        "ativos/lista.html",
        {"ativos": _cadastro().listar(filtros), "filtros": filtros, "campos": campos},
    )


@require_safe
def detalhe(request, ativo_id):
    ativo = _buscar(_cadastro(), ativo_id)
    campos = [
        {"nome": nome, "rotulo": rotulo, "valor": ativo.get(nome, "")}
        for nome, rotulo in (CAMPOS_OBRIGATORIOS | CAMPOS_COMPLEMENTARES).items()
    ]
    return render(request, "ativos/detalhe.html", {"ativo": ativo, "campos": campos})


@require_http_methods(["GET", "POST"])
def formulario(request, ativo_id=None):
    cadastro = _cadastro()
    dados = _buscar(cadastro, ativo_id) if ativo_id else {}
    erros = {}
    if request.method == "POST":
        dados = request.POST.dict()
        try:
            if ativo_id:
                cadastro.editar(ativo_id, dados, settings.USUARIO_DEMONSTRACAO)
            else:
                cadastro.cadastrar(dados, settings.USUARIO_DEMONSTRACAO)
        except CadastroInvalido as erro:
            erros = erro.erros
        except AtivoInexistente as erro:
            raise Http404("Ativo não encontrado.") from erro
        else:
            texto = "Ativo atualizado com sucesso" if ativo_id else "Ativo cadastrado com sucesso"
            messages.success(request, texto)
            return redirect("lista")

    campos = [
        {
            "nome": nome,
            "rotulo": rotulo,
            "tipo": "date" if nome == "data_aquisicao" else "text",
            "opcoes": OPCOES.get(nome),
            "valor": dados.get(nome, ""),
            "obrigatorio": nome in CAMPOS_OBRIGATORIOS,
            "erro": erros.get(nome),
        }
        for nome, rotulo in (CAMPOS_OBRIGATORIOS | CAMPOS_COMPLEMENTARES).items()
    ]
    titulo = "Editar outro ativo" if ativo_id else "Cadastrar outro ativo"
    return render(
        request,
        "ativos/formulario.html",
        {"titulo": titulo, "campos": campos, "erros": erros},
        status=400 if erros else 200,
    )


@require_http_methods(["GET", "POST"])
def excluir(request, ativo_id):
    cadastro = _cadastro()
    if request.method == "POST":
        try:
            cadastro.excluir(ativo_id, settings.USUARIO_DEMONSTRACAO)
        except AtivoInexistente as erro:
            raise Http404("Ativo não encontrado.") from erro
        messages.success(request, "Ativo excluído com sucesso")
        return redirect("lista")
    return render(request, "ativos/excluir.html", {"ativo": _buscar(cadastro, ativo_id)})
