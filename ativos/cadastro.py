from datetime import datetime, timezone
from threading import Lock
from uuid import uuid4


CAMPOS_OBRIGATORIOS = {
    "serie": "Identificação (número de série)",
    "nome": "Nome",
    "categoria": "Categoria",
    "usina": "Localização",
    "situacao": "Situação",
}
CAMPOS_COMPLEMENTARES = {
    "fabricante": "Fabricante",
    "modelo": "Modelo",
    "data_aquisicao": "Data de aquisição",
    "vida_util": "Vida útil estimada",
    "observacoes": "Observações gerais",
}
CATEGORIAS = {"Equipamento de rede": True, "Câmera": True, "Gama": False}
USINAS = ("Usina Norte", "Usina Sul")
SITUACOES = ("Ativo", "Inativo", "Em manutenção", "Descartado")
CATEGORIAS_ATIVAS = tuple(sorted(nome for nome, ativa in CATEGORIAS.items() if ativa))
OPCOES = {"categoria": CATEGORIAS_ATIVAS, "usina": USINAS, "situacao": SITUACOES}
CAMPOS_FILTRAVEIS = ("serie", *OPCOES)
ACESSO_AOS_DADOS = Lock()


class CadastroInvalido(ValueError):
    def __init__(self, erros):
        self.erros = erros
        super().__init__(str(erros))


class AtivoInexistente(LookupError):
    pass


class CadastroAtivos:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def cadastrar(self, dados, usuario):
        with ACESSO_AOS_DADOS:
            estado = self.repositorio.ler()
            ativo = self._validar(dados, estado["ativos"])
            ativo["id"] = uuid4().hex
            estado["ativos"].append(ativo)
            self._gravar(estado, "inclusao", ativo["id"], usuario)
        return ativo

    def listar(self, filtros=None):
        filtros = filtros or {}
        criterios = {
            campo: filtros[campo].strip()
            for campo in CAMPOS_FILTRAVEIS
            if filtros.get(campo) and filtros[campo].strip()
        }
        with ACESSO_AOS_DADOS:
            ativos = self.repositorio.ler()["ativos"]
        return [
            ativo for ativo in ativos
            if all(ativo[campo] == valor for campo, valor in criterios.items())
        ]

    def obter(self, ativo_id):
        with ACESSO_AOS_DADOS:
            ativos = self.repositorio.ler()["ativos"]
        return ativos[self._indice(ativos, ativo_id)]

    def editar(self, ativo_id, dados, usuario):
        with ACESSO_AOS_DADOS:
            estado = self.repositorio.ler()
            ativos = estado["ativos"]
            indice = self._indice(ativos, ativo_id)
            alterado = self._validar({**ativos[indice], **dados}, ativos, ativo_id=ativo_id)
            alterado["id"] = ativo_id
            ativos[indice] = alterado
            self._gravar(estado, "atualizacao", ativo_id, usuario)
        return alterado

    def excluir(self, ativo_id, usuario):
        with ACESSO_AOS_DADOS:
            estado = self.repositorio.ler()
            ativos = estado["ativos"]
            del ativos[self._indice(ativos, ativo_id)]
            self._gravar(estado, "exclusao", ativo_id, usuario)

    @staticmethod
    def _indice(ativos, ativo_id):
        for indice, ativo in enumerate(ativos):
            if ativo["id"] == ativo_id:
                return indice
        raise AtivoInexistente(ativo_id)

    @staticmethod
    def _validar(dados, ativos, ativo_id=None):
        ativo = {
            campo: (dados.get(campo) or "").strip()
            for campo in (*CAMPOS_OBRIGATORIOS, *CAMPOS_COMPLEMENTARES)
        }
        erros = {
            campo: f"Preencha {rotulo}."
            for campo, rotulo in CAMPOS_OBRIGATORIOS.items()
            if not ativo[campo]
        }
        for campo, opcoes in OPCOES.items():
            if ativo[campo] and ativo[campo] not in opcoes:
                erros[campo] = f"Selecione uma opção válida em {CAMPOS_OBRIGATORIOS[campo]}."
        if ativo["serie"] and any(
            registro["serie"] == ativo["serie"] and registro["id"] != ativo_id for registro in ativos
        ):
            erros["serie"] = "Número de série já cadastrado."
        if erros:
            raise CadastroInvalido(erros)
        return ativo

    def _gravar(self, estado, operacao, ativo_id, usuario):
        estado["auditoria"].append(
            {
                "operacao": operacao,
                "ativo_id": ativo_id,
                "usuario": usuario,
                "data_hora": datetime.now(timezone.utc).isoformat(),
            }
        )
        self.repositorio.gravar(estado)
