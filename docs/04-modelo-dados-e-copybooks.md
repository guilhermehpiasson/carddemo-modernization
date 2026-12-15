# 04 — Modelo de Dados, Copybooks, VSAM, DB2 e IMS

Mapeamento completo das estruturas de dados do CardDemo: **8 datasets VSAM KSDS/AIX**, **62 copybooks** (41 de dados/controle + 21 gerados de mapas BMS), **6 DDLs DB2** e **8 definições IMS (4 DBDs + 4 PSBs)**.

## 1. Datasets VSAM (Core CICS/Batch)

Extraídos de `app/csd/CARDDEMO.CSD` e dos copybooks de registro:

| CICS File | DSNAME (Mainframe) | Tipo VSAM | Copybook Principal | Chave Primária / AIX | Operações CSD |
|---|---|---|---|---|---|
| `ACCTDAT` | `AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS` | KSDS | `CVACT01Y` | `ACCT-ID` (PIC 9(11)) | ADD, BROWSE, DELETE, READ, UPDATE |
| `CARDDAT` | `AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS` | KSDS | `CVACT02Y` | `CARD-NUM` (PIC X(16)) | ADD, BROWSE, DELETE, READ, UPDATE |
| `CARDAIX` | `AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX.PATH` | AIX Path sobre `CARDDAT` | `CVACT02Y` | `CARD-ACCT-ID` (PIC 9(11)) | ADD, BROWSE, DELETE, READ, UPDATE |
| `CCXREF` | `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS` | KSDS | `CVACT03Y` | `XREF-CARD-NUM` (PIC X(16)) | ADD, BROWSE, DELETE, READ, UPDATE |
| `CXACAIX` | `AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH` | AIX Path sobre `CCXREF` | `CVACT03Y` | `XREF-ACCT-ID` (PIC 9(11)) | ADD, BROWSE, DELETE, READ, UPDATE |
| `CUSTDAT` | `AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS` | KSDS | `CVCUS01Y` | `CUST-ID` (PIC 9(09)) | ADD, BROWSE, DELETE, READ, UPDATE |
| `TRANSACT` | `AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS` | KSDS | `CVTRA05Y` | `TRAN-ID` (PIC X(16)) | ADD, BROWSE, DELETE, READ, UPDATE |
| `USRSEC` | `AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS` | KSDS | `CSUSR01Y` | `SEC-USR-ID` (PIC X(08)) | ADD, BROWSE, DELETE, READ, UPDATE |

Datasets adicionais usados exclusivamente em Batch (VSAM KSDS / Sequenciais / GDG):
- `TRANTYPE` (`CVTRA03Y`) — Tipos de transação (`TRAN-TYPE`, PIC X(02))
- `TRANCATG` (`CVTRA04Y`) — Categorias de transação (`TRAN-TYPE` + `TRAN-CAT-CD`)
- `TCATBALF` (`CVTRA01Y`) — Saldo por conta × tipo × categoria (`TRANCAT-ACCT-ID` + `TRANCAT-TYPE-CD` + `TRANCAT-CD`)
- `DISCGRP` (`CVTRA02Y`) — Grupos de taxa de juros (`DIS-ACCT-GROUP-ID` + `DIS-TRAN-TYPE-CD` + `DIS-TRAN-CAT-CD`)
- `DALYTRAN` / `DALYREJS` (`CVTRA06Y`) — Transações diárias de entrada e rejeitadas (GDG)
- `EXPORT` (`CVEXPORT`) — Registro multi-entidade com `REDEFINES` para exportação/importação (`CBEXPORT`/`CBIMPORT`)

## 2. Diagrama Entidade-Relacionamento Lógico (Legado -> Relacional)

```mermaid
erDiagram
    CUSTOMER ||--o{ CARD_XREF : "CUST_ID"
    ACCOUNT ||--o{ CARD_XREF : "ACCT_ID"
    CARD ||--|| CARD_XREF : "CARD_NUM"
    ACCOUNT ||--o{ CARD : "CARD_ACCT_ID (CARDAIX)"
    CARD ||--o{ TRANSACTION : "TRAN_CARD_NUM"
    TRANSACTION_TYPE ||--o{ TRANSACTION_CATEGORY : "TR_TYPE"
    ACCOUNT ||--o{ TRAN_CAT_BALANCE : "ACCT_ID"
    DISCLOSURE_GROUP ||--o{ ACCOUNT : "ACCT_GROUP_ID"
    ACCOUNT ||--o| IMS_PENDING_AUTH_SUMMARY : "PA_ACCT_ID (IMS HIDAM)"
    IMS_PENDING_AUTH_SUMMARY ||--o{ IMS_PENDING_AUTH_DETAIL : "CHILD SEGMENT"
    CARD ||--o{ DB2_AUTH_FRAUD : "CARD_NUM (DB2 AUTHFRDS)"
```

## 3. Catálogo de Copybooks de Dados e Controle (41 Copybooks)

| Copybook | Módulo | Estruturas `01` | Campos | `88` | `REDEFINES` | `OCCURS` | `COMP`/`COMP-3` | Usado por Programas |
|---|---|---|---:|---:|---:|---:|---|---|
| `CCPAUERY` | `app-authorization-ims-db2-mq` | `ERROR-LOG-RECORD` | 12 | 10 | 0 | 0 | `{}` | `COPAUA0C` |
| `CCPAURLY` | `app-authorization-ims-db2-mq` | - | 6 | 0 | 0 | 0 | `{}` | `COPAUA0C` |
| `CCPAURQY` | `app-authorization-ims-db2-mq` | - | 18 | 0 | 0 | 0 | `{}` | `COPAUA0C` |
| `CIPAUDTY` | `app-authorization-ims-db2-mq` | - | 29 | 7 | 0 | 0 | `{'COMP-3': 4}` | `CBPAUP0C`, `COPAUA0C`, `COPAUS0C`, `COPAUS1C`, `COPAUS2C`, `DBUNLDGS` (+2) |
| `CIPAUSMY` | `app-authorization-ims-db2-mq` | - | 13 | 0 | 0 | 1 | `{'COMP-3': 7, 'COMP': 2}` | `CBPAUP0C`, `COPAUA0C`, `COPAUS0C`, `COPAUS1C`, `DBUNLDGS`, `PAUDBLOD` (+1) |
| `IMSFUNCS` | `app-authorization-ims-db2-mq` | `FUNC-CODES` | 11 | 0 | 0 | 0 | `{'COMP-5': 1}` | `DBUNLDGS`, `PAUDBLOD`, `PAUDBUNL` |
| `PADFLPCB` | `app-authorization-ims-db2-mq` | `PADFLPCB` | 10 | 0 | 0 | 0 | `{'COMP': 3}` | `DBUNLDGS` |
| `PASFLPCB` | `app-authorization-ims-db2-mq` | `PASFLPCB` | 10 | 0 | 0 | 0 | `{'COMP': 3}` | `DBUNLDGS` |
| `PAUTBPCB` | `app-authorization-ims-db2-mq` | `PAUTBPCB` | 10 | 0 | 0 | 0 | `{'COMP': 3}` | `DBUNLDGS`, `PAUDBLOD`, `PAUDBUNL` |
| `CSDB2RPY` | `app-transaction-type-db2` | - | 0 | 0 | 0 | 0 | `{}` | Não referenciado diretamente |
| `CSDB2RWY` | `app-transaction-type-db2` | - | 14 | 2 | 1 | 1 | `{'COMP-3': 1, 'COMP': 2}` | Não referenciado diretamente |
| `COADM02Y` | `core` | `CARDDEMO-ADMIN-MENU-OPTIONS` | 26 | 0 | 1 | 1 | `{}` | `COADM01C` |
| `COCOM01Y` | `core` | `CARDDEMO-COMMAREA` | 22 | 4 | 0 | 0 | `{}` | `COACTUPC`, `COACTVWC`, `COADM01C`, `COBIL00C`, `COCRDLIC`, `COCRDSLC` (+15) |
| `CODATECN` | `core` | `CODATECN-REC` | 32 | 4 | 4 | 0 | `{}` | `CBACT01C` |
| `COMEN02Y` | `core` | `CARDDEMO-MAIN-MENU-OPTIONS` | 53 | 0 | 1 | 1 | `{}` | `COMEN01C` |
| `COSTM01` | `core` | `TRNX-RECORD` | 17 | 0 | 0 | 0 | `{}` | `CBSTM03A` |
| `COTTL01Y` | `core` | `CCDA-SCREEN-TITLE` | 4 | 0 | 0 | 0 | `{}` | `COACTUPC`, `COACTVWC`, `COADM01C`, `COBIL00C`, `COCRDLIC`, `COCRDSLC` (+15) |
| `CSDAT01Y` | `core` | `WS-DATE-TIME` | 39 | 0 | 2 | 0 | `{}` | `COACTUPC`, `COACTVWC`, `COADM01C`, `COBIL00C`, `COCRDLIC`, `COCRDSLC` (+15) |
| `CSLKPCDY` | `core` | `WS-US-PHONE-AREA-CODE-TO-EDIT`, `US-STATE-CODE-TO-EDIT`, `US-STATE-ZIPCODE-TO-EDIT` | 5 | 5 | 0 | 0 | `{}` | `COACTUPC` |
| `CSMSG01Y` | `core` | `CCDA-COMMON-MESSAGES` | 3 | 0 | 0 | 0 | `{}` | `COACTUPC`, `COACTVWC`, `COADM01C`, `COBIL00C`, `COCRDLIC`, `COCRDSLC` (+15) |
| `CSMSG02Y` | `core` | `ABEND-DATA` | 5 | 0 | 0 | 0 | `{}` | `COACTUPC`, `COACTVWC`, `COCRDSLC`, `COCRDUPC`, `COPAUS0C`, `COPAUS1C` (+1) |
| `CSSETATY` | `core` | - | 0 | 0 | 0 | 0 | `{}` | `COACTUPC`, `COTRTUPC` |
| `CSSTRPFY` | `core` | - | 0 | 0 | 0 | 0 | `{}` | `COACTUPC`, `COACTVWC`, `COCRDLIC`, `COCRDSLC`, `COCRDUPC`, `COTRTLIC` (+1) |
| `CSUSR01Y` | `core` | `SEC-USER-DATA` | 7 | 0 | 0 | 0 | `{}` | `COACTUPC`, `COACTVWC`, `COADM01C`, `COCRDLIC`, `COCRDSLC`, `COCRDUPC` (+8) |
| `CSUTLDPY` | `core` | - | 0 | 0 | 0 | 0 | `{}` | `COACTUPC` |
| `CSUTLDWY` | `core` | - | 38 | 21 | 9 | 0 | `{'BINARY': 2}` | `COACTUPC`, `COTRTUPC` |
| `CUSTREC` | `core` | `CUSTOMER-RECORD` | 20 | 0 | 0 | 0 | `{}` | `CBSTM03A` |
| `CVACT01Y` | `core` | `ACCOUNT-RECORD` | 14 | 0 | 0 | 0 | `{}` | `CBACT01C`, `CBACT04C`, `CBEXPORT`, `CBIMPORT`, `CBSTM03A`, `CBTRN01C` (+8) |
| `CVACT02Y` | `core` | `CARD-RECORD` | 8 | 0 | 0 | 0 | `{}` | `CBACT02C`, `CBEXPORT`, `CBIMPORT`, `CBTRN01C`, `COACTVWC`, `COCRDLIC` (+4) |
| `CVACT03Y` | `core` | `CARD-XREF-RECORD` | 5 | 0 | 0 | 0 | `{}` | `CBACT03C`, `CBACT04C`, `CBEXPORT`, `CBIMPORT`, `CBSTM03A`, `CBTRN01C` (+8) |
| `CVCRD01Y` | `core` | `CC-WORK-AREAS` | 14 | 17 | 3 | 0 | `{}` | `COACTUPC`, `COACTVWC`, `COCRDLIC`, `COCRDSLC`, `COCRDUPC`, `COTRTLIC` (+1) |
| `CVCUS01Y` | `core` | `CUSTOMER-RECORD` | 20 | 0 | 0 | 0 | `{}` | `CBCUS01C`, `CBEXPORT`, `CBIMPORT`, `CBTRN01C`, `COACTUPC`, `COACTVWC` (+4) |
| `CVEXPORT` | `core` | `EXPORT-RECORD` | 72 | 0 | 6 | 2 | `{'COMP': 7, 'COMP-3': 4}` | `CBEXPORT`, `CBIMPORT` |
| `CVTRA01Y` | `core` | `TRAN-CAT-BAL-RECORD` | 7 | 0 | 0 | 0 | `{}` | `CBACT04C`, `CBTRN02C` |
| `CVTRA02Y` | `core` | `DIS-GROUP-RECORD` | 7 | 0 | 0 | 0 | `{}` | `CBACT04C` |
| `CVTRA03Y` | `core` | `TRAN-TYPE-RECORD` | 4 | 0 | 0 | 0 | `{}` | `CBTRN03C` |
| `CVTRA04Y` | `core` | `TRAN-CAT-RECORD` | 6 | 0 | 0 | 0 | `{}` | `CBTRN03C` |
| `CVTRA05Y` | `core` | `TRAN-RECORD` | 15 | 0 | 0 | 0 | `{}` | `CBACT04C`, `CBEXPORT`, `CBIMPORT`, `CBTRN01C`, `CBTRN02C`, `CBTRN03C` (+5) |
| `CVTRA06Y` | `core` | `DALYTRAN-RECORD` | 15 | 0 | 0 | 0 | `{}` | `CBTRN01C`, `CBTRN02C` |
| `CVTRA07Y` | `core` | `REPORT-NAME-HEADER`, `TRANSACTION-DETAIL-REPORT`, `TRANSACTION-HEADER-1` | 45 | 0 | 0 | 0 | `{}` | `CBTRN03C` |
| `UNUSED1Y` | `core` | `UNUSED-DATA` | 7 | 0 | 0 | 0 | `{}` | Não referenciado diretamente |

### Copybooks de Mapas BMS (`cpy-bms/`, 21 arquivos)

Gerados automaticamente a partir dos arquivos `.bms` (`DFHMSD`/`DFHMDI`/`DFHMDF`): `COACTUP`, `COACTVW`, `COADM01`, `COBIL00`, `COCRDLI`, `COCRDSL`, `COCRDUP`, `COMEN01`, `COPAU00`, `COPAU01`, `CORPT00`, `COSGN00`, `COTRN00`, `COTRN01`, `COTRN02`, `COTRTLI`, `COTRTUP`, `COUSR00`, `COUSR01`, `COUSR02`, `COUSR03`.

## 4. Tabelas DB2 (Módulos Opcionais)

### `app-authorization-ims-db2-mq/ddl/AUTHFRDS.ddl` (`app-authorization-ims-db2-mq`)
- **Tabela:** `CARDDEMO.AUTHFRDS`
  - `CARD_NUM              CHAR(16`

### `app-authorization-ims-db2-mq/ddl/XAUTHFRD.ddl` (`app-authorization-ims-db2-mq`)
- **Índice:** `UNIQUE CARDDEMO.XAUTHFRD` ON `CARDDEMO.AUTHFRDS`

### `app-transaction-type-db2/ddl/TRNTYCAT.ddl` (`app-transaction-type-db2`)
- **Tabela:** `CARDDEMO.TRANSACTION_TYPE_CATEGORY`
  - `TRC_TYPE_CODE                  CHAR(2`

### `app-transaction-type-db2/ddl/TRNTYPE.ddl` (`app-transaction-type-db2`)
- **Tabela:** `CARDDEMO.TRANSACTION_TYPE`
  - `TR_TYPE                        CHAR(2`

### `app-transaction-type-db2/ddl/XTRNTYCAT.ddl` (`app-transaction-type-db2`)
- **Índice:** `UNIQUE CARDDEMO.X_TRAN_TYPE_CATG` ON `CARDDEMO.TRANSACTION_TYPE_CATEGORY`

### `app-transaction-type-db2/ddl/XTRNTYPE.ddl` (`app-transaction-type-db2`)
- **Índice:** `UNIQUE CARDDEMO.XTRAN_TYPE` ON `CARDDEMO.TRANSACTION_TYPE`

## 5. Bases Hierárquicas IMS (DBD e PSB — Módulo de Autorizações)

### DBD `DBPAUTP0` (`app-authorization-ims-db2-mq/ims/DBPAUTP0.dbd`) — Access: `(HIDAM`
- Segmento `PAUTSUM0` (Parent: `0`, Bytes: 100)

### DBD `DBPAUTX0` (`app-authorization-ims-db2-mq/ims/DBPAUTX0.dbd`) — Access: `(INDEX`
- Segmento `PAUTINDX` (Parent: `0`, Bytes: 6)

### DBD `PADFLDBD` (`app-authorization-ims-db2-mq/ims/PADFLDBD.DBD`) — Access: `(GSAM`

### DBD `PASFLDBD` (`app-authorization-ims-db2-mq/ims/PASFLDBD.DBD`) — Access: `(GSAM`

### PSB `DLIGSAMP` (`app-authorization-ims-db2-mq/ims/DLIGSAMP.PSB`)
- PCB Type=`DB`, DBD=`DBPAUTP0`, PROCOPT=`GOTP`
- PCB Type=`GSAM`, DBD=`PASFLDBD`, PROCOPT=`LS`
- PCB Type=`GSAM`, DBD=`PADFLDBD`, PROCOPT=`LS`
- SENSEGs: `PAUTSUM0` (parent `0`), `PAUTDTL1` (parent `PAUTSUM0`)

### PSB `PAUTBUNL` (`app-authorization-ims-db2-mq/ims/PAUTBUNL.PSB`)
- PCB Type=`DB`, DBD=`DBPAUTP0`, PROCOPT=`GOTP`
- SENSEGs: `PAUTSUM0` (parent `0`), `PAUTDTL1` (parent `PAUTSUM0`)

### PSB `PSBPAUTB` (`app-authorization-ims-db2-mq/ims/PSBPAUTB.psb`)
- PCB Type=`DB`, DBD=`DBPAUTP0`, PROCOPT=`AP`
- SENSEGs: `PAUTSUM0` (parent `0`), `PAUTDTL1` (parent `PAUTSUM0`)

### PSB `PSBPAUTL` (`app-authorization-ims-db2-mq/ims/PSBPAUTL.psb`)
- PCB Type=`DB`, DBD=`DBPAUTP0`, PROCOPT=`L`
- SENSEGs: `PAUTSUM0` (parent `0`), `PAUTDTL1` (parent `PAUTSUM0`)

