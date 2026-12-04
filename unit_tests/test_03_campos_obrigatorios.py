from ativos.cadastro import CadastroInvalido
from dados_teste.ct01 import PRINCIPAL, USUARIO
from unit_tests.base import TesteComArquivo


class CamposObrigatoriosTest(TesteComArquivo):
    def test_recusar_cada_campo_obrigatorio_ausente(self):
        for campo in PRINCIPAL:
            with self.subTest(campo=campo):
                dados = {**PRINCIPAL, campo: ""}
                with self.assertRaises(CadastroInvalido) as erro:
                    self.cadastro.cadastrar(dados, USUARIO)

                self.assertEqual(set(erro.exception.erros), {campo})
                self.assertEqual(self.cadastro.listar(), [])
