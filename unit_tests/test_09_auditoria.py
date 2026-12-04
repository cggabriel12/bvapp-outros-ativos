from datetime import datetime

from dados_teste.ct01 import PRINCIPAL, USUARIO
from unit_tests.base import TesteComArquivo


class AuditoriaTest(TesteComArquivo):
    def test_auditar_cadastro_edicao_e_exclusao(self):
        ativo = self.cadastro.cadastrar(PRINCIPAL, USUARIO)
        self.cadastro.editar(ativo["id"], {"nome": "Roteador reserva"}, USUARIO)
        self.cadastro.excluir(ativo["id"], USUARIO)

        eventos = self.repositorio.ler()["auditoria"]
        self.assertEqual([evento["operacao"] for evento in eventos], ["inclusao", "atualizacao", "exclusao"])
        for evento in eventos:
            with self.subTest(operacao=evento["operacao"]):
                self.assertEqual(evento["ativo_id"], ativo["id"])
                self.assertEqual(evento["usuario"], USUARIO)
                self.assertIsNotNone(datetime.fromisoformat(evento["data_hora"]).utcoffset())
