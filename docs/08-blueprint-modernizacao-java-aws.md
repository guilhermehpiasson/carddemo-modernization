# 08 — Blueprint de Modernização: Java em Containers na AWS

Este documento transforma os achados da engenharia reversa (`docs/01` a `docs/07`) em insumos prontos para **desenho da solução-alvo** e **execução da migração** do AWS CardDemo para **Java 21 (Spring Boot 3 / Spring Batch 5)** em **containers na AWS**.

---

## 1. Arquitetura-Alvo de Referência (AWS Containers)

```mermaid
flowchart TB
    subgraph Edge["Borda, Frontend & Identidade"]
        CF[CloudFront + S3<br/>SPA React/TypeScript<br/>substitui 21 Telas BMS]
        COG[Amazon Cognito<br/>OAuth2 / OIDC / RBAC<br/>substitui USRSEC + RACF]
        ALB[Application Load Balancer /<br/>Amazon API Gateway]
    end

    subgraph Compute["AWS ECS Fargate (ou EKS) — Microserviços Java 21 / Spring Boot 3"]
        SVC_ACCT[account-customer-service<br/>COACTVWC, COACTUPC, COACCT01]
        SVC_CARD[card-service<br/>COCRDLIC, COCRDSLC, COCRDUPC]
        SVC_TRAN[transaction-billing-service<br/>COTRN00-02C, COBIL00C, CORPT00C,<br/>COTRTLIC, COTRTUPC]
        SVC_AUTH[authorization-fraud-service<br/>COPAUA0C, COPAUS0-2C]
        SVC_USER[user-admin-service<br/>COSGN00C, COUSR00-03C -> Cognito]
    end

    subgraph Messaging["Mensageria & Orquestração"]
        AMQ[Amazon MQ / Amazon SQS FIFO<br/>substitui IBM MQ & TDQ JOBS]
        SFN[AWS Step Functions + EventBridge<br/>substitui CA-7 / Control-M / MVSWAIT]
    end

    subgraph Batch["Batch em Containers — Spring Batch 5 (AWS Batch / ECS Scheduled Tasks)"]
        B_POST[posting-batch<br/>CBTRN01-02C / POSTTRAN]
        B_INT[interest-batch<br/>CBACT04C / INTCALC]
        B_STMT[statement-batch<br/>CBSTM03A+B + PDFBox / CREASTMT]
        B_REPT[report-batch<br/>CBTRN03C / TRANREPT]
        B_PURGE[auth-purge-batch<br/>CBPAUP0C / CBPAUP0J]
        B_IO[export-import-batch<br/>CBEXPORT / CBIMPORT / COBTUPDT]
    end

    subgraph Data["Dados & Armazenamento AWS"]
        AURORA[(Amazon Aurora PostgreSQL<br/>Multi-AZ — substitui VSAM, DB2 e IMS)]
        REDIS[(Amazon ElastiCache Redis<br/>Cache de leitura / Idempotência)]
        S3[(Amazon S3<br/>Extratos PDF, Relatórios, Arquivos Batch / GDG)]
    end

    subgraph Obs["Observabilidade & Segurança"]
        CW[CloudWatch + OpenTelemetry + X-Ray]
        SM[AWS Secrets Manager + KMS]
        ECR[Amazon ECR + GitHub Actions CI/CD]
    end

    CF --> ALB
    COG --> ALB
    ALB --> SVC_ACCT & SVC_CARD & SVC_TRAN & SVC_AUTH & SVC_USER
    AMQ <--> SVC_AUTH & SVC_ACCT
    SVC_TRAN -->|Evento Relatório| AMQ
    AMQ --> SFN
    SFN --> B_POST & B_INT & B_STMT & B_REPT & B_PURGE & B_IO
    SVC_ACCT & SVC_CARD & SVC_TRAN & SVC_AUTH --> AURORA
    B_POST & B_INT & B_STMT & B_REPT & B_PURGE & B_IO --> AURORA
    B_STMT & B_REPT & B_IO --> S3
    SVC_AUTH --> REDIS
```

---

## 2. Decomposição por Domínio (Bounded Contexts)

Mapeamento direto de todos os **44 programas COBOL** e **25 transações CICS** para serviços Java coesos:

| Serviço / Container Java | Domínio (DDD) | Programas Legados Absorvidos | Transações CICS / Jobs | Persistência Alvo (Schemas Aurora) |
|---|---|---|---|---|
| **`account-customer-service`** | Contas e Clientes | `COACTVWC`, `COACTUPC`, `COACCT01`, `CODATE01`, `CBACT01C`, `CBCUS01C` | `CAVW`, `CAUP`, `CDRA`, `CDRD` | `accounts`, `customers`, `disclosure_groups` |
| **`card-service`** | Cartões e Vínculos | `COCRDLIC`, `COCRDSLC`, `COCRDUPC`, `CBACT02C`, `CBACT03C` | `CCLI`, `CCDL`, `CCUP` | `cards`, `card_account_xref` |
| **`transaction-billing-service`** | Transações, Faturas e Catálogo | `COTRN00C`, `COTRN01C`, `COTRN02C`, `COBIL00C`, `CORPT00C`, `COTRTLIC`, `COTRTUPC` | `CT00`, `CT01`, `CT02`, `CB00`, `CR00`, `CTLI`, `CTTU` | `transactions`, `transaction_types`, `transaction_categories`, `tran_cat_balances` |
| **`authorization-fraud-service`** | Autorizações em Tempo Real e Fraude | `COPAUA0C`, `COPAUS0C`, `COPAUS1C`, `COPAUS2C` | `CP00`, `CPVS`, `CPVD` | `pending_auth_summary`, `pending_auth_detail`, `auth_frauds` |
| **`user-admin-service`** | Identidade e Administração | `COSGN00C`, `COMEN01C`, `COADM01C`, `COUSR00C`, `COUSR01C`, `COUSR02C`, `COUSR03C` | `CC00`, `CM00`, `CA00`, `CU00`-`CU03` | **Amazon Cognito** (User Pool + Grupos `ADMIN`/`USER`) |
| **`carddemo-batch-jobs`** | Malha Batch (Spring Batch 5) | `CBTRN01C`, `CBTRN02C`, `CBTRN03C`, `CBACT04C`, `CBSTM03A`, `CBSTM03B`, `CBPAUP0C`, `CBEXPORT`, `CBIMPORT`, `COBTUPDT`, `PAUDBLOD`, `PAUDBUNL`, `DBUNLDGS` | `POSTTRAN`, `INTCALC`, `CREASTMT`, `TRANREPT`, `CBPAUP0J`, `CBEXPORT`, `CBIMPORT`, `MNTTRDB2` | Aurora PostgreSQL + Amazon S3 |
| *(Descontinuados)* | Utilitários Mainframe | `COBSWAIT`, `MVSWAIT`, `COBDATFT`, `CSUTLDTC` | `WAITSTEP`, `CLOSEFIL`, `OPENFIL`, `TRANEXTR` | Substituídos por Step Functions `Wait`, `java.time`, MVCC Aurora |

---

## 3. Stack Tecnológica Java Recomendada

| Camada | Tecnologia | Justificativa |
|---|---|---|
| **Linguagem & Runtime** | **Java 21 LTS** (Amazon Corretto 21) | Virtual Threads (alta concorrência I/O), Records (DTOs imutáveis), Switch Expressions (`EVALUATE`) |
| **Framework Online** | **Spring Boot 3.3+**, Spring Web, Spring Security (OAuth2 Resource Server), Spring Data JPA + QueryDSL/jOOQ | Padrão de mercado, integração nativa com Cognito/JWT, transações `@Transactional` |
| **Framework Batch** | **Spring Batch 5** | Chunk-oriented processing, restartabilidade nativa (substitui `CHKP` IMS e GDG), tabelas de metadados de job |
| **Precisão Financeira** | `java.math.BigDecimal` (escala 2, `RoundingMode.HALF_UP` validado contra `COMPUTE` COBOL) | Elimina erros de ponto flutuante; paridade bit-a-bit com `PIC S9(10)V99 COMP-3` |
| **Migração de Schema** | **Flyway** | Versionamento determinístico substituindo `IDCAMS`/`DSNTEP4` |
| **Geração de PDF** | **Apache PDFBox** ou **OpenPDF** | Substitui `TXT2PDF1.JCL` gravando extratos diretamente no Amazon S3 |
| **Mensageria** | **Spring JMS (Amazon MQ)** e/ou **Spring Cloud AWS SQS** | Substitui `CALL 'MQ*'` e `EXEC CICS WRITEQ TD QUEUE('JOBS')` |
| **Containerização** | Multi-stage `Dockerfile` (distroless/Corretto slim) + **Amazon ECS Fargate** (ou **EKS**) | Escalabilidade horizontal sem gestão de EC2; tarefas efêmeras para Spring Batch |
| **Infraestrutura como Código** | **Terraform** ou **AWS CDK** | Reprodutibilidade de VPC, ECS/EKS, Aurora, S3, Cognito, Step Functions, IAM |
| **Observabilidade** | **OpenTelemetry Java Agent** + CloudWatch Logs/Metrics + X-Ray | Rastreamento distribuído de ponta a ponta (API -> MQ -> Batch -> Aurora) |

---

## 4. Decisões Críticas de Dados e Migração

1. **Consolidação de Dados (VSAM + DB2 + IMS -> Aurora PostgreSQL):**
   - Os 8 arquivos VSAM KSDS + 2 AIX viram tabelas normalizadas com chaves estrangeiras reais e índices B-Tree (`CARDAIX` -> `INDEX idx_cards_acct_id`, `CXACAIX` -> `INDEX idx_xref_acct_id`).
   - As 3 tabelas DB2 (`TRANSACTION_TYPE`, `TRANSACTION_TYPE_CATEGORY`, `AUTHFRDS`) migram com DDL praticamente 1:1.
   - A hierarquia IMS HIDAM (`PAUTSUM0` -> `PAUTDTL1`) vira `pending_auth_summary` (1:N) `pending_auth_detail` com `ON DELETE CASCADE`, eliminando o 2PC IMS+DB2 em `COPAUS1C`/`COPAUS2C`.
2. **Eliminação de EBCDIC / `COMP-3` / `REDEFINES`:**
   - Na carga inicial (`CBEXPORT` / `CBIMPORT` + dados em `app/data/ASCII` e `EBCDIC`), construir um **ETL de migração em Java/Python** com validação de checksums financeiros (soma de saldos de contas, total de transações, contagem de cartões).
   - O copybook polimórfico `CVEXPORT` (`REDEFINES`) deve ser substituído por payloads JSON/Avro tipados ou tabelas normalizadas.
3. **Concorrência e Consistência:**
   - No CICS, `COACTUPC` e `COCRDUPC` comparam estado antes/depois para evitar *lost update* entre `SEND MAP` e `RECEIVE MAP`. Em Java, aplicar **Optimistic Locking (`@Version`)** + cabeçalho HTTP `ETag`/`If-Match`.
   - Em `POSTTRAN` (`CBTRN02C`) e `COBIL00C`, garantir **idempotência** via chave única (`tran_id`) e `@Transactional` com isolamento `READ COMMITTED` + `SELECT ... FOR UPDATE` no saldo da conta.
4. **Reescrita de Pontos Críticos:**
   - **`CBSTM03A` (`ALTER` + `GO TO`):** Reescrever completamente como um job Spring Batch (`account-statement-job`) lendo contas + transações do ciclo via SQL e gerando texto/HTML/PDF com template engine + PDFBox no S3.
   - **`CORPT00C` (`WRITEQ TD JOBS` -> `INTRDR`):** Endpoint `POST /api/v1/reports/transactions` que publica evento no SQS/EventBridge -> Step Functions dispara `report-batch` -> PDF/CSV salvo no S3 com link assinado.

---

## 5. Estratégia de Containers na AWS: ECS Fargate vs. EKS

| Critério | **Amazon ECS Fargate (Recomendado p/ início)** | **Amazon EKS** |
|---|---|---|
| Operação | Serverless de containers, menor sobrecarga operacional | Requer gestão de cluster Kubernetes, add-ons e upgrades |
| Integração AWS | Nativa com ALB, Step Functions, EventBridge, IAM Task Roles | Excelente com IRSA/Pod Identity, maior ecossistema CNCF |
| Jobs Batch | `ECS RunTask` direto do Step Functions ou AWS Batch on Fargate | Kubernetes `CronJob` / Argo Workflows |
| Quando escolher | Time focado em entrega rápida de negócio sem plataforma K8s prévia | Organização já padronizada em Kubernetes/Helm/GitOps |

---

## 6. Roadmap de Modernização por Ondas (Strangler Fig)

| Onda | Escopo | Entregáveis Principais | Critério de Saída (Validação) |
|---|---|---|---|
| **Onda 0 — Fundação Cloud & Dados** | Infraestrutura AWS (VPC, ECS/EKS, Aurora PostgreSQL, Cognito, S3, CI/CD, Observabilidade) + DDL Flyway + ETL de carga inicial | Ambiente DEV/HML provisionado via IaC; dados CardDemo carregados no Aurora | Paridade 100% de contagens e somatórios financeiros vs. VSAM/DB2/IMS |
| **Onda 1 — Identidade, Catálogo e Leitura Online** | `user-admin-service` (Cognito), `reference-data` (`CTLI`/`CTTU`), leituras (`CAVW`, `CCLI`, `CCDL`, `CT00`, `CT01`) + SPA inicial | APIs REST + telas React substituindo consultas CICS e gestão de usuários | Testes de contrato + paridade funcional com telas BMS |
| **Onda 2 — Transações Online Core (Escrita)** | `CAUP`, `CCUP`, `CT02`, `CB00` (Bill Payment), `CDRA`/`CDRD` (MQ/REST) | Escritas com `@Version` e `@Transactional`, adaptador Amazon MQ/SQS | Testes de concorrência, rollback e auditoria de saldos |
| **Onda 3 — Malha Batch (Spring Batch + Step Functions)** | `POSTTRAN`, `INTCALC`, `CREASTMT` (reescrita de `CBSTM03A`), `TRANREPT` (`CR00` event-driven), `CBEXPORT`/`CBIMPORT` | Orquestração Step Functions substituindo CA-7/Control-M; fim da janela `CLOSEFIL`/`OPENFIL` | **Shadow run** paralelo comparando juros, saldos e extratos centavo a centavo |
| **Onda 4 — Autorizações Tempo Real & Fraude (IMS/DB2/MQ)** | `authorization-fraud-service` (`CP00`, `CPVS`, `CPVD`) + `auth-purge-batch` (`CBPAUP0J`) | Fluxo POS via Amazon MQ/SQS, fraude transacional única no Aurora (sem 2PC) | Testes de carga/latência de autorização (<100ms p99) e cutover final |

---

## 7. Checklist de Próximos Passos para Desenho Detalhado

- [ ] Definir escolha entre **ECS Fargate** vs. **EKS** e **Amazon MQ** vs. **SQS** conforme padrão da organização
- [ ] Gerar especificação **OpenAPI 3.1** para cada um dos 5 microserviços a partir dos mapas BMS (`docs/05`) e copybooks (`docs/04`)
- [ ] Gerar **DDL PostgreSQL (Flyway V1)** completo a partir de `docs/catalog/copybooks.json`, `db2_ddl.json` e `ims_defs.json`
- [ ] Especificar casos de teste de paridade financeira (Golden Master) usando os datasets de exemplo em `legacy-carddemo/app/data/ASCII/`
- [ ] Acionar o **Devin Bot** dedicado ao CardDemo para criar o monorepo/repos Java e iniciar a Onda 0 e Onda 1
