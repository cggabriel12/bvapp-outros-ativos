from dados_teste.ct01 import PRINCIPAL, USUARIO
from unit_tests.base import TesteComArquivo


class CadastroValidoTest(TesteComArquivo):
    def test_cadastrar_ativo_com_dados_validos(self):
        ativo = self.cadastro.cadastrar(PRINCIPAL, USUARIO)

        self.assertTrue(ativo["id"])
        self.assertEqual({campo: ativo[campo] for campo in PRINCIPAL}, PRINCIPAL)
        self.assertEqual(self.cadastro.listar(), [ativo])
