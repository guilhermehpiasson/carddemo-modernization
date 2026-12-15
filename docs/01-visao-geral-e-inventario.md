# 01 — Visão Geral Executiva e Inventário Completo (AWS CardDemo)

## 1. Objetivo desta Documentação

Este repositório concentra a **engenharia reversa completa** do **AWS Mainframe Modernization CardDemo** (`aws-samples/aws-mainframe-modernization-carddemo`), cobrindo o **núcleo Core** e os **3 módulos opcionais**, com extração determinística de símbolos, instruções, operações de middleware, estruturas de dados, telas 3270 e malha batch.

O resultado serve como **insumo técnico completo** para o desenho e a execução da **modernização para Java (Spring Boot / Spring Batch) em containers na AWS**, pronto para consulta humana, indexação na **DeepWiki** e uso por **Devin Bots**.

---

## 2. Escopo Analisado (100% do Código-Fonte)

| Módulo | Escopo Funcional | Programas COBOL | Copybooks | Mapas BMS | JCLs | Outros Artefatos |
|---|---|---:|---:|---:|---:|---|
| **`core`** | Sign-on, Menus, Contas, Cartões, Transações, Pagamento de Fatura, Relatórios, Usuários, Export/Import, Juros, Extratos | 31 | 47 | 17 | 38 | 2 ASM (`MVSWAIT`, `COBDATFT`), 2 MAC, 2 PROCs, 1 CSD, CA-7, Control-M |
| **`app-authorization-ims-db2-mq`** | Autorização de cartão em tempo real via MQ, histórico em IMS HIDAM, marcação de fraude em DB2 (2PC) e expurgo batch | 8 | 11 | 2 | 5 | 4 DBD, 4 PSB, 2 DDL, 1 DCL, 1 CSD |
| **`app-transaction-type-db2`** | CRUD de Tipos/Categorias de Transação em DB2 com cursores forward/backward e extração batch para VSAM | 3 | 4 | 2 | 3 | 4 DDL, 2 DCL, 7 CTL, 1 CSD |
| **`app-vsam-mq`** | Consulta assíncrona de data do sistema (`CDRD`) e detalhes de conta (`CDRA`) via IBM MQ + VSAM | 2 | 0 | 0 | 0 | 1 CSD |
| **TOTAL** | **Aplicação Completa** | **44** | **62** | **21** | **46** | **4 CSD, 6 DDL, 3 DCL, 8 IMS, 2 ASM, 2 PROCs** |

---

## 3. Métricas de Código Extraídas

- **Total de linhas COBOL:** `30.175` linhas (`23.168` linhas de código executável/declaratório)
- **Parágrafos (`PROCEDURE DIVISION`):** `870`
- **Classificação dos 44 programas COBOL:**
  - `ONLINE_CICS`: **17** programas (Core)
  - `BATCH`: **12** programas (Core)
  - `BATCH_IMS`: **4** programas (`CBPAUP0C`, `DBUNLDGS`, `PAUDBLOD`, `PAUDBUNL`)
  - `ONLINE_CICS_DB2`: **3** programas (`COTRTLIC`, `COTRTUPC`, `COPAUS2C`)
  - `ONLINE_CICS_IMS`: **2** programas (`COPAUS0C`, `COPAUS1C`)
  - `ONLINE_CICS_MQ`: **2** programas (`COACCT01`, `CODATE01`)
  - `ONLINE_CICS_IMS_MQ`: **1** programa (`COPAUA0C`)
  - `BATCH_DB2`: **1** programa (`COBTUPDT`)
  - `SUBROUTINE`: **2** programas (`CBSTM03B`, `CSUTLDTC`)

---

## 4. Arquitetura Legada (As-Is)

```mermaid
flowchart TB
    subgraph Online["CICS Online (25 Transações / 21 Telas BMS 3270)"]
        TERM[Terminal 3270] --> CICS_CORE[Core CICS<br/>COSGN00C, COMEN01C, COADM01C,<br/>Contas, Cartões, Transações, BillPay, Usuários]
        TERM --> CICS_DB2[Módulo TranType DB2<br/>COTRTLIC, COTRTUPC]
        TERM --> CICS_AUTH[Módulo Autorizações<br/>COPAUS0C, COPAUS1C, COPAUS2C]
        MQ_CLI[POS / Clientes MQ] --> MQ[(IBM MQ Queues)]
        MQ --> CICS_MQ[COPAUA0C / COACCT01 / CODATE01]
    end

    subgraph Data["Persistência Mainframe"]
        VSAM[(VSAM KSDS + AIX<br/>8 Datasets Online + Batch)]
        IMS[(IMS DB HIDAM<br/>DBPAUTP0 / DBPAUTX0)]
        DB2[(IBM DB2<br/>AUTHFRDS, TRANSACTION_TYPE,<br/>TRANSACTION_TYPE_CATEGORY)]
        GDG[(Datasets Sequenciais / GDG)]
    end

    subgraph Batch["Malha Batch (46 JCLs / CA-7 / Control-M)"]
        SCHED[CA-7 / Control-M] --> JCL[Jobs Batch COBOL + Utilitários<br/>POSTTRAN, INTCALC, CREASTMT,<br/>TRANREPT, CBPAUP0J, CBEXPORT/IMPORT]
        JCL --> ASM[Assembler<br/>MVSWAIT / COBDATFT]
    end

    CICS_CORE --> VSAM
    CICS_CORE -->|WRITEQ TD JOBS -> INTRDR| JCL
    CICS_DB2 --> DB2
    CICS_AUTH --> IMS
    CICS_AUTH --> DB2
    CICS_MQ --> VSAM
    CICS_MQ --> IMS
    JCL --> VSAM
    JCL --> IMS
    JCL --> DB2
    JCL --> GDG
```

---

## 5. Principais Descobertas Técnicas para Modernização

1. **Padrão `ALTER` auto-modificável (`CBSTM03A`):** 4 instruções `ALTER` + 14 `GO TO` na geração de extratos (`CREASTMT`). Exige reescrita estruturada (State Machine / Template Engine Java) — nunca tradução literal.
2. **Acoplamento Online -> Batch via `INTRDR`:** `CORPT00C` submete JCL dinamicamente gravando linhas JCL na Transient Data Queue `JOBS` (`EXEC CICS WRITEQ TD`). Na AWS, deve virar um evento assíncrono (EventBridge / SQS) disparando um job Spring Batch.
3. **Janela de indisponibilidade `CLOSEFIL` / `OPENFIL`:** O batch fecha arquivos VSAM no CICS antes de rodar (`POSTTRAN`, `INTCALC`, `CREASTMT`) para evitar conflito de lock. Em **Aurora PostgreSQL**, transações MVCC eliminam a necessidade de derrubar o online.
4. **Two-Phase Commit (2PC) IMS + DB2 (`COPAUS1C` + `COPAUS2C`):** Marcação de fraude grava no DB2 (`AUTHFRDS`) e atualiza o segmento no IMS (`DBPAUTP0`) sob `EXEC CICS SYNCPOINT` / `ROLLBACK`. Ao consolidar ambos no mesmo cluster **Aurora PostgreSQL** (ou via Outbox/Saga), o 2PC distribuído é eliminado.
5. **Aritmética financeira (`COMP-3` / Zoned Decimal) e `REDEFINES`:** Copybooks como `CVEXPORT` (exportação multi-registro com `REDEFINES`), `CVACT01Y` (`PIC S9(10)V99`) e `CVTRA05Y` exigem `java.math.BigDecimal` com escala/arredondamento explícitos e mapeamento polimórfico limpo.
6. **Segurança legada (`USRSEC`):** Senhas armazenadas sem hash em arquivo VSAM e validação em `COSGN00C`. Deve ser substituída por **Amazon Cognito** (OAuth2/OIDC + RBAC `ADMIN`/`USER`).

---

## 6. Navegação da Documentação

- [02 — Símbolos, Instruções e Operações](./02-simbolos-instrucoes-operacoes.md)
- [03 — Catálogo Completo de Programas COBOL (44)](./03-catalogo-programas-cobol.md)
- [04 — Modelo de Dados, Copybooks, VSAM, DB2 e IMS](./04-modelo-dados-e-copybooks.md)
- [05 — Sistema Online CICS e Telas BMS](./05-sistema-online-cics-e-bms.md)
- [06 — Sistema Batch, JCL, Assembler e Schedulers](./06-sistema-batch-jcl-e-schedulers.md)
- [07 — Módulos Opcionais (IMS, DB2, MQ)](./07-modulos-opcionais-ims-db2-mq.md)
- [08 — Blueprint de Modernização para Java em Containers na AWS](./08-blueprint-modernizacao-java-aws.md)
- [Catálogos JSON determinísticos](./catalog/summary.json)
