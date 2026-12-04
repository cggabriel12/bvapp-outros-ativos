# BVapp — Outros Ativos

**Autoria:** Carlos Gabriel Dos Santos Rodrigues

Mini projeto individual do Lab06B da disciplina Verificação, Validação e Teste de Software do IFPB, Campus João Pessoa. O [CT01 — Manter outro ativo](functional_tests/crud/CT01-ciclo-basico.md) cobre um CRUD completo e sete fluxos alternativos. A organização usa como referência o [exemplo Manter Produtos do professor](https://github.com/maxwellamaral/maxwellamaral.github.io/blob/main/specs/tests/products/test_UCS001_manter_produtos.py) e os [cenários de Painéis Solares de Alan Borba](https://github.com/alan-borba/bvapp-cenarios-paineis).

## Executar o projeto

Na raiz do repositório, com o [uv](https://docs.astral.sh/uv/) instalado:

```powershell
uv sync --locked
uv run --locked python manage.py runserver
```

Abra [Outros ativos](http://127.0.0.1:8000/ativos/). A listagem começa com uma câmera e um switch de exemplo. Cadastre um roteador com a série `CT01-REDE-001`, consulte essa série, abra o detalhe, edite o nome e solicite a exclusão. Use **Cancelar** para voltar ao detalhe ou **Confirmar exclusão** para concluir.

Os ativos e a auditoria são gravados em `dados/ativos.json` na primeira alteração. A conta de demonstração é `carlos.teste`. A aplicação foi preparada para execução local.

## Executar os testes

Os testes funcionais usam o Google Chrome e iniciam um servidor de teste próprio. O Selenium Manager pode precisar de internet no primeiro uso para obter o ChromeDriver.

```powershell
uv run --locked python manage.py test unit_tests -v 2
uv run --locked python manage.py test functional_tests -v 2
uv run --locked python manage.py test unit_tests functional_tests -v 2
```

Com o driver em cache, use `$env:SE_OFFLINE = "true"` para que o Selenium Manager use o cache durante a execução. A suíte funcional abre o Chrome com janela por padrão. Para rodar sem janela, defina `$env:SELENIUM_HEADLESS = "1"` antes de executar os testes.

- `functional_tests/test_ct01_manter_outro_ativo.py` reúne os oito testes Selenium e relaciona os métodos ao fluxo principal e às alternativas A1–A7.
- `unit_tests/` contém nove arquivos `test_*.py`, cada um com um teste unitário.
- `dados_teste/ct01.py` define as entradas e resultados esperados. Cada teste usa um JSON temporário.

## Requisitos e TDD

O CT01 referencia 23 critérios do CSV do OpenProject nas Features #24265 (Inclusão), #24268 (Consulta), #24269 (Atualização) e #24270 (Exclusão). A origem dos IDs está na [revisão da EPIC 2.1.3](https://github.com/DiogoBAguiar/bvapp-ativos-requisitos/blob/5f3072939bb7ce5f90b64bf0faa5483bbb0d3260/evidencias/revisao-outros-ativos-walkthrough-2026-11-05.md). O histórico local registra as fases de falha, aprovação e refatoração. Para ver os horários dos commits, execute `git log --format="%h %cI %s"`.
