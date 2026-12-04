import tempfile
import unittest
from pathlib import Path

from ativos.cadastro import CadastroAtivos
from ativos.repositorio import RepositorioAtivos
from dados_teste.ct01 import ATIVO_EXISTENTE, CAMERA, SWITCH


class TesteComArquivo(unittest.TestCase):
    def setUp(self):
        pasta = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.arquivo = pasta / "ativos.json"
        self.repositorio = RepositorioAtivos(self.arquivo)
        self.cadastro = CadastroAtivos(self.repositorio)

    def gravar_controles(self, incluir_principal=False):
        ativos = [CAMERA, SWITCH]
        if incluir_principal:
            ativos.append(ATIVO_EXISTENTE)
        self.repositorio.gravar({"ativos": ativos, "auditoria": []})
