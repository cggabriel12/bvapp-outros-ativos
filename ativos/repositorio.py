import json
from pathlib import Path
from tempfile import NamedTemporaryFile


class RepositorioAtivos:
    def __init__(self, caminho, dados_iniciais=None):
        self.caminho = Path(caminho)
        self.dados_iniciais = dados_iniciais

    def ler(self):
        try:
            conteudo = self.caminho.read_text(encoding="utf-8")
        except FileNotFoundError:
            if self.dados_iniciais is None:
                return {"ativos": [], "auditoria": []}
            conteudo = Path(self.dados_iniciais).read_text(encoding="utf-8")
        return json.loads(conteudo)

    def gravar(self, estado):
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=self.caminho.parent, delete=False,
        ) as arquivo:
            temporario = Path(arquivo.name)
            try:
                json.dump(estado, arquivo, indent=2, ensure_ascii=False)
                arquivo.write("\n")
                arquivo.close()
                temporario.replace(self.caminho)
            finally:
                temporario.unlink(missing_ok=True)
