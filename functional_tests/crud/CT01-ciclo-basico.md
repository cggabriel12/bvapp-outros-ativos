# CT01 — Manter outro ativo

**Autoria:** Carlos Gabriel Dos Santos Rodrigues

## Objetivo

Cadastrar, consultar, editar e excluir o mesmo ativo. Verificar as regras de cada operação no fluxo correspondente.

## Requisitos relacionados

| Feature | Critérios de aceitação |
| --- | --- |
| #24265 — Inclusão de outros ativos | #24532–#24540 |
| #24268 — Consulta de ativos | #24548–#24550, #24552 e #24554 |
| #24269 — Atualização de outros ativos | #24563 e #24565–#24568 |
| #24270 — Exclusão de outros ativos | #24574–#24577 |

## Ator e pré-condições

- Usuário `carlos.teste`, autorizado a cadastrar, consultar, editar e excluir. Os logs estão acessíveis para conferência.
- Equipamento de rede e Câmera são categorias ativas, cadastradas nessa ordem. Gama é inativa. Usina Norte e Usina Sul estão disponíveis.
- No fluxo principal, CT01-REDE-001 está livre. A listagem contém os dois ativos de controle da tabela. O ativo novo fica sem vínculos operacionais ou históricos.
- Cada fluxo alternativo parte dos dados exigidos no seu passo de entrada. Para testá-lo isoladamente, preparar esse estado antes da execução. Reiniciar os dados entre tentativas que gravam ou alteram o mesmo registro.

## Fluxo principal — Cadastrar, consultar, atualizar e excluir

1. Abrir o cadastro e salvar CT01-REDE-001 com os dados da tabela, mantendo os complementos vazios. O sistema mostra `Ativo cadastrado com sucesso` e registra no log o ID criado, `carlos.teste`, data e hora. [RN1][RN2] Variações [A1], [A2] e [A3].
2. Abrir a consulta e localizar CT01-REDE-001. A listagem mostra os cinco campos de consulta previstos em [RN3] com os dados gravados. Abrir o detalhe confirma que os dados são do ativo escolhido e que os complementos seguem vazios. [RN3] Variações [A4] e [A5].
3. Editar apenas o Nome para Roteador reserva. Ao salvar, o sistema mostra `Ativo atualizado com sucesso` e registra `carlos.teste`, data e hora da modificação. A consulta mostra o novo Nome no mesmo registro e os demais dados preservados, inclusive a Situação. [RN5] Variação [A6].
4. Solicitar a exclusão do ativo editado. O sistema pede confirmação. [RN6] Variação [A7].
5. Confirmar a exclusão. O sistema mostra `Ativo excluído com sucesso`, registra a operação de exclusão com `carlos.teste`, data e hora, e uma nova consulta pela série não encontra o ativo entre os disponíveis. Os dois registros de controle continuam disponíveis. [RN6]

## Fluxos alternativos

### A1 — Conferir opções do cadastro

No passo 1, conferir que Categoria oferece Câmera antes de Equipamento de rede e omite Gama. Localização oferece Usina Norte e Usina Sul. Situação oferece Ativo, Inativo, Em manutenção e Descartado. Conferir os cinco campos complementares de [RN1]. Selecionar Usina Sul e salvar com os complementos vazios. Na consulta, o ativo tem Usina Sul e Situação Em manutenção, com os complementos sem valor. [RN1][RN3]

### A2 — Omitir um obrigatório do cadastro

No passo 1, omitir um grupo por tentativa: Nome, Identificação, Categoria, Localização ou Situação. Para omitir Identificação, deixar Série e Patrimônio sem valor. A cada tentativa, o sistema indica a pendência e a listagem permanece com os mesmos registros. Após uma recusa por Nome vazio, preencher Roteador principal e salvar. A consulta encontra um único registro novo com a série CT01-REDE-001. [RN1]

### A3 — Informar uma série duplicada

No passo 1, usar CT01-REDE-003 no lugar da série livre, mantendo os demais dados válidos. O sistema recusa o cadastro e a consulta pela série encontra somente o Switch de apoio, com os dados originais. Trocar para CT01-REDE-001 e salvar. O novo registro aparece e o switch continua disponível. [RN2]

### A4 — Abrir detalhes de registros distintos

No passo 2, abrir o detalhe de CT01-CAM-002. Voltar à listagem e abrir CT01-REDE-003. Cada detalhe mostra os dados da linha correspondente e sua própria observação, conforme a tabela. [RN3]

### A5 — Aplicar filtros

No passo 2, com os três registros disponíveis, aplicar as combinações da tabela de filtros em tentativas independentes. Conferir o conjunto de séries em cada resposta. Na última combinação, a lista fica vazia e aparece `Nenhum ativo encontrado para os critérios informados`. [RN4]

### A6 — Tentar editar com Nome vazio

No passo 3, apagar o Nome e tentar salvar. O sistema recusa a edição. Uma nova consulta mostra o Nome Roteador principal e os demais dados originais. Reabrir a edição, corrigir o Nome para Roteador reserva e salvar. A consulta mostra a alteração no mesmo registro e os complementos continuam vazios. [RN5]

### A7 — Cancelar exclusão

No passo 4, cancelar a confirmação. Uma nova consulta pela série encontra CT01-REDE-001 com o Nome Roteador reserva. [RN6]

## Regras de negócio

- **RN1 — Formulário de inclusão.** Identificação, Nome, Categoria, Localização e Situação são obrigatórios. Campo obrigatório ausente impede a gravação e gera indicação da pendência. Fabricante, Modelo, Data de Aquisição, Vida Útil Estimada e Observações Gerais são opcionais. A Categoria lista somente as ativas em ordem alfabética. O ator seleciona a Usina e uma das quatro situações previstas em A1. CAs #24532–#24537.
- **RN2 — Gravação do cadastro.** Série duplicada impede a inclusão. O cadastro bem-sucedido tem mensagem de sucesso e auditoria com ID, usuário, data e hora. CAs #24538–#24540.
- **RN3 — Consulta.** A listagem mostra Identificação, Nome, Categoria, Localização e Situação. O detalhe apresenta os dados do registro selecionado. CAs #24548, #24549 e #24554.
- **RN4 — Filtros.** A consulta aceita Identificação, Categoria, Localização e Situação. A mensagem do CA #24552 é exibida quando nenhum registro corresponde. CAs #24550 e #24552.
- **RN5 — Edição.** A edição de um ativo existente revalida os obrigatórios. Uma alteração válida permanece no mesmo registro, com mensagem de sucesso e log de usuário, data e hora. CAs #24563 e #24565–#24568.
- **RN6 — Exclusão.** O sistema pede confirmação antes de excluir. A exclusão concluída exibe a mensagem de sucesso e audita a operação, o usuário, a data e a hora. CAs #24574–#24577.

## Dados de entrada e resultados esperados

| Identificação | Nome | Categoria | Localização | Situação | Observações Gerais no detalhe |
| --- | --- | --- | --- | --- | --- |
| CT01-REDE-001 | Roteador principal | Equipamento de rede | Usina Norte | Em manutenção | Vazia |
| CT01-CAM-002 | Câmera do portão | Câmera | Usina Sul | Ativo | Monitoramento do portão principal. |
| CT01-REDE-003 | Switch de apoio | Equipamento de rede | Usina Norte | Ativo | Instalado no armário de rede. |

As cinco primeiras colunas são esperadas na listagem. CT01-REDE-001 é a entrada do cadastro e passa a Roteador reserva após a edição. Os outros dois ativos são os registros de controle.

| Filtros em A5 | Séries esperadas |
| --- | --- |
| Identificação CT01-REDE-001 | CT01-REDE-001 |
| Categoria Equipamento de rede | CT01-REDE-001 e CT01-REDE-003 |
| Localização Usina Norte | CT01-REDE-001 e CT01-REDE-003 |
| Situação Ativo | CT01-CAM-002 e CT01-REDE-003 |
| Localização Usina Norte e Situação Em manutenção | CT01-REDE-001 |
| Localização Usina Sul e Situação Em manutenção | Nenhuma, com a mensagem do CA #24552. |

## Dúvidas para esclarecimento

- Como o Patrimônio é representado no cadastro e em qual conjunto de registros deve ser único? Isso define a variação de duplicidade patrimonial do CA #24538.
- Qual identificador é imutável segundo o CA #24564: ID interno, Número de Série ou Patrimônio?
