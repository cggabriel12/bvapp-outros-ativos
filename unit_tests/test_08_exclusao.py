from dados_teste.ct01 import ATIVO_EXISTENTE, CAMERA, SWITCH, USUARIO
from unit_tests.base import TesteComArquivo


class ExclusaoTest(TesteComArquivo):
    def test_excluir_somente_o_ativo_indicado(self):
        self.gravar_controles(incluir_principal=True)

        self.cadastro.excluir(ATIVO_EXISTENTE["id"], USUARIO)

        ativos = self.cadastro.listar()
        self.assertCountEqual(ativos, [CAMERA, SWITCH])
