# 02 — Catálogo de Símbolos, Instruções e Operações

Este documento consolida todos os **símbolos** (programas, parágrafos, estruturas de dados, copybooks, mapas, transações), **instruções COBOL** e **operações de middleware** (`EXEC CICS`, `EXEC SQL`, `EXEC DLI`/`CBLTDLI`, `IBM MQ`, `CALL`) extraídos de forma determinística dos 44 programas COBOL do AWS CardDemo (Core + 3 módulos opcionais).

## 1. Resumo Quantitativo de Símbolos

| Categoria de Símbolo | Quantidade | Observação |
|---|---:|---|
| Programas COBOL (`PROGRAM-ID`) | 44 | 30,175 linhas totais (23,168 linhas de código) |
| Parágrafos (`PROCEDURE DIVISION`) | 870 | Unidades de fluxo e `PERFORM` |
| Estruturas de dados nível `01` (em programas) | 426 | Working-Storage, File e Linkage Section |
| Condições nível `88` (em programas) | 840 | Flags e domínios booleanos/enumerados |
| Cláusulas `REDEFINES` (em programas) | 103 | Sobreposição de memória / unions |
| Cláusulas `OCCURS` (em programas) | 45 | Arrays fixos e variáveis (`DEPENDING ON`) |
| Copybooks (`.cpy`) | 62 | Layouts de registro, COMMAREA e mapas BMS |
| Mapas de Tela BMS (`.bms`) | 21 | Telas 3270 (24×80) |
| Jobs JCL / PROCs | 46 / 2 | Malha batch, utilitários e carga |
| Rotinas Assembler (`.asm`) | 2 | `MVSWAIT` e `COBDATFT` |

## 2. Frequência Global de Instruções (Verbos COBOL)

Contagem exata na `PROCEDURE DIVISION` (excluindo comentários, literais e blocos `EXEC ... END-EXEC`), com equivalência alvo em Java:

| Instrução COBOL | Ocorrências | Impacto / Mapeamento para Java |
|---|---:|---|
| `MOVE` | 4,045 | Atribuição de campos, conversões implícitas de formato e padding de strings/números |
| `PERFORM` | 1,247 | Chamada de métodos privados e loops (`PERFORM UNTIL`, `PERFORM VARYING`) |
| `IF` | 1,049 | Condicionais (`if/else`); atenção a condições nível 88 e comparações alfanuméricas |
| `SET` | 864 | Atribuição de flags booleanas (`88-level`), índices de tabela e ponteiros |
| `DISPLAY` | 391 | Logging estruturado (SLF4J/Logback) ou saída stdout de jobs batch |
| `EXIT` | 367 | Retorno de método / fim de bloco (`return`) |
| `CONTINUE` | 271 | No-op explícito em ramos condicionais |
| `EVALUATE` | 186 | `switch` moderno (Java 21 pattern matching / switch expressions) |
| `GO TO` | 185 | **Ponto de atenção**: refatorar para controle estruturado (métodos/early return) |
| `STRING` | 120 | Concatenação com `StringBuilder` / `String.format` |
| `WRITE` | 117 | Escrita em repositório/banco ou `ItemWriter` (Spring Batch) / S3 |
| `ADD` | 99 | Aritmética decimal (`BigDecimal.add` para valores monetários) |
| `INITIALIZE` | 85 | Construtores/DTOs Java com valores padrão |
| `COMPUTE` | 79 | Expressões aritméticas com `BigDecimal` e `RoundingMode` explícito |
| `CALL` | 62 | Injeção de dependência / chamada a serviço ou biblioteca Java |
| `OPEN` | 53 | Abertura de cursor/stream/repositório gerenciado pelo Spring |
| `CLOSE` | 50 | Fechamento gerenciado por `try-with-resources` / Spring Batch |
| `READ` | 34 | Leitura em repositório JPA/JDBC ou `ItemReader` (Spring Batch) |
| `GOBACK` | 22 | Retorno ao chamador (`return`) |
| `SUBTRACT` | 17 | Aritmética decimal (`BigDecimal.subtract`) |
| `INSPECT` | 15 | Regex / `String.replace` / contagem de caracteres |
| `ACCEPT` | 12 | Leitura de data/hora do sistema (`Clock` / `LocalDateTime`) ou `SYSIN` |
| `ALTER` | 4 | **Crítico (fluxo auto-modificável em `CBSTM03A`)**: converter em máquina de estados / Strategy |
| `REWRITE` | 3 | `UPDATE` transacional em banco relacional |
| `ENTRY` | 3 | Ponto de entrada alternativo (IMS `DLITCBL` / sub-rotinas) -> método dedicado |
| `STOP RUN` | 2 | Encerramento do processo batch (`ExitCode`) |
| `UNSTRING` | 1 | `String.split` / parser dedicado |
| `SEARCH` | 1 | Busca em `List`/`Map` ou consulta indexada |

## 3. Operações de Middleware Extraídas

### 3.1 Operações `EXEC CICS`

| Operação CICS | Ocorrências | Equivalente Alvo (Java / AWS) |
|---|---:|---|
| `XCTL PROGRAM` | 32 | Roteamento / navegação entre controllers ou rotas SPA (sem retorno) |
| `SEND MAP` | 26 | Resposta JSON da API REST renderizada pelo frontend React/Angular |
| `RETURN TRANSID` | 24 | Stateless REST + estado de sessão/navegação no cliente ou Redis |
| `RECEIVE MAP` | 21 | Request payload JSON (DTO validado via Bean Validation) |
| `READ DATASET` | 21 | `SELECT` por chave primária (Aurora PostgreSQL / DynamoDB) |
| `SYNCPOINT` | 14 | `@Transactional` commit (Spring Transaction Management) |
| `RETURN` | 14 | Retorno HTTP / fim de execução do handler |
| `HANDLE ABEND` | 10 | `@ControllerAdvice` / handler global de exceções |
| `SEND TEXT` | 9 | Resposta de erro/mensagem de texto ou HTTP status + body |
| `READ FILE` | 6 | `SELECT` por chave primária / índice alternativo |
| `STARTBR DATASET` | 6 | Início de paginação (`Pageable` / keyset pagination `WHERE id >= ?`) |
| `READPREV DATASET` | 6 | Página anterior (`ORDER BY id DESC LIMIT N`) |
| `SEND` | 5 | Substituir por componente Spring/AWS |
| `ABEND` | 5 | Exceção de negócio/sistema + alerta CloudWatch |
| `ASKTIME` | 5 | `Instant.now(clock)` |
| `FORMATTIME` | 5 | `DateTimeFormatter` |
| `ENDBR DATASET` | 4 | Fechamento automático de cursor/paginação |
| `READNEXT DATASET` | 4 | Próxima página (`ORDER BY id ASC LIMIT N`) |
| `REWRITE FILE` | 3 | `UPDATE` com controle de concorrência otimista (`@Version`) |
| `WRITE DATASET` | 3 | `INSERT` em tabela relacional |
| `RETRIEVE` | 3 | Consumo de mensagem disparada assincronamente (SQS/MQ listener) |
| `SYNCPOINT ROLLBACK` | 2 | Rollback transacional (`@Transactional` / Saga compensatória) |
| `REWRITE DATASET` | 2 | `UPDATE` com controle de concorrência otimista (`@Version`) |
| `ENDBR FILE` | 2 | Fechamento automático de cursor/paginação |
| `WRITEQ TD` | 2 | **Trigger de batch (`QUEUE('JOBS')` -> `INTRDR`)**: publicar evento no SQS/EventBridge para disparar AWS Batch / Step Functions |
| `ASSIGN` | 2 | Contexto de execução / metadata da requisição |
| `HANDLE CONDITION` | 1 | Substituir por componente Spring/AWS |
| `INQUIRE PROGRAM` | 1 | Feature flag / descoberta de serviço |
| `DELETE DATASET` | 1 | `DELETE` em tabela relacional |
| `LINK PROGRAM` | 1 | Chamada síncrona a serviço/módulo interno (ou cliente REST/gRPC) |

### 3.2 Operações `EXEC SQL` (DB2)

| Operação SQL | Ocorrências | Observação |
|---|---:|---|
| `INCLUDE` | 11 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |
| `UPDATE` | 4 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |
| `INSERT` | 3 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |
| `DELETE` | 3 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |
| `FETCH` | 3 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |
| `DECLARE` | 2 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |
| `SELECT` | 2 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |
| `OPEN` | 2 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |
| `CLOSE` | 2 | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |

### 3.3 Operações IMS (`EXEC DLI` e `CALL 'CBLTDLI'`)

| Operação DLI | Ocorrências | Significado IMS | Equivalente Relacional (PostgreSQL) |
|---|---:|---|---|
| `SCHD` | 6 | Schedule PSB | Abertura de sessão/conexão transacional |
| `GNP` | 5 | Get Next within Parent | `SELECT ... FROM child WHERE parent_id = ?` |
| `TERM` | 4 | Terminate PSB | Encerramento/commit da unidade de trabalho |
| `GU` | 3 | Get Unique | `SELECT ... WHERE pk = ?` |
| `DLET` | 2 | Delete segment | `DELETE FROM ... WHERE pk = ?` (cascata nos filhos) |
| `REPL` | 2 | Replace segment | `UPDATE ... WHERE pk = ?` |
| `ISRT` | 2 | Insert segment | `INSERT INTO ...` |
| `GN` | 1 | Get Next | `SELECT ... ORDER BY pk LIMIT 1` (cursor) |
| `CHKP` | 1 | Checkpoint | Commit de chunk no Spring Batch |

### 3.4 Operações IBM MQ (`CALL 'MQ*'`) 

| Chamada MQ | Ocorrências | Equivalente AWS |
|---|---:|---|
| `MQOPEN` | 7 | Conexão/criação de producer ou consumer (Amazon MQ / SQS) |
| `MQCLOSE` | 7 | Fechamento gerenciado pelo Spring JMS / AWS SDK |
| `MQPUT` | 4 | Envio de mensagem (`JmsTemplate.convertAndSend` / `SqsClient.sendMessage`) |
| `MQGET` | 3 | Consumo (`@JmsListener` / `@SqsListener`) |
| `MQPUT1` | 1 | Envio one-shot (`SqsClient.sendMessage`) |

## 4. Padrões Legados Críticos para Modernização

### 4.1 Programas com `ALTER` (fluxo auto-modificável) e alto uso de `GO TO`

| Programa | Módulo | `ALTER` | `GO TO` | Linhas | Risco na Migração |
|---|---|---:|---:|---:|---|
| `CBSTM03A` | `core` | 4 | 14 | 924 | ALTO — exige redesenho estrutural (state machine) |
| `COACTUPC` | `core` | 0 | 51 | 4236 | MÉDIO — refatorar fluxo em métodos |
| `COTRTLIC` | `app-transaction-type-db2` | 0 | 28 | 2098 | MÉDIO — refatorar fluxo em métodos |
| `COTRTUPC` | `app-transaction-type-db2` | 0 | 23 | 1702 | MÉDIO — refatorar fluxo em métodos |
| `COCRDUPC` | `core` | 0 | 21 | 1560 | MÉDIO — refatorar fluxo em métodos |
| `COCRDLIC` | `core` | 0 | 16 | 1459 | MÉDIO — refatorar fluxo em métodos |
| `CBSTM03B` | `core` | 0 | 13 | 230 | BAIXO — early returns |
| `COACTVWC` | `core` | 0 | 9 | 941 | BAIXO — early returns |
| `COCRDSLC` | `core` | 0 | 9 | 887 | BAIXO — early returns |
| `CORPT00C` | `core` | 0 | 1 | 649 | BAIXO — early returns |

### 4.2 Grafo de Chamadas Inter-Programas (`XCTL`, `LINK`, `CALL`)

| Origem | Destino | Mecanismo |
|---|---|---|
| `CBACT01C` | `CEE3ABD` | `CALL_STATIC` |
| `CBACT01C` | `COBDATFT` | `CALL_STATIC` |
| `CBACT02C` | `CEE3ABD` | `CALL_STATIC` |
| `CBACT03C` | `CEE3ABD` | `CALL_STATIC` |
| `CBACT04C` | `CEE3ABD` | `CALL_STATIC` |
| `CBCUS01C` | `CEE3ABD` | `CALL_STATIC` |
| `CBEXPORT` | `CEE3ABD` | `CALL_STATIC` |
| `CBIMPORT` | `CEE3ABD` | `CALL_STATIC` |
| `CBSTM03A` | `CBSTM03B` | `CALL_STATIC` |
| `CBSTM03A` | `CEE3ABD` | `CALL_STATIC` |
| `CBTRN01C` | `CEE3ABD` | `CALL_STATIC` |
| `CBTRN02C` | `CEE3ABD` | `CALL_STATIC` |
| `CBTRN03C` | `CEE3ABD` | `CALL_STATIC` |
| `COACCT01` | `MQCLOSE` | `CALL_STATIC` |
| `COACCT01` | `MQGET` | `CALL_STATIC` |
| `COACCT01` | `MQOPEN` | `CALL_STATIC` |
| `COACCT01` | `MQPUT` | `CALL_STATIC` |
| `COACTUPC` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COACTVWC` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COADM01C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COBIL00C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COBSWAIT` | `MVSWAIT` | `CALL_STATIC` |
| `COCRDLIC` | `CCARD-NEXT-PROG` | `CICS_XCTL` |
| `COCRDLIC` | `LIT-MENUPGM` | `CICS_XCTL` |
| `COCRDSLC` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COCRDUPC` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `CODATE01` | `MQCLOSE` | `CALL_STATIC` |
| `CODATE01` | `MQGET` | `CALL_STATIC` |
| `CODATE01` | `MQOPEN` | `CALL_STATIC` |
| `CODATE01` | `MQPUT` | `CALL_STATIC` |
| `COMEN01C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COPAUA0C` | `IF` | `CALL_DYNAMIC` |
| `COPAUA0C` | `MQCLOSE` | `CALL_STATIC` |
| `COPAUA0C` | `MQGET` | `CALL_STATIC` |
| `COPAUA0C` | `MQOPEN` | `CALL_STATIC` |
| `COPAUA0C` | `MQPUT1` | `CALL_STATIC` |
| `COPAUS0C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COPAUS1C` | `WS-PGM-AUTH-FRAUD` | `CICS_LINK` |
| `COPAUS1C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `CORPT00C` | `CSUTLDTC` | `CALL_STATIC` |
| `CORPT00C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COSGN00C` | `COADM01C` | `CICS_XCTL` |
| `COSGN00C` | `COMEN01C` | `CICS_XCTL` |
| `COTRN00C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COTRN01C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COTRN02C` | `CSUTLDTC` | `CALL_STATIC` |
| `COTRN02C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COTRTLIC` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COTRTLIC` | `LIT-ADDTPGM` | `CICS_XCTL` |
| `COTRTUPC` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COUSR00C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COUSR01C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COUSR02C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `COUSR03C` | `CDEMO-TO-PROGRAM` | `CICS_XCTL` |
| `CSUTLDTC` | `CEEDAYS` | `CALL_STATIC` |
| `DBUNLDGS` | `FAILED` | `CALL_DYNAMIC` |
| `DBUNLDGS` | `CBLTDLI` | `CALL_STATIC` |
| `PAUDBLOD` | `FAIL` | `CALL_DYNAMIC` |
| `PAUDBLOD` | `THRU` | `CALL_DYNAMIC` |
| `PAUDBLOD` | `TO` | `CALL_DYNAMIC` |
| `PAUDBLOD` | `CBLTDLI` | `CALL_STATIC` |
| `PAUDBUNL` | `FAILED` | `CALL_DYNAMIC` |
| `PAUDBUNL` | `CBLTDLI` | `CALL_STATIC` |
