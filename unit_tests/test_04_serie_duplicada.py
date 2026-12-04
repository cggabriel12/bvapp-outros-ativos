from ativos.cadastro import CadastroInvalido
from dados_teste.ct01 import PRINCIPAL, SWITCH, USUARIO
from unit_tests.base import TesteComArquivo


class SerieDuplicadaTest(TesteComArquivo):
    def test_recusar_serie_duplicada_e_preservar_original(self):
        self.gravar_controles()
        dados = {**PRINCIPAL, "serie": SWITCH["serie"]}

        with self.assertRaises(CadastroInvalido) as erro:
            self.cadastro.cadastrar(dados, USUARIO)

        self.assertIn("serie", erro.exception.erros)
        self.assertEqual(self.cadastro.listar({"serie": SWITCH["serie"]}), [SWITCH])
        self.assertEqual(self.repositorio.ler()["auditoria"], [])
