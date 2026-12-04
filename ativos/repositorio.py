class RepositorioAtivos:
    def __init__(self, caminho):
        self.caminho = caminho

    def ler(self):
        raise NotImplementedError("Leitura do JSON a implementar")

    def gravar(self, estado):
        raise NotImplementedError("Gravação do JSON a implementar")
