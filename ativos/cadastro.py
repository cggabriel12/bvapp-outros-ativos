class CadastroInvalido(ValueError):
    def __init__(self, erros):
        self.erros = erros
        super().__init__(str(erros))


class CadastroAtivos:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def cadastrar(self, dados, usuario):
        raise NotImplementedError("Cadastro a implementar")

    def listar(self, filtros=None):
        raise NotImplementedError("Consulta a implementar")

    def editar(self, ativo_id, dados, usuario):
        raise NotImplementedError("Edição a implementar")

    def excluir(self, ativo_id, usuario):
        raise NotImplementedError("Exclusão a implementar")
