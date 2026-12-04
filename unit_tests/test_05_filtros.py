from dados_teste.ct01 import FILTROS
from unit_tests.base import TesteComArquivo


class FiltrosTest(TesteComArquivo):
    def test_restringir_os_registros_por_filtros(self):
        self.gravar_controles(incluir_principal=True)

        for filtros, esperados in FILTROS:
            with self.subTest(filtros=filtros):
                encontrados = {ativo["serie"] for ativo in self.cadastro.listar(filtros)}
                self.assertEqual(encontrados, esperados)
