# AWS CardDemo — Engenharia Reversa & Blueprint de Modernização Java na AWS

Repositório de documentação técnica, catálogos determinísticos extraídos do código-fonte e insumos de arquitetura para modernizar o **AWS Mainframe Modernization CardDemo** (`aws-samples/aws-mainframe-modernization-carddemo`, **Core + 3 módulos opcionais**) para **Java 21 (Spring Boot / Spring Batch) em containers na AWS**.

## Inventário Extraído (100% do Código-Fonte)

| Artefato | Quantidade | Detalhes |
|---|---:|---|
| Programas COBOL (`.cbl`) | **44** | 30.175 linhas totais (23.168 de código), 870 parágrafos |
| Copybooks (`.cpy`) | **62** | 41 estruturas de dados/controle + 21 copybooks BMS |
| Mapas BMS (`.bms`) | **21** | Telas 3270 cobrindo 25 transações CICS |
| Jobs JCL / PROCs | **46 / 2** | Malha diária, semanal, mensal, utilitários e carga |
| Rotinas Assembler (`.asm`) | **2** | `MVSWAIT` e `COBDATFT` (+ 2 macros) |
| Definições CICS CSD | **4** | Core + IMS/DB2/MQ + TranType DB2 + VSAM/MQ |
| DDLs DB2 / DCLGEN | **6 / 3** | `AUTHFRDS`, `TRANSACTION_TYPE`, `TRANSACTION_TYPE_CATEGORY` |
| Definições IMS (DBD / PSB) | **4 / 4** | Base HIDAM `DBPAUTP0` / `DBPAUTX0` (`PAUTSUM0` -> `PAUTDTL1`) |

## Documentação HTML offline

Abra [`docs/site/index.html`](./docs/site/index.html) no navegador a partir de uma cópia local do repositório. O site funciona via `file://`, sem servidor nem conexão, e inclui fluxos, fichas técnicas, busca, grafo de dependências e a proposta de modernização em Amazon ECS sobre EC2.

Para regenerar o site após atualizar o código-fonte, os catálogos ou os guias, execute `python3 tools/generate_site.py` na raiz. O gerador usa a biblioteca padrão do Python e o vis-network já incluído em `docs/site/vendor/`. Se o código legado mudar, atualize antes o catálogo com `python3 tools/extract_carddemo.py`.

## Backlog de modernização

Abra [Épicos e histórias no site offline](./docs/site/index.html#epicos) para explorar as ondas 0–4, com épicos, histórias de usuário, critérios de aceite, subtarefas e referências ao legado. A proposta usa Java 21 em Amazon ECS para serviços e jobs, e Python para migração, reconciliação e apoio operacional. O blueprint recomenda Fargate; o desenho do site usa capacidade EC2. O backlog inclui a decisão de capacidade na Onda 0.

Edite o [JSON do backlog](./docs/backlog/backlog.json), fonte de verdade estruturada conforme o [esquema](./docs/backlog/backlog.schema.json). Prioridades P0, P1 e P2 representam, respectivamente, itens críticos, importantes e complementares. As estimativas são iniciais: pontos para histórias (somados nos épicos), horas para subtarefas.

Na raiz, execute `python3 tools/export_backlog.py` para validar e atualizar o [CSV](./docs/backlog/backlog.csv), e `python3 tools/generate_site.py` para atualizar o site e seu download offline. O CSV contém uma linha por item e IDs estáveis de item e pai.

- **Jira:** mapeie `ID`, `Parent`, `Title` e `Work Item Type` para os campos de ID externo, pai, resumo e tipo. Mapeie `User Story` para o tipo de história e `Sub-task` para um tipo de subtarefa habilitado no projeto.
- **Azure DevOps:** converta `Sub-task` em `Task` e adapte os demais tipos ao processo do projeto. Use as colunas de ID/pai como referência para vincular os itens após a importação; os IDs do backlog não são IDs internos do Azure DevOps.

## Estrutura do Repositório

- [`docs/01-visao-geral-e-inventario.md`](./docs/01-visao-geral-e-inventario.md) — Visão executiva, arquitetura legada (As-Is) e principais descobertas
- [`docs/02-simbolos-instrucoes-operacoes.md`](./docs/02-simbolos-instrucoes-operacoes.md) — Símbolos, frequência de verbos COBOL, operações `EXEC CICS`/`SQL`/`DLI`/`MQ`, `ALTER`/`GO TO` e grafo de chamadas
- [`docs/03-catalogo-programas-cobol.md`](./docs/03-catalogo-programas-cobol.md) — Ficha técnica completa dos 44 programas COBOL
- [`docs/04-modelo-dados-e-copybooks.md`](./docs/04-modelo-dados-e-copybooks.md) — Datasets VSAM KSDS/AIX, DER lógico, 62 copybooks, DDLs DB2 e DBDs/PSBs IMS
- [`docs/05-sistema-online-cics-e-bms.md`](./docs/05-sistema-online-cics-e-bms.md) — 25 transações CICS, fluxo de navegação `XCTL`/`LINK`, 21 telas BMS e segurança
- [`docs/06-sistema-batch-jcl-e-schedulers.md`](./docs/06-sistema-batch-jcl-e-schedulers.md) — 46 JCLs, 2 PROCs, Assembler, utilitários mainframe e cadeias CA-7/Control-M
- [`docs/07-modulos-opcionais-ims-db2-mq.md`](./docs/07-modulos-opcionais-ims-db2-mq.md) — Deep-dive nos 3 módulos opcionais (IMS+DB2+MQ com 2PC, TranType DB2 e VSAM+MQ)
- [`docs/08-blueprint-modernizacao-java-aws.md`](./docs/08-blueprint-modernizacao-java-aws.md) — Arquitetura-alvo Java 21 / Spring Boot / Spring Batch em containers na AWS (ECS Fargate / EKS), decomposição em microserviços e roadmap por ondas
- [`docs/catalog/`](./docs/catalog/) — Catálogos JSON determinísticos gerados pelo extrator estático
- [`tools/extract_carddemo.py`](./tools/extract_carddemo.py) e [`tools/generate_docs.py`](./tools/generate_docs.py) — Scripts reprodutíveis de extração e geração de documentação
- [`legacy-carddemo/`](./legacy-carddemo/) — Código-fonte original de referência (`app/` e `diagrams/`) do `aws-samples/aws-mainframe-modernization-carddemo` (Apache-2.0) para indexação conjunta na DeepWiki
