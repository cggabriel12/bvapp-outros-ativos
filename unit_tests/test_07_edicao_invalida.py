from ativos.cadastro import CadastroInvalido
from dados_teste.ct01 import ATIVO_EXISTENTE, USUARIO
from unit_tests.base import TesteComArquivo


class EdicaoInvalidaTest(TesteComArquivo):
    def test_recusar_edicao_invalida_e_preservar_dados(self):
        self.gravar_controles(incluir_principal=True)

        with self.assertRaises(CadastroInvalido) as erro:
            self.cadastro.editar(ATIVO_EXISTENTE["id"], {"nome": ""}, USUARIO)

        self.assertIn("nome", erro.exception.erros)
        self.assertEqual(self.cadastro.listar({"serie": ATIVO_EXISTENTE["serie"]}), [ATIVO_EXISTENTE])
        self.assertEqual(self.repositorio.ler()["auditoria"], [])
