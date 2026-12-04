from ativos.repositorio import RepositorioAtivos
from dados_teste.ct01 import CAMERA
from unit_tests.base import TesteComArquivo


class PersistenciaJsonTest(TesteComArquivo):
    def test_gravar_e_reler_em_outra_instancia(self):
        estado = {"ativos": [CAMERA], "auditoria": []}

        self.repositorio.gravar(estado)

        self.assertTrue(self.arquivo.is_file())
        self.assertEqual(RepositorioAtivos(self.arquivo).ler(), estado)
