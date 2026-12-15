# 07 — Deep-Dive nos Módulos Opcionais (IMS, DB2 e MQ)

Além do Core (CICS/VSAM/JCL), o CardDemo inclui **3 módulos opcionais** que exercitam integrações corporativas críticas de mainframe: banco hierárquico **IMS DB**, banco relacional **DB2** (SQL estático + cursores + 2PC) e mensageria **IBM MQ**.

---

## 1. Módulo `app-authorization-ims-db2-mq` — Autorizações de Cartão e Fraude

### 1.1 Propósito e Fluxo Ponta a Ponta
Simula o processamento em tempo real de autorizações de cartão de crédito originadas por POS/emuladores externos via **IBM MQ**, armazenamento hierárquico em **IMS DB (HIDAM)**, consulta/gestão online em **CICS**, marcação de fraude em **DB2** com **Two-Phase Commit (2PC)** e expurgo diário em **Batch BMP**.

```mermaid
sequenceDiagram
    participant POS as Cliente / POS (MQ)
    participant MQ as IBM MQ (Req/Reply)
    participant CP00 as COPAUA0C (CICS+IMS+MQ)
    participant VSAM as VSAM (CCXREF/ACCTDAT/CUSTDAT)
    participant IMS as IMS HIDAM (DBPAUTP0)
    participant CPVD as COPAUS1C -> COPAUS2C
    participant DB2 as DB2 (AUTHFRDS)

    POS->>MQ: Requisição de Autorização (CSV/Fixed)
    MQ->>CP00: Trigger CICS Transação CP00 (MQGET)
    CP00->>VSAM: Consulta CCXREF -> ACCTDAT -> CUSTDAT
    CP00->>CP00: Valida limite disponível, validade e regras
    CP00->>IMS: EXEC DLI ISRT/REPL (PAUTSUM0 + PAUTDTL1)
    CP00->>MQ: MQPUT Resposta (Aprovado/Negado + Auth Code)
    MQ->>POS: Resposta ao POS
    Note over CPVD,DB2: Operador analisa autorização pendente (CPVS -> CPVD)
    CPVD->>CPVD: Marca fraude -> EXEC CICS LINK COPAUS2C
    CPVD->>DB2: INSERT/DELETE CARDDEMO.AUTHFRDS
    CPVD->>IMS: EXEC DLI REPL (atualiza flag de fraude)
    CPVD->>CPVD: EXEC CICS SYNCPOINT (2PC IMS + DB2)
```

### 1.2 Componentes Extraídos
- **Programas COBOL (8):**
  - `COPAUA0C` (`CP00`): Listener MQ acionado pelo CICS (`MQOPEN`, `MQGET`, `MQPUT`, `MQCLOSE`), lê VSAM (`CCXREF`, `ACCTDAT`, `CUSTDAT`), aplica regras de aprovação/rejeição e persiste no IMS (`EXEC DLI SCHD/GU/ISRT/REPL/TERM`).
  - `COPAUS0C` (`CPVS`, mapa `COPAU00`): Resumo de autorizações pendentes por conta (`PAUTSUM0` + `GNP` nos filhos `PAUTDTL1`).
  - `COPAUS1C` (`CPVD`, mapa `COPAU01`): Detalhe de autorização + ação de marcar/desmarcar fraude (chama `COPAUS2C` via `EXEC CICS LINK` e executa `SYNCPOINT` / `SYNCPOINT ROLLBACK`).
  - `COPAUS2C`: Subprograma CICS/DB2 que executa `INSERT` / `DELETE` na tabela `AUTHFRDS` (`SQLCODE` tratado).
  - `CBPAUP0C` (`CBPAUP0J`): Batch IMS BMP que expurga autorizações expiradas (`DLET`) e ajusta saldo/crédito no resumo (`REPL`) com checkpoints (`CHKP`).
  - `PAUDBLOD`, `PAUDBUNL`, `DBUNLDGS`: Utilitários batch IMS (`CALL 'CBLTDLI'`) para carga inicial e descarga da base HIDAM.
- **Estruturas IMS:** DBD primário `DBPAUTP0` (HIDAM, raiz `PAUTSUM0` + filho `PAUTDTL1`), índice primário `DBPAUTX0`, PSBs `PSBPAUTB` (BMP) e `PSBPAUTL` (Load).
- **Tabela DB2:** `AUTHFRDS` (chave composta `CARD_NUM` + `AUTH_TS`, dados da transação, merchant e flag de fraude).

### 1.3 Estratégia de Modernização (Java + AWS)
- **IMS HIDAM -> Aurora PostgreSQL:** Converter a hierarquia `PAUTSUM0` (pai) -> `PAUTDTL1` (filhos) em duas tabelas relacionais (`pending_auth_summary` e `pending_auth_detail`) com `FK ON DELETE CASCADE` e índice em `(acct_id, auth_ts DESC)`.
- **Eliminação do 2PC:** Mantendo `pending_auth_*` e `auth_fraud` no mesmo banco Aurora PostgreSQL (ou schema do domínio `authorization-service`), o `SYNCPOINT` vira um único `@Transactional` Spring.
- **MQ -> Amazon MQ (ActiveMQ/RabbitMQ) ou SQS:** Se clientes externos exigem protocolo JMS/AMQP, usar **Amazon MQ**; para arquitetura 100% cloud-native, **Amazon SQS** (FIFO para ordenação por conta/cartão) com `request-reply` ou webhooks.
- **Expurgo `CBPAUP0C` -> Spring Batch / Scheduled ECS Task:** Job diário idempotente com chunks paginados substituindo `CHKP`.

---

## 2. Módulo `app-transaction-type-db2` — Gestão de Tipos de Transação (DB2)

### 2.1 Propósito e Componentes
Substitui/estende os arquivos VSAM de domínio (`TRANTYPE` e `TRANCATG`) com tabelas relacionais **DB2** e SQL estático embutido:
- **Tabelas DB2:**
  - `CARDDEMO.TRANSACTION_TYPE` (`TR_TYPE CHAR(2)` PK, `TR_DESCRIPTION VARCHAR(50)`)
  - `CARDDEMO.TRANSACTION_TYPE_CATEGORY` (`TRC_TYPE_CODE CHAR(2)` FK -> `TRANSACTION_TYPE`, `TRC_TYPE_CATEGORY CHAR(4)`, descrição)
- **Programas Online (2):**
  - `COTRTLIC` (`CTLI`, mapa `COTRTLI`, 2.098 LOC, 16 `EXEC SQL`, 28 `GO TO`): Listagem paginada com **cursores DB2 forward e backward**, atualização inline e exclusão com checagem de integridade referencial.
  - `COTRTUPC` (`CTTU`, mapa `COTRTUP`, 1.702 LOC, 7 `EXEC SQL`, 23 `GO TO`): Inclusão e alteração de tipos de transação com SQL estático e tratamento de `SQLCODE`.
- **Programas/Jobs Batch (3 JCLs, 1 COBOL):**
  - `CREADB21`: Cria database/tabelas via `DSNTEP4`.
  - `TRANEXTR`: Extrai dados do DB2 via `DSNTIAUL` para gerar arquivos compatíveis com os jobs batch VSAM do Core.
  - `MNTTRDB2` (`COBTUPDT`): Manutenção batch de tipos de transação via arquivo de entrada + SQL (`INSERT`/`UPDATE`/`DELETE`).

### 2.2 Estratégia de Modernização (Java + AWS)
- Migrar diretamente para o microserviço `reference-data-service` (ou módulo `transaction-catalog` dentro do `transaction-service`) em **Spring Boot + Spring Data JPA** sobre **Aurora PostgreSQL**.
- O job de sincronização `TRANEXTR` (DB2 -> VSAM) **deixa de existir** assim que o Core consumir diretamente do Aurora PostgreSQL (fonte única da verdade).
- Cursores forward/backward de `COTRTLIC` viram paginação REST padrão (`Pageable` / keyset pagination).

---

## 3. Módulo `app-vsam-mq` — Extrações e Consultas via MQ + VSAM

### 3.1 Propósito e Componentes
Demonstra integração assíncrona request/reply entre sistemas externos e o CICS via **IBM MQ**:
- `CODATE01` (`CDRD`, 524 LOC, 9 chamadas MQ): Recebe mensagem `DATE` na fila de requisição (`CARDDEMO.REQUEST.QUEUE`), obtém data do sistema (`EXEC CICS ASKTIME` + `FORMATTIME`) e devolve na fila de resposta (`CARDDEMO.RESPONSE.QUEUE`).
- `COACCT01` (`CDRA`, 620 LOC, 9 chamadas MQ): Recebe `ACCT` + `ACCOUNT-NUMBER` (11 dígitos) via MQ, consulta o VSAM `ACCTDAT` e publica os dados da conta na fila de resposta.

### 3.2 Estratégia de Modernização (Java + AWS)
- Para novos consumidores: expor endpoints REST síncronos (`GET /api/v1/accounts/{accountId}` e `GET /api/v1/system/date`) atrás de **Amazon API Gateway / ALB**.
- Para consumidores legados que dependem de filas: manter um adaptador **Spring JMS (Amazon MQ)** ou **Spring Cloud AWS SQS** no `account-service` preservando o contrato de correlação (`CorrelationId` / `ReplyTo`).
