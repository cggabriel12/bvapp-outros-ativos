"""CT01 — Manter outro ativo. Autoria: Carlos Gabriel Dos Santos Rodrigues."""

import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from django.test import LiveServerTestCase, override_settings
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from dados_teste.ct01 import (
    ATIVO_EXISTENTE,
    CAMERA,
    COMPLEMENTOS,
    FILTROS,
    PRINCIPAL,
    SERIE_PRINCIPAL,
    SWITCH,
    USUARIO,
)


ROUTES = {"lista": "/ativos/", "novo": "/ativos/novo/"}
LOCATORS = {
    "titulo": (By.TAG_NAME, "h1"),
    "erro": (By.ID, "erros"),
    "mensagem": (By.ID, "mensagem"),
    "salvar": (By.ID, "salvar"),
    "filtrar": (By.ID, "filtrar"),
    "linhas": (By.CSS_SELECTOR, "#ativos tbody tr[data-serie]"),
    "sem_resultado": (By.ID, "sem-resultado"),
    "detalhe": (By.ID, "detalhe"),
    "editar": (By.ID, "editar"),
    "excluir": (By.ID, "excluir"),
    "confirmar": (By.ID, "confirmar"),
    "cancelar": (By.ID, "cancelar"),
}
SELECTS = {"categoria", "usina", "situacao"}


class ManterOutroAtivoTest(LiveServerTestCase):
    databases = set()

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        options = webdriver.ChromeOptions()
        if os.environ.get("SELENIUM_HEADLESS", "0") != "0":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        cls.driver = webdriver.Chrome(options=options)
        cls.addClassCleanup(cls.driver.quit)

    def setUp(self):
        self.arquivo = Path(self.enterContext(TemporaryDirectory())) / "ativos.json"
        self.enterContext(override_settings(ARQUIVO_ATIVOS=self.arquivo))
        self.wait = WebDriverWait(self.driver, 4)
        self.preparar_ativos()

    def preparar_ativos(self, principal=None):
        ativos = [CAMERA, SWITCH]
        if principal is not None:
            ativos.append(principal)
        self.arquivo.write_text(
            json.dumps({"ativos": ativos, "auditoria": []}, ensure_ascii=False), encoding="utf-8"
        )

    def elemento(self, nome):
        return self.wait.until(EC.visibility_of_element_located(LOCATORS[nome]))

    def clicar_e_aguardar_pagina(self, elemento):
        origem = self.driver.execute_script("return performance.timeOrigin")
        elemento.click()
        self.wait.until(
            lambda driver: driver.execute_script(
                "return document.readyState === 'complete' && performance.timeOrigin !== arguments[0]",
                origem,
            ),
            "A nova página não terminou de carregar",
        )

    def abrir(self, rota, titulo):
        self.driver.get(self.live_server_url + ROUTES[rota])
        try:
            titulo_atual = self.elemento("titulo").text
        except TimeoutException:
            self.fail(f"Esperava a página '{titulo}' em {ROUTES[rota]}, mas não encontrei o título.")
        self.assertEqual(titulo_atual, titulo)

    def preencher(self, dados):
        for campo, valor in dados.items():
            controle = self.driver.find_element(By.NAME, campo)
            if campo in SELECTS:
                Select(controle).select_by_value(valor)
            else:
                controle.clear()
                if valor:
                    controle.send_keys(valor)

    def cadastro(self, dados):
        self.abrir("novo", "Cadastrar outro ativo")
        self.preencher(dados)
        self.clicar_e_aguardar_pagina(self.elemento("salvar"))

    def abrir_lista(self):
        self.abrir("lista", "Outros ativos")

    def linhas(self):
        return {
            linha.get_dom_attribute("data-serie"): linha
            for linha in self.driver.find_elements(*LOCATORS["linhas"])
        }

    def abrir_detalhe(self, serie):
        linhas = self.linhas()
        self.assertIn(serie, linhas)
        link = linhas[serie].find_element(By.CSS_SELECTOR, "a[data-acao='detalhe']")
        self.clicar_e_aguardar_pagina(link)
        self.elemento("detalhe")

    def dados_do_detalhe(self, campo):
        valor = self.elemento("detalhe").find_element(By.CSS_SELECTOR, f"[data-campo='{campo}']")
        return valor.get_attribute("textContent").strip()

    def conferir_detalhe(self, dados):
        for campo, valor in dados.items():
            with self.subTest(campo=campo):
                self.assertEqual(self.dados_do_detalhe(campo), valor)

    def test_fp_cadastrar_consultar_editar_e_excluir(self):
        self.cadastro(PRINCIPAL)
        self.assertEqual(self.elemento("mensagem").text, "Ativo cadastrado com sucesso")
        linha = self.linhas()[SERIE_PRINCIPAL]
        self.assertEqual([celula.text for celula in linha.find_elements(By.TAG_NAME, "td")][:5], list(PRINCIPAL.values()))
        ativo_id = linha.get_dom_attribute("data-ativo-id")
        self.assertTrue(ativo_id)

        self.abrir_detalhe(SERIE_PRINCIPAL)
        self.conferir_detalhe({**PRINCIPAL, **dict.fromkeys(COMPLEMENTOS, "")})
        self.clicar_e_aguardar_pagina(self.elemento("editar"))
        self.preencher({"nome": "Roteador reserva"})
        self.clicar_e_aguardar_pagina(self.elemento("salvar"))
        self.assertEqual(self.elemento("mensagem").text, "Ativo atualizado com sucesso")

        self.abrir_lista()
        self.assertEqual(self.linhas()[SERIE_PRINCIPAL].get_dom_attribute("data-ativo-id"), ativo_id)
        self.abrir_detalhe(SERIE_PRINCIPAL)
        self.conferir_detalhe({**PRINCIPAL, "nome": "Roteador reserva"})
        self.clicar_e_aguardar_pagina(self.elemento("excluir"))
        self.assertIn("Confirmar exclusão", self.elemento("titulo").text)
        self.clicar_e_aguardar_pagina(self.elemento("confirmar"))
        self.assertEqual(self.elemento("mensagem").text, "Ativo excluído com sucesso")

        self.preencher({"serie": SERIE_PRINCIPAL})
        self.clicar_e_aguardar_pagina(self.elemento("filtrar"))
        self.assertNotIn(SERIE_PRINCIPAL, self.linhas())
        self.abrir_lista()
        self.assertEqual(set(self.linhas()), {CAMERA["serie"], SWITCH["serie"]})

        eventos = json.loads(self.arquivo.read_text(encoding="utf-8"))["auditoria"]
        self.assertEqual([evento["operacao"] for evento in eventos], ["inclusao", "atualizacao", "exclusao"])
        self.assertTrue(all(evento["ativo_id"] == ativo_id for evento in eventos))
        self.assertTrue(all(evento["usuario"] == USUARIO and evento["data_hora"] for evento in eventos))

    def test_a1_opcoes_e_campos_complementares(self):
        self.abrir("novo", "Cadastrar outro ativo")
        opcoes = {
            "categoria": ["Câmera", "Equipamento de rede"],
            "usina": ["Usina Norte", "Usina Sul"],
            "situacao": ["Ativo", "Inativo", "Em manutenção", "Descartado"],
        }
        for campo, esperados in opcoes.items():
            with self.subTest(campo=campo):
                controle = Select(self.driver.find_element(By.NAME, campo))
                self.assertEqual([item.text for item in controle.options if item.get_dom_attribute("value")], esperados)
        for campo in COMPLEMENTOS:
            self.assertTrue(self.driver.find_element(By.NAME, campo).is_displayed())

        dados = {**PRINCIPAL, "usina": "Usina Sul"}
        self.preencher(dados)
        self.clicar_e_aguardar_pagina(self.elemento("salvar"))
        self.abrir_detalhe(SERIE_PRINCIPAL)
        self.conferir_detalhe({**dados, **dict.fromkeys(COMPLEMENTOS, "")})

    def test_a2_recusar_cada_obrigatorio_ausente(self):
        campos = {
            "nome": "Nome",
            "serie": "Identificação",
            "categoria": "Categoria",
            "usina": "Localização",
            "situacao": "Situação",
        }
        for campo, rotulo in campos.items():
            with self.subTest(campo=campo):
                self.cadastro({**PRINCIPAL, campo: ""})
                self.assertIn(rotulo, self.elemento("erro").text)
                self.abrir_lista()
                self.assertEqual(set(self.linhas()), {CAMERA["serie"], SWITCH["serie"]})
        self.cadastro({**PRINCIPAL, "nome": ""})
        self.preencher({"nome": PRINCIPAL["nome"]})
        self.clicar_e_aguardar_pagina(self.elemento("salvar"))
        self.assertEqual(len(self.linhas()), 3)
        self.assertIn(SERIE_PRINCIPAL, self.linhas())

    def test_a3_recusar_serie_duplicada_e_aceitar_correcao(self):
        self.cadastro({**PRINCIPAL, "serie": SWITCH["serie"]})
        self.assertIn("Número de série já cadastrado", self.elemento("erro").text)
        self.abrir_lista()
        self.preencher({"serie": SWITCH["serie"]})
        self.clicar_e_aguardar_pagina(self.elemento("filtrar"))
        self.assertEqual(set(self.linhas()), {SWITCH["serie"]})
        self.assertIn(SWITCH["nome"], self.linhas()[SWITCH["serie"]].text)
        self.cadastro(PRINCIPAL)
        self.assertEqual(set(self.linhas()), {CAMERA["serie"], SWITCH["serie"], SERIE_PRINCIPAL})

    def test_a4_abrir_detalhe_do_registro_correto(self):
        for controle in (CAMERA, SWITCH):
            with self.subTest(serie=controle["serie"]):
                self.abrir_lista()
                self.abrir_detalhe(controle["serie"])
                self.conferir_detalhe({campo: controle[campo] for campo in (*PRINCIPAL, "observacoes")})

    def test_a5_aplicar_filtros_isolados_e_combinados(self):
        self.preparar_ativos(ATIVO_EXISTENTE)
        for filtros, esperados in FILTROS:
            with self.subTest(filtros=filtros):
                self.abrir_lista()
                self.preencher(filtros)
                self.clicar_e_aguardar_pagina(self.elemento("filtrar"))
                self.assertEqual(set(self.linhas()), esperados)
                if not esperados:
                    self.assertEqual(
                        self.elemento("sem_resultado").text,
                        "Nenhum ativo encontrado para os critérios informados",
                    )

    def test_a6_recusar_edicao_sem_nome_e_aceitar_correcao(self):
        self.preparar_ativos(ATIVO_EXISTENTE)
        self.abrir_lista()
        self.abrir_detalhe(SERIE_PRINCIPAL)
        self.clicar_e_aguardar_pagina(self.elemento("editar"))
        self.preencher({"nome": ""})
        self.clicar_e_aguardar_pagina(self.elemento("salvar"))
        self.assertIn("Nome", self.elemento("erro").text)

        self.abrir_lista()
        self.abrir_detalhe(SERIE_PRINCIPAL)
        self.conferir_detalhe(PRINCIPAL)
        self.clicar_e_aguardar_pagina(self.elemento("editar"))
        self.preencher({"nome": "Roteador reserva"})
        self.clicar_e_aguardar_pagina(self.elemento("salvar"))
        self.abrir_lista()
        self.assertEqual(self.linhas()[SERIE_PRINCIPAL].get_dom_attribute("data-ativo-id"), ATIVO_EXISTENTE["id"])
        self.abrir_detalhe(SERIE_PRINCIPAL)
        self.conferir_detalhe({**PRINCIPAL, "nome": "Roteador reserva", **dict.fromkeys(COMPLEMENTOS, "")})

    def test_a7_cancelar_exclusao(self):
        self.preparar_ativos({**ATIVO_EXISTENTE, "nome": "Roteador reserva"})
        self.abrir_lista()
        self.abrir_detalhe(SERIE_PRINCIPAL)
        self.clicar_e_aguardar_pagina(self.elemento("excluir"))
        self.assertIn("Confirmar exclusão", self.elemento("titulo").text)
        self.clicar_e_aguardar_pagina(self.elemento("cancelar"))

        self.abrir_lista()
        self.preencher({"serie": SERIE_PRINCIPAL})
        self.clicar_e_aguardar_pagina(self.elemento("filtrar"))
        self.assertIn("Roteador reserva", self.linhas()[SERIE_PRINCIPAL].text)
        self.assertEqual(json.loads(self.arquivo.read_text(encoding="utf-8"))["auditoria"], [])
