# BVapp — Cenário de teste de Outros Ativos

**Autoria:** Carlos Gabriel Dos Santos Rodrigues

**Disciplina:** Verificação, Validação e Teste de Software — IFPB, Campus João Pessoa

O [CT01 — Manter outro ativo](functional_tests/crud/CT01-ciclo-basico.md) consolida a revisão do Lab06 para o Lab06B. O fluxo principal acompanha o mesmo ativo no cadastro, na consulta, na edição e na exclusão. Os fluxos alternativos cobrem validações, opções do formulário, detalhe, filtros e cancelamento da exclusão.

A organização dos fluxos e a ligação com os critérios seguem o exemplo [Manter Produtos da Aula 06B](https://github.com/maxwellamaral/maxwellamaral.github.io/blob/main/specs/tests/products/test_UCS001_manter_produtos.py) e o [trabalho de Painéis Solares do Alan](https://github.com/alan-borba/bvapp-cenarios-paineis).

## Base dos requisitos

O cenário cobre os 23 critérios que já apareciam no Lab06, nas Features **#24265 — Inclusão**, **#24268 — Consulta**, **#24269 — Atualização** e **#24270 — Exclusão** da EPIC 2.1.3. Os IDs vêm do CSV do OpenProject registrado na [revisão da EPIC](https://github.com/DiogoBAguiar/bvapp-ativos-requisitos/blob/5f3072939bb7ce5f90b64bf0faa5483bbb0d3260/evidencias/revisao-outros-ativos-walkthrough-2026-11-05.md). Exportação, manutenção de Categorias de Ativos e bloqueio por vínculos ficam fora do recorte escolhido para o Lab06B.

## Automação no Lab06B

Começar pelo fluxo principal e usar testes independentes para as variações, com dados preparados para cada teste. Registrar a falha inicial, a implementação que faz o teste passar e a refatoração em commits separados, conforme o enunciado.
