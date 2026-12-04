from dados_teste.ct01 import ATIVO_EXISTENTE, USUARIO
from unit_tests.base import TesteComArquivo


class EdicaoValidaTest(TesteComArquivo):
    def test_atualizar_nome_do_mesmo_ativo(self):
        self.gravar_controles(incluir_principal=True)
        esperado = {**ATIVO_EXISTENTE, "nome": "Roteador reserva"}

        atualizado = self.cadastro.editar(ATIVO_EXISTENTE["id"], {"nome": esperado["nome"]}, USUARIO)

        self.assertEqual(atualizado, esperado)
        self.assertEqual(self.cadastro.listar({"serie": esperado["serie"]}), [esperado])
