# 03 — Catálogo Completo de Programas COBOL (44 Programas)

Ficha técnica determinística de cada programa COBOL do CardDemo (Core + 3 módulos opcionais), incluindo tipo de execução, métricas, copybooks, arquivos/tabelas/segmentos manipulados, operações de middleware e parágrafos principais.

## Visão Consolidada

| Programa | Módulo | Tipo | Linhas | Parágrafos | Copybooks | CICS | SQL | IMS | MQ |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| [`CBPAUP0C`](#cbpaup0c) | `app-authorization-ims-db2-mq` | `BATCH_IMS` | 386 | 17 | 2 | 0 | 0 | 5 | 0 |
| [`DBUNLDGS`](#dbunldgs) | `app-authorization-ims-db2-mq` | `BATCH_IMS` | 366 | 15 | 6 | 0 | 0 | 4 | 0 |
| [`PAUDBLOD`](#paudblod) | `app-authorization-ims-db2-mq` | `BATCH_IMS` | 369 | 17 | 4 | 0 | 0 | 3 | 0 |
| [`PAUDBUNL`](#paudbunl) | `app-authorization-ims-db2-mq` | `BATCH_IMS` | 317 | 11 | 4 | 0 | 0 | 2 | 0 |
| [`COPAUS2C`](#copaus2c) | `app-authorization-ims-db2-mq` | `ONLINE_CICS_DB2` | 244 | 2 | 1 | 3 | 4 | 0 | 0 |
| [`COPAUS0C`](#copaus0c) | `app-authorization-ims-db2-mq` | `ONLINE_CICS_IMS` | 1032 | 20 | 14 | 10 | 0 | 6 | 0 |
| [`COPAUS1C`](#copaus1c) | `app-authorization-ims-db2-mq` | `ONLINE_CICS_IMS` | 604 | 15 | 10 | 8 | 0 | 7 | 0 |
| [`COPAUA0C`](#copaua0c) | `app-authorization-ims-db2-mq` | `ONLINE_CICS_IMS_MQ` | 1026 | 43 | 14 | 12 | 0 | 8 | 4 |
| [`COBTUPDT`](#cobtupdt) | `app-transaction-type-db2` | `BATCH_DB2` | 237 | 9 | 0 | 0 | 5 | 0 | 0 |
| [`COTRTLIC`](#cotrtlic) | `app-transaction-type-db2` | `ONLINE_CICS_DB2` | 2098 | 56 | 11 | 12 | 16 | 0 | 0 |
| [`COTRTUPC`](#cotrtupc) | `app-transaction-type-db2` | `ONLINE_CICS_DB2` | 1702 | 63 | 13 | 12 | 7 | 0 | 0 |
| [`COACCT01`](#coacct01) | `app-vsam-mq` | `ONLINE_CICS_MQ` | 620 | 13 | 8 | 4 | 0 | 0 | 9 |
| [`CODATE01`](#codate01) | `app-vsam-mq` | `ONLINE_CICS_MQ` | 524 | 13 | 7 | 5 | 0 | 0 | 9 |
| [`CBACT01C`](#cbact01c) | `core` | `BATCH` | 430 | 16 | 2 | 0 | 0 | 0 | 0 |
| [`CBACT02C`](#cbact02c) | `core` | `BATCH` | 178 | 5 | 1 | 0 | 0 | 0 | 0 |
| [`CBACT03C`](#cbact03c) | `core` | `BATCH` | 178 | 5 | 1 | 0 | 0 | 0 | 0 |
| [`CBACT04C`](#cbact04c) | `core` | `BATCH` | 652 | 22 | 5 | 0 | 0 | 0 | 0 |
| [`CBCUS01C`](#cbcus01c) | `core` | `BATCH` | 178 | 5 | 1 | 0 | 0 | 0 | 0 |
| [`CBEXPORT`](#cbexport) | `core` | `BATCH` | 582 | 21 | 6 | 0 | 0 | 0 | 0 |
| [`CBIMPORT`](#cbimport) | `core` | `BATCH` | 487 | 16 | 6 | 0 | 0 | 0 | 0 |
| [`CBSTM03A`](#cbstm03a) | `core` | `BATCH` | 924 | 25 | 4 | 0 | 0 | 0 | 0 |
| [`CBTRN01C`](#cbtrn01c) | `core` | `BATCH` | 494 | 18 | 6 | 0 | 0 | 0 | 0 |
| [`CBTRN02C`](#cbtrn02c) | `core` | `BATCH` | 731 | 26 | 5 | 0 | 0 | 0 | 0 |
| [`CBTRN03C`](#cbtrn03c) | `core` | `BATCH` | 649 | 26 | 5 | 0 | 0 | 0 | 0 |
| [`COBSWAIT`](#cobswait) | `core` | `BATCH` | 41 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`COACTUPC`](#coactupc) | `core` | `ONLINE_CICS` | 4236 | 85 | 18 | 17 | 0 | 0 | 0 |
| [`COACTVWC`](#coactvwc) | `core` | `ONLINE_CICS` | 941 | 35 | 15 | 15 | 0 | 0 | 0 |
| [`COADM01C`](#coadm01c) | `core` | `ONLINE_CICS` | 288 | 8 | 9 | 7 | 0 | 0 | 0 |
| [`COBIL00C`](#cobil00c) | `core` | `ONLINE_CICS` | 572 | 16 | 10 | 13 | 0 | 0 | 0 |
| [`COCRDLIC`](#cocrdlic) | `core` | `ONLINE_CICS` | 1459 | 39 | 11 | 18 | 0 | 0 | 0 |
| [`COCRDSLC`](#cocrdslc) | `core` | `ONLINE_CICS` | 887 | 34 | 13 | 14 | 0 | 0 | 0 |
| [`COCRDUPC`](#cocrdupc) | `core` | `ONLINE_CICS` | 1560 | 45 | 13 | 12 | 0 | 0 | 0 |
| [`COMEN01C`](#comen01c) | `core` | `ONLINE_CICS` | 308 | 7 | 9 | 7 | 0 | 0 | 0 |
| [`CORPT00C`](#corpt00c) | `core` | `ONLINE_CICS` | 649 | 10 | 8 | 7 | 0 | 0 | 0 |
| [`COSGN00C`](#cosgn00c) | `core` | `ONLINE_CICS` | 260 | 6 | 8 | 10 | 0 | 0 | 0 |
| [`COTRN00C`](#cotrn00c) | `core` | `ONLINE_CICS` | 699 | 16 | 8 | 10 | 0 | 0 | 0 |
| [`COTRN01C`](#cotrn01c) | `core` | `ONLINE_CICS` | 330 | 9 | 8 | 5 | 0 | 0 | 0 |
| [`COTRN02C`](#cotrn02c) | `core` | `ONLINE_CICS` | 783 | 18 | 10 | 11 | 0 | 0 | 0 |
| [`COUSR00C`](#cousr00c) | `core` | `ONLINE_CICS` | 695 | 16 | 8 | 11 | 0 | 0 | 0 |
| [`COUSR01C`](#cousr01c) | `core` | `ONLINE_CICS` | 299 | 9 | 8 | 5 | 0 | 0 | 0 |
| [`COUSR02C`](#cousr02c) | `core` | `ONLINE_CICS` | 414 | 11 | 8 | 6 | 0 | 0 | 0 |
| [`COUSR03C`](#cousr03c) | `core` | `ONLINE_CICS` | 359 | 11 | 8 | 6 | 0 | 0 | 0 |
| [`CBSTM03B`](#cbstm03b) | `core` | `SUBROUTINE` | 230 | 14 | 0 | 0 | 0 | 0 | 0 |
| [`CSUTLDTC`](#csutldtc) | `core` | `SUBROUTINE` | 157 | 2 | 0 | 0 | 0 | 0 | 0 |

---

## Fichas Individuais por Programa

### CBPAUP0C

- **Arquivo:** `app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl` | **Módulo:** `app-authorization-ims-db2-mq` | **Tipo:** `BATCH_IMS`
- **Métricas:** 386 linhas (266 código, 90 comentários), 17 parágrafos, 7 estruturas `01`, 22 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{'COMP': 9}`
- **Copybooks (2):** `CIPAUSMY`, `CIPAUDTY`
- **Operações IMS:** `EXEC DLI`=5 (`{'GN': 1, 'GNP': 1, 'DLET': 2, 'CHKP': 1}`), `CBLTDLI`=0, Segmentos=['PAUTDTL1', 'PAUTSUM0']
- **Principais instruções COBOL:** `DISPLAY` (29), `IF` (17), `PERFORM` (17), `MOVE` (9), `EXIT` (8), `ADD` (6), `SET` (6), `SUBTRACT` (4)
- **Parágrafos (17):** `MAIN-PARA`, `1000-INITIALIZE`, `1000-EXIT`, `2000-FIND-NEXT-AUTH-SUMMARY`, `2000-EXIT`, `3000-FIND-NEXT-AUTH-DTL`, `3000-EXIT`, `4000-CHECK-IF-EXPIRED`, `4000-EXIT`, `5000-DELETE-AUTH-DTL`, `5000-EXIT`, `6000-DELETE-AUTH-SUMMARY`, `6000-EXIT`, `9000-TAKE-CHECKPOINT`, `9000-EXIT`, `9999-ABEND`, `9999-EXIT`

### COPAUA0C

- **Arquivo:** `app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl` | **Módulo:** `app-authorization-ims-db2-mq` | **Tipo:** `ONLINE_CICS_IMS_MQ`
- **Métricas:** 1026 linhas (771 código, 152 comentários), 43 parágrafos, 25 estruturas `01`, 35 condições `88`, `REDEFINES`: 2, `OCCURS`: 0, usos numéricos: `{'COMP': 6, 'COMP-3': 3, 'BINARY': 11}`
- **Copybooks (14):** `CMQODV`, `CMQMDV`, `CMQV`, `CMQTML`, `CMQPMOV`, `CMQGMOV`, `CCPAURQY`, `CCPAURLY`, `CCPAUERY`, `CIPAUSMY`, `CIPAUDTY`, `CVACT03Y`, `CVACT01Y`, `CVCUS01Y`
- **Operações CICS (12):** `{'RETURN': 2, 'RETRIEVE': 1, 'SYNCPOINT': 1, 'READ DATASET': 3, 'ASKTIME': 2, 'FORMATTIME': 2, 'WRITEQ TD': 1}`
  - Arquivos CICS: `WS-ACCTFILENAME`, `WS-CCXREF-FILE`, `WS-CUSTFILENAME`
  - Filas CICS (TDQ/TSQ): `CSSL`
- **Operações IMS:** `EXEC DLI`=8 (`{'SCHD': 2, 'TERM': 2, 'GU': 1, 'REPL': 1, 'ISRT': 2}`), `CBLTDLI`=0, Segmentos=['PAUTDTL1', 'PAUTSUM0']
- **Operações IBM MQ (4):** `{'MQOPEN': 1, 'MQGET': 1, 'MQPUT1': 1, 'MQCLOSE': 1}`
- **Chamadas `CALL`:** `IF (DYNAMIC)`, `MQCLOSE (STATIC)`, `MQGET (STATIC)`, `MQOPEN (STATIC)`, `MQPUT1 (STATIC)`
- **Principais instruções COBOL:** `MOVE` (155), `SET` (55), `PERFORM` (37), `IF` (26), `EXIT` (21), `COMPUTE` (9), `ADD` (6), `EVALUATE` (5)
- **Parágrafos (43):** `MAIN-PARA`, `1000-INITIALIZE`, `1000-EXIT`, `1100-OPEN-REQUEST-QUEUE`, `1100-EXIT`, `1200-SCHEDULE-PSB`, `1200-EXIT`, `2000-MAIN-PROCESS`, `2000-EXIT`, `2100-EXTRACT-REQUEST-MSG`, `2100-EXIT`, `3100-READ-REQUEST-MQ`, `3100-EXIT`, `5000-PROCESS-AUTH`, `5000-EXIT`, `5100-READ-XREF-RECORD`, `5100-EXIT`, `5200-READ-ACCT-RECORD`, `5200-EXIT`, `5300-READ-CUST-RECORD` ... (+23)

### COPAUS0C

- **Arquivo:** `app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl` | **Módulo:** `app-authorization-ims-db2-mq` | **Tipo:** `ONLINE_CICS_IMS`
- **Métricas:** 1032 linhas (792 código, 82 comentários), 20 parágrafos, 6 estruturas `01`, 27 condições `88`, `REDEFINES`: 2, `OCCURS`: 3, usos numéricos: `{'COMP': 7}`
- **Copybooks (14):** `COCOM01Y`, `COPAU00`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSMSG02Y`, `CVACT01Y`, `CVACT02Y`, `CVACT03Y`, `CVCUS01Y`, `CIPAUSMY`, `CIPAUDTY`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (10):** `{'RETURN TRANSID': 1, 'XCTL PROGRAM': 2, 'SYNCPOINT': 1, 'SEND MAP': 2, 'RECEIVE MAP': 1, 'READ DATASET': 3}`
  - Arquivos CICS: `WS-ACCTFILENAME`, `WS-CARDXREFNAME-ACCT-PATH`, `WS-CUSTFILENAME`
  - Mapas BMS: `COPAU0A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-CICS-TRANID']
- **Operações IMS:** `EXEC DLI`=6 (`{'GNP': 2, 'GU': 1, 'SCHD': 2, 'TERM': 1}`), `CBLTDLI`=0, Segmentos=['PAUTDTL1', 'PAUTSUM0']
- **Principais instruções COBOL:** `MOVE` (229), `PERFORM` (46), `IF` (25), `SET` (22), `STRING` (13), `EVALUATE` (11), `CONTINUE` (4), `COMPUTE` (3)
- **Parágrafos (20):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `GATHER-DETAILS`, `PROCESS-PF7-KEY`, `PROCESS-PF8-KEY`, `PROCESS-PAGE-FORWARD`, `GET-AUTHORIZATIONS`, `REPOSITION-AUTHORIZATIONS`, `POPULATE-AUTH-LIST`, `INITIALIZE-AUTH-DATA`, `RETURN-TO-PREV-SCREEN`, `SEND-PAULST-SCREEN`, `RECEIVE-PAULST-SCREEN`, `POPULATE-HEADER-INFO`, `GATHER-ACCOUNT-DETAILS`, `GETCARDXREF-BYACCT`, `GETACCTDATA-BYACCT`, `GETCUSTDATA-BYCUST`, `GET-AUTH-SUMMARY`, `SCHEDULE-PSB`

### COPAUS1C

- **Arquivo:** `app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl` | **Módulo:** `app-authorization-ims-db2-mq` | **Tipo:** `ONLINE_CICS_IMS`
- **Métricas:** 604 linhas (461 código, 39 comentários), 15 parágrafos, 7 estruturas `01`, 23 condições `88`, `REDEFINES`: 1, `OCCURS`: 4, usos numéricos: `{'COMP': 4}`
- **Copybooks (10):** `COCOM01Y`, `COPAU01`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSMSG02Y`, `CIPAUSMY`, `CIPAUDTY`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (8):** `{'RETURN TRANSID': 1, 'LINK PROGRAM': 1, 'XCTL PROGRAM': 1, 'SEND MAP': 2, 'RECEIVE MAP': 1, 'SYNCPOINT': 1, 'SYNCPOINT ROLLBACK': 1}`
  - Mapas BMS: `COPAU1A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=['WS-PGM-AUTH-FRAUD'], TRANSID=['WS-CICS-TRANID']
- **Operações IMS:** `EXEC DLI`=7 (`{'GU': 1, 'GNP': 2, 'REPL': 1, 'SCHD': 2, 'TERM': 1}`), `CBLTDLI`=0, Segmentos=['PAUTDTL1', 'PAUTSUM0']
- **Principais instruções COBOL:** `MOVE` (95), `PERFORM` (34), `SET` (19), `IF` (17), `EVALUATE` (5), `STRING` (5), `DISPLAY` (1), `INITIALIZE` (1)
- **Parágrafos (15):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `MARK-AUTH-FRAUD`, `PROCESS-PF8-KEY`, `POPULATE-AUTH-DETAILS`, `RETURN-TO-PREV-SCREEN`, `SEND-AUTHVIEW-SCREEN`, `RECEIVE-AUTHVIEW-SCREEN`, `POPULATE-HEADER-INFO`, `READ-AUTH-RECORD`, `READ-NEXT-AUTH-RECORD`, `UPDATE-AUTH-DETAILS`, `TAKE-SYNCPOINT`, `ROLL-BACK`, `SCHEDULE-PSB`

### COPAUS2C

- **Arquivo:** `app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl` | **Módulo:** `app-authorization-ims-db2-mq` | **Tipo:** `ONLINE_CICS_DB2`
- **Métricas:** 244 linhas (201 código, 25 comentários), 2 parágrafos, 2 estruturas `01`, 6 condições `88`, `REDEFINES`: 1, `OCCURS`: 0, usos numéricos: `{'COMP': 1, 'COMP-3': 1}`
- **Copybooks (1):** `CIPAUDTY`
- **Operações CICS (3):** `{'ASKTIME': 1, 'FORMATTIME': 1, 'RETURN': 1}`
- **Operações DB2 SQL (4):** `{'INCLUDE': 2, 'INSERT': 1, 'UPDATE': 1}` | Tabelas: ['CARDDEMO.AUTHFRDS'] | Includes: ['AUTHFRDS', 'SQLCA']
- **Principais instruções COBOL:** `MOVE` (40), `SET` (4), `IF` (3), `STRING` (2), `COMPUTE` (1), `PERFORM` (1)
- **Parágrafos (2):** `MAIN-PARA`, `FRAUD-UPDATE`

### DBUNLDGS

- **Arquivo:** `app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL` | **Módulo:** `app-authorization-ims-db2-mq` | **Tipo:** `BATCH_IMS`
- **Métricas:** 366 linhas (198 código, 155 comentários), 15 parágrafos, 9 estruturas `01`, 20 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{'COMP-3': 1, 'COMP': 8}`
- **Copybooks (6):** `IMSFUNCS`, `CIPAUSMY`, `CIPAUDTY`, `PAUTBPCB`, `PASFLPCB`, `PADFLPCB`
- **Operações IMS:** `EXEC DLI`=0 (`{}`), `CBLTDLI`=4, Segmentos=[]
- **Chamadas `CALL`:** `CBLTDLI (STATIC)`, `FAILED (DYNAMIC)`
- **Principais instruções COBOL:** `DISPLAY` (15), `PERFORM` (10), `IF` (9), `EXIT` (7), `MOVE` (6), `INITIALIZE` (5), `ADD` (4), `CALL` (4)
- **Parágrafos (15):** `MAIN-PARA`, `1000-INITIALIZE`, `1000-EXIT`, `2000-FIND-NEXT-AUTH-SUMMARY`, `2000-EXIT`, `3000-FIND-NEXT-AUTH-DTL`, `3000-EXIT`, `3100-INSERT-PARENT-SEG-GSAM`, `3100-EXIT`, `3200-INSERT-CHILD-SEG-GSAM`, `3200-EXIT`, `4000-FILE-CLOSE`, `4000-EXIT`, `9999-ABEND`, `9999-EXIT`

### PAUDBLOD

- **Arquivo:** `app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL` | **Módulo:** `app-authorization-ims-db2-mq` | **Tipo:** `BATCH_IMS`
- **Métricas:** 369 linhas (251 código, 95 comentários), 17 parágrafos, 11 estruturas `01`, 20 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{'COMP-3': 2, 'COMP': 8}`
- **Copybooks (4):** `IMSFUNCS`, `CIPAUSMY`, `CIPAUDTY`, `PAUTBPCB`
- **Arquivos COBOL (`FILE-CONTROL`):** `INFILE1` -> DD `INFILE1` (SEQUENTIAL/SEQUENTIAL); `INFILE2` -> DD `INFILE2` (SEQUENTIAL/SEQUENTIAL)
- **Operações IMS:** `EXEC DLI`=0 (`{}`), `CBLTDLI`=3, Segmentos=[]
- **Chamadas `CALL`:** `CBLTDLI (STATIC)`, `FAIL (DYNAMIC)`, `THRU (DYNAMIC)`, `TO (DYNAMIC)`
- **Principais instruções COBOL:** `DISPLAY` (26), `IF` (17), `PERFORM` (12), `EXIT` (8), `MOVE` (6), `CONTINUE` (4), `CALL` (3), `ACCEPT` (2)
- **Parágrafos (17):** `MAIN-PARA`, `1000-INITIALIZE`, `1000-EXIT`, `2000-READ-ROOT-SEG-FILE`, `2000-EXIT`, `2100-INSERT-ROOT-SEG`, `2100-EXIT`, `3000-READ-CHILD-SEG-FILE`, `3000-EXIT`, `3100-INSERT-CHILD-SEG`, `3100-EXIT`, `3200-INSERT-IMS-CALL`, `3200-EXIT`, `4000-FILE-CLOSE`, `4000-EXIT`, `9999-ABEND`, `9999-EXIT`

### PAUDBUNL

- **Arquivo:** `app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL` | **Módulo:** `app-authorization-ims-db2-mq` | **Tipo:** `BATCH_IMS`
- **Métricas:** 317 linhas (207 código, 95 comentários), 11 parágrafos, 9 estruturas `01`, 20 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{'COMP-3': 1, 'COMP': 8}`
- **Copybooks (4):** `IMSFUNCS`, `CIPAUSMY`, `CIPAUDTY`, `PAUTBPCB`
- **Arquivos COBOL (`FILE-CONTROL`):** `OPFILE1` -> DD `OUTFIL1` (SEQUENTIAL/SEQUENTIAL); `OPFILE2` -> DD `OUTFIL2` (SEQUENTIAL/SEQUENTIAL)
- **Operações IMS:** `EXEC DLI`=0 (`{}`), `CBLTDLI`=2, Segmentos=[]
- **Chamadas `CALL`:** `CBLTDLI (STATIC)`, `FAILED (DYNAMIC)`
- **Principais instruções COBOL:** `DISPLAY` (15), `IF` (11), `PERFORM` (8), `MOVE` (6), `EXIT` (5), `INITIALIZE` (5), `ADD` (4), `CONTINUE` (4)
- **Parágrafos (11):** `MAIN-PARA`, `1000-INITIALIZE`, `1000-EXIT`, `2000-FIND-NEXT-AUTH-SUMMARY`, `2000-EXIT`, `3000-FIND-NEXT-AUTH-DTL`, `3000-EXIT`, `4000-FILE-CLOSE`, `4000-EXIT`, `9999-ABEND`, `9999-EXIT`

### COBTUPDT

- **Arquivo:** `app-transaction-type-db2/cbl/COBTUPDT.cbl` | **Módulo:** `app-transaction-type-db2` | **Tipo:** `BATCH_DB2`
- **Métricas:** 237 linhas (177 código, 32 comentários), 9 parágrafos, 6 estruturas `01`, 0 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{}`
- **Copybooks (0):** Nenhum
- **Arquivos COBOL (`FILE-CONTROL`):** `TR-RECORD` -> DD `INPFILE` (SEQUENTIAL/SEQUENTIAL)
- **Operações DB2 SQL (5):** `{'INCLUDE': 2, 'INSERT': 1, 'UPDATE': 1, 'DELETE': 1}` | Tabelas: ['CARDDEMO.TRANSACTION_TYPE'] | Includes: ['DCLTRTYP', 'SQLCA']
- **Principais instruções COBOL:** `PERFORM` (14), `DISPLAY` (11), `EXIT` (9), `STRING` (6), `MOVE` (5), `EVALUATE` (4), `IF` (2), `CLOSE` (1)
- **Parágrafos (9):** `0001-OPEN-FILES`, `1001-READ-NEXT-RECORDS`, `1002-READ-RECORDS`, `1003-TREAT-RECORD`, `10031-INSERT-DB`, `10032-UPDATE-DB`, `10033-DELETE-DB`, `9999-ABEND`, `2001-CLOSE-STOP`

### COTRTLIC

- **Arquivo:** `app-transaction-type-db2/cbl/COTRTLIC.cbl` | **Módulo:** `app-transaction-type-db2` | **Tipo:** `ONLINE_CICS_DB2`
- **Métricas:** 2098 linhas (1861 código, 237 comentários), 56 parágrafos, 8 estruturas `01`, 68 condições `88`, `REDEFINES`: 12, `OCCURS`: 9, usos numéricos: `{'COMP': 10, 'COMP-3': 8}`
- **Copybooks (11):** `CVCRD01Y`, `COCOM01Y`, `DFHBMSCA`, `DFHAID`, `COTTL01Y`, `COTRTLI`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `CVACT02Y`, `CSSTRPFY`
- **Operações CICS (12):** `{'SYNCPOINT': 3, 'XCTL PROGRAM': 2, 'RETURN TRANSID': 1, 'RECEIVE MAP': 1, 'SEND MAP': 1, 'SEND TEXT': 2, 'RETURN': 2}`
  - Mapas BMS: `LIT-THISMAP`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM', 'LIT-ADDTPGM'], LINK=[], TRANSID=['LIT-THISTRANID']
- **Operações DB2 SQL (16):** `{'INCLUDE': 4, 'DECLARE': 2, 'FETCH': 3, 'SELECT': 1, 'UPDATE': 1, 'DELETE': 1, 'OPEN': 2, 'CLOSE': 2}` | Tabelas: ['CARDDEMO.TRANSACTION_TYPE'] | Includes: ['CSDB2RPY', 'CSDB2RWY', 'DCLTRTYP', 'SQLCA']
- **Principais instruções COBOL:** `MOVE` (181), `SET` (113), `IF` (86), `PERFORM` (63), `EXIT` (28), `GO TO` (28), `CONTINUE` (19), `EVALUATE` (16)
- **Parágrafos (56):** `0000-MAIN`, `COMMON-RETURN`, `0000-MAIN-EXIT`, `1000-RECEIVE-MAP`, `1000-RECEIVE-MAP-EXIT`, `1100-RECEIVE-SCREEN`, `1100-RECEIVE-SCREEN-EXIT`, `1200-EDIT-INPUTS`, `1200-EDIT-INPUTS-EXIT`, `1210-EDIT-ARRAY`, `1210-EDIT-ARRAY-EXIT`, `1211-EDIT-ARRAY-DESC`, `1211-EDIT-ARRAY-DESC-EXIT`, `1220-EDIT-TYPECD`, `1220-EDIT-TYPECD-EXIT`, `1230-EDIT-DESC`, `1230-EDIT-DESC-EXIT`, `1240-EDIT-ALPHANUM-REQD`, `1240-EDIT-ALPHANUM-REQD-EXIT`, `1290-CROSS-EDITS` ... (+36)

### COTRTUPC

- **Arquivo:** `app-transaction-type-db2/cbl/COTRTUPC.cbl` | **Módulo:** `app-transaction-type-db2` | **Tipo:** `ONLINE_CICS_DB2`
- **Métricas:** 1702 linhas (1241 código, 273 comentários), 63 parágrafos, 8 estruturas `01`, 64 condições `88`, `REDEFINES`: 2, `OCCURS`: 1, usos numéricos: `{'COMP': 2, 'COMP-3': 1}`
- **Copybooks (13):** `CSUTLDWY`, `CVCRD01Y`, `DFHBMSCA`, `DFHAID`, `COTTL01Y`, `COTRTUP`, `CSDAT01Y`, `CSMSG01Y`, `CSMSG02Y`, `CSUSR01Y`, `COCOM01Y`, `CSSETATY`, `CSSTRPFY`
- **Operações CICS (12):** `{'HANDLE ABEND': 2, 'SYNCPOINT': 4, 'XCTL PROGRAM': 1, 'RETURN TRANSID': 1, 'RECEIVE MAP': 1, 'SEND MAP': 1, 'SEND': 1, 'ABEND': 1}`
  - Mapas BMS: `CCARD-NEXT-MAP`, `LIT-THISMAP`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['LIT-THISTRANID']
- **Operações DB2 SQL (7):** `{'INCLUDE': 3, 'SELECT': 1, 'UPDATE': 1, 'INSERT': 1, 'DELETE': 1}` | Tabelas: ['CARDDEMO.TRANSACTION_TYPE'] | Includes: ['DCLTRCAT', 'DCLTRTYP', 'SQLCA']
- **Principais instruções COBOL:** `MOVE` (96), `SET` (91), `IF` (49), `PERFORM` (40), `EXIT` (33), `GO TO` (23), `CONTINUE` (17), `EVALUATE` (13)
- **Parágrafos (63):** `0000-MAIN`, `COMMON-RETURN`, `0000-MAIN-EXIT`, `0001-CHECK-PFKEYS`, `0001-CHECK-PFKEYS-EXIT`, `1000-PROCESS-INPUTS`, `1000-PROCESS-INPUTS-EXIT`, `1100-RECEIVE-MAP`, `1100-RECEIVE-MAP-EXIT`, `1150-STORE-MAP-IN-NEW`, `1150-STORE-MAP-IN-NEW-EXIT`, `1200-EDIT-MAP-INPUTS`, `1200-EDIT-MAP-INPUTS-EXIT`, `1205-COMPARE-OLD-NEW`, `1205-COMPARE-OLD-NEW-EXIT`, `1210-EDIT-TRANTYPE`, `1210-EDIT-TRANTYPE-EXIT`, `1230-EDIT-ALPHANUM-REQD`, `1230-EDIT-ALPHANUM-REQD-EXIT`, `1245-EDIT-NUM-REQD` ... (+43)

### COACCT01

- **Arquivo:** `app-vsam-mq/cbl/COACCT01.cbl` | **Módulo:** `app-vsam-mq` | **Tipo:** `ONLINE_CICS_MQ`
- **Métricas:** 620 linhas (500 código, 19 comentários), 13 parágrafos, 41 estruturas `01`, 4 condições `88`, `REDEFINES`: 2, `OCCURS`: 0, usos numéricos: `{'COMP': 4, 'COMP-3': 1, 'BINARY': 11}`
- **Copybooks (8):** `CMQGMOV`, `CMQPMOV`, `CMQMDV`, `CMQODV`, `CMQV`, `CMQTML`, `CVACT01Y`, `REPLACING`
- **Operações CICS (4):** `{'RETRIEVE': 1, 'SYNCPOINT': 1, 'READ DATASET': 1, 'RETURN': 1}`
  - Arquivos CICS: `LIT-ACCTFILENAME`
- **Operações IBM MQ (9):** `{'MQOPEN': 3, 'MQGET': 1, 'MQPUT': 2, 'MQCLOSE': 3}`
- **Chamadas `CALL`:** `MQCLOSE (STATIC)`, `MQGET (STATIC)`, `MQOPEN (STATIC)`, `MQPUT (STATIC)`
- **Principais instruções COBOL:** `MOVE` (119), `PERFORM` (32), `COMPUTE` (11), `CALL` (9), `EVALUATE` (9), `IF` (7), `SET` (4), `INITIALIZE` (3)
- **Parágrafos (13):** `1000-CONTROL`, `2300-OPEN-INPUT-QUEUE`, `2400-OPEN-OUTPUT-QUEUE`, `2100-OPEN-ERROR-QUEUE`, `4000-MAIN-PROCESS`, `3000-GET-REQUEST`, `4000-PROCESS-REQUEST-REPLY`, `4100-PUT-REPLY`, `9000-ERROR`, `8000-TERMINATION`, `5000-CLOSE-INPUT-QUEUE`, `5100-CLOSE-OUTPUT-QUEUE`, `5200-CLOSE-ERROR-QUEUE`

### CODATE01

- **Arquivo:** `app-vsam-mq/cbl/CODATE01.cbl` | **Módulo:** `app-vsam-mq` | **Tipo:** `ONLINE_CICS_MQ`
- **Métricas:** 524 linhas (409 código, 16 comentários), 13 parágrafos, 40 estruturas `01`, 4 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{'COMP': 4, 'COMP-3': 1, 'BINARY': 11}`
- **Copybooks (7):** `CMQGMOV`, `CMQPMOV`, `CMQMDV`, `CMQODV`, `CMQV`, `CMQTML`, `REPLACING`
- **Operações CICS (5):** `{'RETRIEVE': 1, 'SYNCPOINT': 1, 'ASKTIME': 1, 'FORMATTIME': 1, 'RETURN': 1}`
- **Operações IBM MQ (9):** `{'MQOPEN': 3, 'MQGET': 1, 'MQPUT': 2, 'MQCLOSE': 3}`
- **Chamadas `CALL`:** `MQCLOSE (STATIC)`, `MQGET (STATIC)`, `MQOPEN (STATIC)`, `MQPUT (STATIC)`
- **Principais instruções COBOL:** `MOVE` (102), `PERFORM` (28), `COMPUTE` (11), `CALL` (9), `EVALUATE` (8), `IF` (6), `SET` (4), `INITIALIZE` (3)
- **Parágrafos (13):** `1000-CONTROL`, `2300-OPEN-INPUT-QUEUE`, `2400-OPEN-OUTPUT-QUEUE`, `2100-OPEN-ERROR-QUEUE`, `4000-MAIN-PROCESS`, `3000-GET-REQUEST`, `4000-PROCESS-REQUEST-REPLY`, `4100-PUT-REPLY`, `9000-ERROR`, `8000-TERMINATION`, `5000-CLOSE-INPUT-QUEUE`, `5100-CLOSE-OUTPUT-QUEUE`, `5200-CLOSE-ERROR-QUEUE`

### CBACT01C

- **Arquivo:** `cbl/CBACT01C.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 430 linhas (358 código, 51 comentários), 16 parágrafos, 21 estruturas `01`, 2 condições `88`, `REDEFINES`: 2, `OCCURS`: 1, usos numéricos: `{'COMP-3': 2, 'BINARY': 5, 'COMP': 1}`
- **Copybooks (2):** `CVACT01Y`, `CODATECN`
- **Arquivos COBOL (`FILE-CONTROL`):** `ACCTFILE-FILE` -> DD `ACCTFILE` (INDEXED/SEQUENTIAL, key `FD-ACCT-ID`); `OUT-FILE` -> DD `OUTFILE` (SEQUENTIAL/SEQUENTIAL); `ARRY-FILE` -> DD `ARRYFILE` (SEQUENTIAL/SEQUENTIAL); `VBRC-FILE` -> DD `VBRCFILE` (SEQUENTIAL/SEQUENTIAL)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`, `COBDATFT (STATIC)`
- **Principais instruções COBOL:** `MOVE` (64), `PERFORM` (35), `DISPLAY` (30), `IF` (22), `EXIT` (15), `CONTINUE` (6), `OPEN` (4), `WRITE` (4)
- **Parágrafos (16):** `1000-ACCTFILE-GET-NEXT`, `1100-DISPLAY-ACCT-RECORD`, `1300-POPUL-ACCT-RECORD`, `1350-WRITE-ACCT-RECORD`, `1400-POPUL-ARRAY-RECORD`, `1450-WRITE-ARRY-RECORD`, `1500-POPUL-VBRC-RECORD`, `1550-WRITE-VB1-RECORD`, `1575-WRITE-VB2-RECORD`, `0000-ACCTFILE-OPEN`, `2000-OUTFILE-OPEN`, `3000-ARRFILE-OPEN`, `4000-VBRFILE-OPEN`, `9000-ACCTFILE-CLOSE`, `9999-ABEND-PROGRAM`, `9910-DISPLAY-IO-STATUS`

### CBACT02C

- **Arquivo:** `cbl/CBACT02C.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 178 linhas (129 código, 34 comentários), 5 parágrafos, 10 estruturas `01`, 2 condições `88`, `REDEFINES`: 1, `OCCURS`: 0, usos numéricos: `{'BINARY': 5, 'COMP': 1}`
- **Copybooks (1):** `CVACT02Y`
- **Arquivos COBOL (`FILE-CONTROL`):** `CARDFILE-FILE` -> DD `CARDFILE` (INDEXED/SEQUENTIAL, key `FD-CARD-NUM`)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (18), `IF` (11), `PERFORM` (10), `DISPLAY` (9), `EXIT` (4), `CONTINUE` (3), `ADD` (2), `CALL` (1)
- **Parágrafos (5):** `1000-CARDFILE-GET-NEXT`, `0000-CARDFILE-OPEN`, `9000-CARDFILE-CLOSE`, `9999-ABEND-PROGRAM`, `9910-DISPLAY-IO-STATUS`

### CBACT03C

- **Arquivo:** `cbl/CBACT03C.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 178 linhas (130 código, 33 comentários), 5 parágrafos, 10 estruturas `01`, 2 condições `88`, `REDEFINES`: 1, `OCCURS`: 0, usos numéricos: `{'BINARY': 5, 'COMP': 1}`
- **Copybooks (1):** `CVACT03Y`
- **Arquivos COBOL (`FILE-CONTROL`):** `XREFFILE-FILE` -> DD `XREFFILE` (INDEXED/SEQUENTIAL, key `FD-XREF-CARD-NUM`)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (18), `IF` (11), `DISPLAY` (10), `PERFORM` (10), `EXIT` (4), `CONTINUE` (3), `ADD` (2), `CALL` (1)
- **Parágrafos (5):** `1000-XREFFILE-GET-NEXT`, `0000-XREFFILE-OPEN`, `9000-XREFFILE-CLOSE`, `9999-ABEND-PROGRAM`, `9910-DISPLAY-IO-STATUS`

### CBACT04C

- **Arquivo:** `cbl/CBACT04C.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 652 linhas (552 código, 53 comentários), 22 parágrafos, 23 estruturas `01`, 2 condições `88`, `REDEFINES`: 2, `OCCURS`: 0, usos numéricos: `{'BINARY': 5, 'COMP': 2}`
- **Copybooks (5):** `CVTRA01Y`, `CVACT03Y`, `CVTRA02Y`, `CVACT01Y`, `CVTRA05Y`
- **Arquivos COBOL (`FILE-CONTROL`):** `TCATBAL-FILE` -> DD `TCATBALF` (INDEXED/SEQUENTIAL, key `FD-TRAN-CAT-KEY`); `XREF-FILE` -> DD `XREFFILE` (INDEXED/RANDOM, key `FD-XREF-CARD-NUM`); `ACCOUNT-FILE` -> DD `ACCTFILE` (INDEXED/RANDOM, key `FD-ACCT-ID`); `DISCGRP-FILE` -> DD `DISCGRP` (INDEXED/RANDOM, key `FD-DISCGRP-KEY`); `TRANSACT-FILE` -> DD `TRANSACT` (SEQUENTIAL/SEQUENTIAL)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (104), `PERFORM` (56), `IF` (43), `DISPLAY` (27), `EXIT` (21), `CONTINUE` (17), `CLOSE` (5), `OPEN` (5)
- **Parágrafos (22):** `0000-TCATBALF-OPEN`, `0100-XREFFILE-OPEN`, `0200-DISCGRP-OPEN`, `0300-ACCTFILE-OPEN`, `0400-TRANFILE-OPEN`, `1000-TCATBALF-GET-NEXT`, `1050-UPDATE-ACCOUNT`, `1100-GET-ACCT-DATA`, `1110-GET-XREF-DATA`, `1200-GET-INTEREST-RATE`, `1200-A-GET-DEFAULT-INT-RATE`, `1300-COMPUTE-INTEREST`, `1300-B-WRITE-TX`, `1400-COMPUTE-FEES`, `9000-TCATBALF-CLOSE`, `9100-XREFFILE-CLOSE`, `9200-DISCGRP-CLOSE`, `9300-ACCTFILE-CLOSE`, `9400-TRANFILE-CLOSE`, `Z-GET-DB2-FORMAT-TIMESTAMP` ... (+2)

### CBCUS01C

- **Arquivo:** `cbl/CBCUS01C.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 178 linhas (130 código, 33 comentários), 5 parágrafos, 10 estruturas `01`, 2 condições `88`, `REDEFINES`: 1, `OCCURS`: 0, usos numéricos: `{'BINARY': 5, 'COMP': 1}`
- **Copybooks (1):** `CVCUS01Y`
- **Arquivos COBOL (`FILE-CONTROL`):** `CUSTFILE-FILE` -> DD `CUSTFILE` (INDEXED/SEQUENTIAL, key `FD-CUST-ID`)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (18), `IF` (11), `DISPLAY` (10), `PERFORM` (10), `EXIT` (4), `CONTINUE` (3), `ADD` (2), `CALL` (1)
- **Parágrafos (5):** `1000-CUSTFILE-GET-NEXT`, `0000-CUSTFILE-OPEN`, `9000-CUSTFILE-CLOSE`, `Z-ABEND-PROGRAM`, `Z-DISPLAY-IO-STATUS`

### CBEXPORT

- **Arquivo:** `cbl/CBEXPORT.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 582 linhas (396 código, 91 comentários), 21 parágrafos, 5 estruturas `01`, 11 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{}`
- **Copybooks (6):** `CVCUS01Y`, `CVACT01Y`, `CVACT03Y`, `CVTRA05Y`, `CVACT02Y`, `CVEXPORT`
- **Arquivos COBOL (`FILE-CONTROL`):** `CUSTOMER-INPUT` -> DD `CUSTFILE` (INDEXED/SEQUENTIAL, key `CUST-ID`); `ACCOUNT-INPUT` -> DD `ACCTFILE` (INDEXED/SEQUENTIAL, key `ACCT-ID`); `XREF-INPUT` -> DD `XREFFILE` (INDEXED/SEQUENTIAL, key `XREF-CARD-NUM`); `TRANSACTION-INPUT` -> DD `TRANSACT` (INDEXED/SEQUENTIAL, key `TRAN-ID`); `CARD-INPUT` -> DD `CARDFILE` (INDEXED/SEQUENTIAL, key `CARD-NUM`); `EXPORT-OUTPUT` -> DD `EXPFILE` (INDEXED/SEQUENTIAL, key `EXPORT-SEQUENCE-NUM`)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (77), `PERFORM` (45), `DISPLAY` (37), `IF` (16), `ADD` (15), `CLOSE` (6), `OPEN` (6), `INITIALIZE` (5)
- **Parágrafos (21):** `0000-MAIN-PROCESSING`, `1000-INITIALIZE`, `1050-GENERATE-TIMESTAMP`, `1100-OPEN-FILES`, `2000-EXPORT-CUSTOMERS`, `2100-READ-CUSTOMER-RECORD`, `2200-CREATE-CUSTOMER-EXP-REC`, `3000-EXPORT-ACCOUNTS`, `3100-READ-ACCOUNT-RECORD`, `3200-CREATE-ACCOUNT-EXP-REC`, `4000-EXPORT-XREFS`, `4100-READ-XREF-RECORD`, `4200-CREATE-XREF-EXPORT-RECORD`, `5000-EXPORT-TRANSACTIONS`, `5100-READ-TRANSACTION-RECORD`, `5200-CREATE-TRAN-EXP-REC`, `5500-EXPORT-CARDS`, `5600-READ-CARD-RECORD`, `5700-CREATE-CARD-EXPORT-RECORD`, `6000-FINALIZE` ... (+1)

### CBIMPORT

- **Arquivo:** `cbl/CBIMPORT.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 487 linhas (337 código, 74 comentários), 16 parágrafos, 6 estruturas `01`, 8 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{}`
- **Copybooks (6):** `CVCUS01Y`, `CVACT01Y`, `CVACT03Y`, `CVTRA05Y`, `CVACT02Y`, `CVEXPORT`
- **Arquivos COBOL (`FILE-CONTROL`):** `EXPORT-INPUT` -> DD `EXPFILE` (INDEXED/SEQUENTIAL, key `EXPORT-SEQUENCE-NUM`); `CUSTOMER-OUTPUT` -> DD `CUSTOUT` (SEQUENTIAL/SEQUENTIAL); `ACCOUNT-OUTPUT` -> DD `ACCTOUT` (SEQUENTIAL/SEQUENTIAL); `XREF-OUTPUT` -> DD `XREFOUT` (SEQUENTIAL/SEQUENTIAL); `TRANSACTION-OUTPUT` -> DD `TRNXOUT` (SEQUENTIAL/SEQUENTIAL); `CARD-OUTPUT` -> DD `CARDOUT` (SEQUENTIAL/SEQUENTIAL); `ERROR-OUTPUT` -> DD `ERROUT` (SEQUENTIAL/SEQUENTIAL)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (66), `DISPLAY` (29), `PERFORM` (29), `IF` (14), `ADD` (8), `CLOSE` (7), `OPEN` (7), `WRITE` (6)
- **Parágrafos (16):** `0000-MAIN-PROCESSING`, `1000-INITIALIZE`, `1100-OPEN-FILES`, `2000-PROCESS-EXPORT-FILE`, `2100-READ-EXPORT-RECORD`, `2200-PROCESS-RECORD-BY-TYPE`, `2300-PROCESS-CUSTOMER-RECORD`, `2400-PROCESS-ACCOUNT-RECORD`, `2500-PROCESS-XREF-RECORD`, `2600-PROCESS-TRAN-RECORD`, `2650-PROCESS-CARD-RECORD`, `2700-PROCESS-UNKNOWN-RECORD`, `2750-WRITE-ERROR`, `3000-VALIDATE-IMPORT`, `4000-FINALIZE`, `9999-ABEND-PROGRAM`

### CBSTM03A

- **Arquivo:** `cbl/CBSTM03A.CBL` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 924 linhas (784 código, 50 comentários), 25 parágrafos, 18 estruturas `01`, 42 condições `88`, `REDEFINES`: 1, `OCCURS`: 3, usos numéricos: `{'COMP': 3, 'COMP-3': 1, 'BINARY': 2}`
- **Copybooks (4):** `COSTM01`, `CVACT03Y`, `CUSTREC`, `CVACT01Y`
- **Arquivos COBOL (`FILE-CONTROL`):** `STMT-FILE` -> DD `STMTFILE` (SEQUENTIAL/SEQUENTIAL); `HTML-FILE` -> DD `HTMLFILE` (SEQUENTIAL/SEQUENTIAL)
- **Chamadas `CALL`:** `CBSTM03B (STATIC)`, `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `WRITE` (95), `SET` (83), `MOVE` (79), `DISPLAY` (33), `PERFORM` (29), `EXIT` (17), `IF` (15), `CALL` (14)
- **Parágrafos (25):** `0000-START`, `1000-MAINLINE`, `9999-GOBACK`, `1000-XREFFILE-GET-NEXT`, `2000-CUSTFILE-GET`, `3000-ACCTFILE-GET`, `4000-TRNXFILE-GET`, `5000-CREATE-STATEMENT`, `5100-WRITE-HTML-HEADER`, `5100-EXIT`, `5200-WRITE-HTML-NMADBS`, `5200-EXIT`, `6000-WRITE-TRANS`, `8100-FILE-OPEN`, `8100-TRNXFILE-OPEN`, `8200-XREFFILE-OPEN`, `8300-CUSTFILE-OPEN`, `8400-ACCTFILE-OPEN`, `8500-READTRNX-READ`, `8599-EXIT` ... (+5)

### CBSTM03B

- **Arquivo:** `cbl/CBSTM03B.CBL` | **Módulo:** `core` | **Tipo:** `SUBROUTINE`
- **Métricas:** 230 linhas (162 código, 26 comentários), 14 parágrafos, 9 estruturas `01`, 6 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{}`
- **Copybooks (0):** Nenhum
- **Arquivos COBOL (`FILE-CONTROL`):** `TRNX-FILE` -> DD `TRNXFILE` (INDEXED/SEQUENTIAL, key `FD-TRNXS-ID`); `XREF-FILE` -> DD `XREFFILE` (INDEXED/SEQUENTIAL, key `FD-XREF-CARD-NUM`); `CUST-FILE` -> DD `CUSTFILE` (INDEXED/RANDOM, key `FD-CUST-ID`); `ACCT-FILE` -> DD `ACCTFILE` (INDEXED/RANDOM, key `FD-ACCT-ID`)
- **Principais instruções COBOL:** `GO TO` (13), `IF` (12), `MOVE` (6), `CLOSE` (4), `EXIT` (4), `OPEN` (4), `PERFORM` (4), `READ` (4)
- **Parágrafos (14):** `0000-START`, `9999-GOBACK`, `1000-TRNXFILE-PROC`, `1900-EXIT`, `1999-EXIT`, `2000-XREFFILE-PROC`, `2900-EXIT`, `2999-EXIT`, `3000-CUSTFILE-PROC`, `3900-EXIT`, `3999-EXIT`, `4000-ACCTFILE-PROC`, `4900-EXIT`, `4999-EXIT`

### CBTRN01C

- **Arquivo:** `cbl/CBTRN01C.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 494 linhas (415 código, 45 comentários), 18 parágrafos, 21 estruturas `01`, 2 condições `88`, `REDEFINES`: 1, `OCCURS`: 0, usos numéricos: `{'BINARY': 5, 'COMP': 1}`
- **Copybooks (6):** `CVTRA06Y`, `CVCUS01Y`, `CVACT03Y`, `CVACT02Y`, `CVACT01Y`, `CVTRA05Y`
- **Arquivos COBOL (`FILE-CONTROL`):** `DALYTRAN-FILE` -> DD `DALYTRAN` (SEQUENTIAL/SEQUENTIAL); `CUSTOMER-FILE` -> DD `CUSTFILE` (INDEXED/RANDOM, key `FD-CUST-ID`); `XREF-FILE` -> DD `XREFFILE` (INDEXED/RANDOM, key `FD-XREF-CARD-NUM`); `CARD-FILE` -> DD `CARDFILE` (INDEXED/RANDOM, key `FD-CARD-NUM`); `ACCOUNT-FILE` -> DD `ACCTFILE` (INDEXED/RANDOM, key `FD-ACCT-ID`); `TRANSACT-FILE` -> DD `TRANFILE` (INDEXED/RANDOM, key `FD-TRANS-ID`)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (63), `PERFORM` (42), `IF` (33), `DISPLAY` (28), `EXIT` (14), `CONTINUE` (13), `ADD` (6), `CLOSE` (6)
- **Parágrafos (18):** `MAIN-PARA`, `1000-DALYTRAN-GET-NEXT`, `2000-LOOKUP-XREF`, `3000-READ-ACCOUNT`, `0000-DALYTRAN-OPEN`, `0100-CUSTFILE-OPEN`, `0200-XREFFILE-OPEN`, `0300-CARDFILE-OPEN`, `0400-ACCTFILE-OPEN`, `0500-TRANFILE-OPEN`, `9000-DALYTRAN-CLOSE`, `9100-CUSTFILE-CLOSE`, `9200-XREFFILE-CLOSE`, `9300-CARDFILE-CLOSE`, `9400-ACCTFILE-CLOSE`, `9500-TRANFILE-CLOSE`, `Z-ABEND-PROGRAM`, `Z-DISPLAY-IO-STATUS`

### CBTRN02C

- **Arquivo:** `cbl/CBTRN02C.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 731 linhas (619 código, 59 comentários), 26 parágrafos, 26 estruturas `01`, 2 condições `88`, `REDEFINES`: 2, `OCCURS`: 0, usos numéricos: `{'BINARY': 5, 'COMP': 1}`
- **Copybooks (5):** `CVTRA06Y`, `CVTRA05Y`, `CVACT03Y`, `CVACT01Y`, `CVTRA01Y`
- **Arquivos COBOL (`FILE-CONTROL`):** `DALYTRAN-FILE` -> DD `DALYTRAN` (SEQUENTIAL/SEQUENTIAL); `TRANSACT-FILE` -> DD `TRANFILE` (INDEXED/RANDOM, key `FD-TRANS-ID`); `XREF-FILE` -> DD `XREFFILE` (INDEXED/RANDOM, key `FD-XREF-CARD-NUM`); `DALYREJS-FILE` -> DD `DALYREJS` (SEQUENTIAL/SEQUENTIAL); `ACCOUNT-FILE` -> DD `ACCTFILE` (INDEXED/RANDOM, key `FD-ACCT-ID`); `TCATBAL-FILE` -> DD `TCATBALF` (INDEXED/RANDOM, key `FD-TRAN-CAT-KEY`)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (127), `PERFORM` (61), `IF` (48), `DISPLAY` (26), `EXIT` (23), `CONTINUE` (22), `ADD` (7), `CLOSE` (6)
- **Parágrafos (26):** `0000-DALYTRAN-OPEN`, `0100-TRANFILE-OPEN`, `0200-XREFFILE-OPEN`, `0300-DALYREJS-OPEN`, `0400-ACCTFILE-OPEN`, `0500-TCATBALF-OPEN`, `1000-DALYTRAN-GET-NEXT`, `1500-VALIDATE-TRAN`, `1500-A-LOOKUP-XREF`, `1500-B-LOOKUP-ACCT`, `2000-POST-TRANSACTION`, `2500-WRITE-REJECT-REC`, `2700-UPDATE-TCATBAL`, `2700-A-CREATE-TCATBAL-REC`, `2700-B-UPDATE-TCATBAL-REC`, `2800-UPDATE-ACCOUNT-REC`, `2900-WRITE-TRANSACTION-FILE`, `9000-DALYTRAN-CLOSE`, `9100-TRANFILE-CLOSE`, `9200-XREFFILE-CLOSE` ... (+6)

### CBTRN03C

- **Arquivo:** `cbl/CBTRN03C.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 649 linhas (545 código, 53 comentários), 26 parágrafos, 22 estruturas `01`, 2 condições `88`, `REDEFINES`: 1, `OCCURS`: 0, usos numéricos: `{'COMP-3': 2, 'BINARY': 5, 'COMP': 1}`
- **Copybooks (5):** `CVTRA05Y`, `CVACT03Y`, `CVTRA03Y`, `CVTRA04Y`, `CVTRA07Y`
- **Arquivos COBOL (`FILE-CONTROL`):** `TRANSACT-FILE` -> DD `TRANFILE` (SEQUENTIAL/SEQUENTIAL); `XREF-FILE` -> DD `CARDXREF` (INDEXED/RANDOM, key `FD-XREF-CARD-NUM`); `TRANTYPE-FILE` -> DD `TRANTYPE` (INDEXED/RANDOM, key `FD-TRAN-TYPE`); `TRANCATG-FILE` -> DD `TRANCATG` (INDEXED/RANDOM, key `FD-TRAN-CAT-KEY`); `REPORT-FILE` -> DD `TRANREPT` (SEQUENTIAL/SEQUENTIAL); `DATE-PARMS-FILE` -> DD `DATEPARM` (SEQUENTIAL/SEQUENTIAL)
- **Chamadas `CALL`:** `CEE3ABD (STATIC)`
- **Principais instruções COBOL:** `MOVE` (97), `PERFORM` (72), `IF` (38), `DISPLAY` (27), `EXIT` (24), `ADD` (16), `CONTINUE` (15), `CLOSE` (6)
- **Parágrafos (26):** `0550-DATEPARM-READ`, `1000-TRANFILE-GET-NEXT`, `1100-WRITE-TRANSACTION-REPORT`, `1110-WRITE-PAGE-TOTALS`, `1120-WRITE-ACCOUNT-TOTALS`, `1110-WRITE-GRAND-TOTALS`, `1120-WRITE-HEADERS`, `1111-WRITE-REPORT-REC`, `1120-WRITE-DETAIL`, `0000-TRANFILE-OPEN`, `0100-REPTFILE-OPEN`, `0200-CARDXREF-OPEN`, `0300-TRANTYPE-OPEN`, `0400-TRANCATG-OPEN`, `0500-DATEPARM-OPEN`, `1500-A-LOOKUP-XREF`, `1500-B-LOOKUP-TRANTYPE`, `1500-C-LOOKUP-TRANCATG`, `9000-TRANFILE-CLOSE`, `9100-REPTFILE-CLOSE` ... (+6)

### COACTUPC

- **Arquivo:** `cbl/COACTUPC.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 4236 linhas (3368 código, 492 comentários), 85 parágrafos, 8 estruturas `01`, 212 condições `88`, `REDEFINES`: 43, `OCCURS`: 1, usos numéricos: `{'COMP': 2, 'COMP-3': 4}`
- **Copybooks (18):** `CSUTLDWY`, `CVCRD01Y`, `CSLKPCDY`, `DFHBMSCA`, `DFHAID`, `COTTL01Y`, `COACTUP`, `CSDAT01Y`, `CSMSG01Y`, `CSMSG02Y`, `CSUSR01Y`, `CVACT01Y`, `CVACT03Y`, `CVCUS01Y`, `COCOM01Y`, `CSSETATY`, `CSSTRPFY`, `CSUTLDPY`
- **Operações CICS (17):** `{'HANDLE ABEND': 2, 'SYNCPOINT': 1, 'XCTL PROGRAM': 1, 'RETURN TRANSID': 1, 'RECEIVE MAP': 1, 'SEND MAP': 1, 'READ DATASET': 3, 'READ FILE': 2, 'REWRITE FILE': 2, 'SYNCPOINT ROLLBACK': 1, 'SEND': 1, 'ABEND': 1}`
  - Arquivos CICS: `LIT-ACCTFILENAME`, `LIT-CARDXREFNAME-ACCT-PATH`, `LIT-CUSTFILENAME`
  - Mapas BMS: `CCARD-NEXT-MAP`, `LIT-THISMAP`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['LIT-THISTRANID']
- **Principais instruções COBOL:** `MOVE` (495), `IF` (164), `SET` (152), `PERFORM` (61), `GO TO` (51), `CONTINUE` (46), `EXIT` (41), `STRING` (39)
- **Parágrafos (85):** `0000-MAIN`, `COMMON-RETURN`, `0000-MAIN-EXIT`, `1000-PROCESS-INPUTS`, `1000-PROCESS-INPUTS-EXIT`, `1100-RECEIVE-MAP`, `1100-RECEIVE-MAP-EXIT`, `1200-EDIT-MAP-INPUTS`, `1200-EDIT-MAP-INPUTS-EXIT`, `1205-COMPARE-OLD-NEW`, `1205-COMPARE-OLD-NEW-EXIT`, `1210-EDIT-ACCOUNT`, `1210-EDIT-ACCOUNT-EXIT`, `1215-EDIT-MANDATORY`, `1215-EDIT-MANDATORY-EXIT`, `1220-EDIT-YESNO`, `1220-EDIT-YESNO-EXIT`, `1225-EDIT-ALPHA-REQD`, `1225-EDIT-ALPHA-REQD-EXIT`, `1230-EDIT-ALPHANUM-REQD` ... (+65)

### COACTVWC

- **Arquivo:** `cbl/COACTVWC.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 941 linhas (703 código, 130 comentários), 35 parágrafos, 5 estruturas `01`, 28 condições `88`, `REDEFINES`: 2, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (15):** `CVCRD01Y`, `COCOM01Y`, `DFHBMSCA`, `DFHAID`, `COTTL01Y`, `COACTVW`, `CSDAT01Y`, `CSMSG01Y`, `CSMSG02Y`, `CSUSR01Y`, `CVACT01Y`, `CVACT02Y`, `CVACT03Y`, `CVCUS01Y`, `CSSTRPFY`
- **Operações CICS (15):** `{'HANDLE ABEND': 2, 'XCTL PROGRAM': 1, 'RETURN TRANSID': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'READ DATASET': 3, 'SEND TEXT': 2, 'RETURN': 2, 'SEND': 1, 'ABEND': 1}`
  - Arquivos CICS: `LIT-ACCTFILENAME`, `LIT-CARDXREFNAME-ACCT-PATH`, `LIT-CUSTFILENAME`
  - Mapas BMS: `CCARD-NEXT-MAP`, `LIT-THISMAP`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['LIT-THISTRANID']
- **Principais instruções COBOL:** `MOVE` (113), `SET` (34), `IF` (28), `PERFORM` (18), `EXIT` (17), `GO TO` (9), `EVALUATE` (5), `STRING` (4)
- **Parágrafos (35):** `0000-MAIN`, `COMMON-RETURN`, `0000-MAIN-EXIT`, `0000-MAIN-EXIT`, `1000-SEND-MAP`, `1000-SEND-MAP-EXIT`, `1100-SCREEN-INIT`, `1100-SCREEN-INIT-EXIT`, `1200-SETUP-SCREEN-VARS`, `1200-SETUP-SCREEN-VARS-EXIT`, `1300-SETUP-SCREEN-ATTRS`, `1300-SETUP-SCREEN-ATTRS-EXIT`, `1400-SEND-SCREEN`, `1400-SEND-SCREEN-EXIT`, `2000-PROCESS-INPUTS`, `2000-PROCESS-INPUTS-EXIT`, `2100-RECEIVE-MAP`, `2100-RECEIVE-MAP-EXIT`, `2200-EDIT-MAP-INPUTS`, `2200-EDIT-MAP-INPUTS-EXIT` ... (+15)

### COADM01C

- **Arquivo:** `cbl/COADM01C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 288 linhas (189 código, 58 comentários), 8 parágrafos, 2 estruturas `01`, 2 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 3}`
- **Copybooks (9):** `COCOM01Y`, `COADM02Y`, `COADM01`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (7):** `{'HANDLE CONDITION': 1, 'RETURN TRANSID': 2, 'XCTL PROGRAM': 2, 'SEND MAP': 1, 'RECEIVE MAP': 1}`
  - Mapas BMS: `COADM1A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (45), `PERFORM` (13), `IF` (6), `STRING` (3), `EVALUATE` (2), `SET` (2), `CONTINUE` (1), `INSPECT` (1)
- **Parágrafos (8):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `RETURN-TO-SIGNON-SCREEN`, `SEND-MENU-SCREEN`, `RECEIVE-MENU-SCREEN`, `POPULATE-HEADER-INFO`, `BUILD-MENU-OPTIONS`, `PGMIDERR-ERR-PARA`

### COBIL00C

- **Arquivo:** `cbl/COBIL00C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 572 linhas (420 código, 79 comentários), 16 parágrafos, 2 estruturas `01`, 8 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 2, 'COMP-3': 1}`
- **Copybooks (10):** `COCOM01Y`, `COBIL00`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CVACT01Y`, `CVACT03Y`, `CVTRA05Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (13):** `{'RETURN TRANSID': 1, 'ASKTIME': 1, 'FORMATTIME': 1, 'XCTL PROGRAM': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'READ DATASET': 2, 'REWRITE DATASET': 1, 'STARTBR DATASET': 1, 'READPREV DATASET': 1, 'ENDBR DATASET': 1, 'WRITE DATASET': 1}`
  - Arquivos CICS: `WS-ACCTDAT-FILE`, `WS-CXACAIX-FILE`, `WS-TRANSACT-FILE`
  - Mapas BMS: `COBIL0A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (98), `PERFORM` (38), `IF` (10), `EVALUATE` (9), `CONTINUE` (6), `DISPLAY` (6), `SET` (5), `INITIALIZE` (2)
- **Parágrafos (16):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `GET-CURRENT-TIMESTAMP`, `RETURN-TO-PREV-SCREEN`, `SEND-BILLPAY-SCREEN`, `RECEIVE-BILLPAY-SCREEN`, `POPULATE-HEADER-INFO`, `READ-ACCTDAT-FILE`, `UPDATE-ACCTDAT-FILE`, `READ-CXACAIX-FILE`, `STARTBR-TRANSACT-FILE`, `READPREV-TRANSACT-FILE`, `ENDBR-TRANSACT-FILE`, `WRITE-TRANSACT-FILE`, `CLEAR-CURRENT-SCREEN`, `INITIALIZE-ALL-FIELDS`

### COBSWAIT

- **Arquivo:** `cbl/COBSWAIT.cbl` | **Módulo:** `core` | **Tipo:** `BATCH`
- **Métricas:** 41 linhas (13 código, 22 comentários), 0 parágrafos, 2 estruturas `01`, 0 condições `88`, `REDEFINES`: 0, `OCCURS`: 0, usos numéricos: `{'COMP': 1}`
- **Copybooks (0):** Nenhum
- **Chamadas `CALL`:** `MVSWAIT (STATIC)`
- **Principais instruções COBOL:** `ACCEPT` (1), `CALL` (1), `MOVE` (1), `STOP RUN` (1)

### COCRDLIC

- **Arquivo:** `cbl/COCRDLIC.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 1459 linhas (1093 código, 203 comentários), 39 parágrafos, 5 estruturas `01`, 38 condições `88`, `REDEFINES`: 6, `OCCURS`: 4, usos numéricos: `{'COMP': 6, 'COMP-3': 1}`
- **Copybooks (11):** `CVCRD01Y`, `COCOM01Y`, `DFHBMSCA`, `DFHAID`, `COTTL01Y`, `COCRDLI`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `CVACT02Y`, `CSSTRPFY`
- **Operações CICS (18):** `{'XCTL PROGRAM': 3, 'RETURN TRANSID': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'STARTBR DATASET': 2, 'READNEXT DATASET': 2, 'ENDBR FILE': 2, 'READPREV DATASET': 2, 'SEND TEXT': 2, 'RETURN': 2}`
  - Arquivos CICS: `LIT-CARD-FILE`
  - Mapas BMS: `LIT-THISMAP`
  - Navegação: XCTL=['CCARD-NEXT-PROG', 'LIT-MENUPGM'], LINK=[], TRANSID=['LIT-THISTRANID']
- **Principais instruções COBOL:** `MOVE` (221), `SET` (65), `IF` (59), `PERFORM` (30), `CONTINUE` (20), `EXIT` (19), `GO TO` (16), `EVALUATE` (9)
- **Parágrafos (39):** `0000-MAIN`, `COMMON-RETURN`, `0000-MAIN-EXIT`, `1000-SEND-MAP`, `1000-SEND-MAP-EXIT`, `1100-SCREEN-INIT`, `1100-SCREEN-INIT-EXIT`, `1200-SCREEN-ARRAY-INIT`, `1200-SCREEN-ARRAY-INIT-EXIT`, `1250-SETUP-ARRAY-ATTRIBS`, `1250-SETUP-ARRAY-ATTRIBS-EXIT`, `1300-SETUP-SCREEN-ATTRS`, `1300-SETUP-SCREEN-ATTRS-EXIT`, `1400-SETUP-MESSAGE`, `1400-SETUP-MESSAGE-EXIT`, `1500-SEND-SCREEN`, `1500-SEND-SCREEN-EXIT`, `2000-RECEIVE-MAP`, `2000-RECEIVE-MAP-EXIT`, `2100-RECEIVE-SCREEN` ... (+19)

### COCRDSLC

- **Arquivo:** `cbl/COCRDSLC.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 887 linhas (642 código, 130 comentários), 34 parágrafos, 5 estruturas `01`, 28 condições `88`, `REDEFINES`: 6, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (13):** `CVCRD01Y`, `COCOM01Y`, `DFHBMSCA`, `DFHAID`, `COTTL01Y`, `COCRDSL`, `CSDAT01Y`, `CSMSG01Y`, `CSMSG02Y`, `CSUSR01Y`, `CVACT02Y`, `CVCUS01Y`, `CSSTRPFY`
- **Operações CICS (14):** `{'HANDLE ABEND': 2, 'XCTL PROGRAM': 1, 'RETURN TRANSID': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'READ FILE': 2, 'SEND TEXT': 2, 'RETURN': 2, 'SEND': 1, 'ABEND': 1}`
  - Arquivos CICS: `LIT-CARDFILENAME`, `LIT-CARDFILENAME-ACCT-PATH`
  - Mapas BMS: `CCARD-NEXT-MAP`, `LIT-THISMAP`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['LIT-THISTRANID']
- **Principais instruções COBOL:** `MOVE` (95), `SET` (41), `IF` (33), `PERFORM` (19), `EXIT` (16), `GO TO` (9), `EVALUATE` (4), `INITIALIZE` (2)
- **Parágrafos (34):** `0000-MAIN`, `COMMON-RETURN`, `0000-MAIN-EXIT`, `1000-SEND-MAP`, `1000-SEND-MAP-EXIT`, `1100-SCREEN-INIT`, `1100-SCREEN-INIT-EXIT`, `1200-SETUP-SCREEN-VARS`, `1200-SETUP-SCREEN-VARS-EXIT`, `1300-SETUP-SCREEN-ATTRS`, `1300-SETUP-SCREEN-ATTRS-EXIT`, `1400-SEND-SCREEN`, `1400-SEND-SCREEN-EXIT`, `2000-PROCESS-INPUTS`, `2000-PROCESS-INPUTS-EXIT`, `2100-RECEIVE-MAP`, `2100-RECEIVE-MAP-EXIT`, `2200-EDIT-MAP-INPUTS`, `2200-EDIT-MAP-INPUTS-EXIT`, `2210-EDIT-ACCOUNT` ... (+14)

### COCRDUPC

- **Arquivo:** `cbl/COCRDUPC.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 1560 linhas (1194 código, 195 comentários), 45 parágrafos, 5 estruturas `01`, 65 condições `88`, `REDEFINES`: 8, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (13):** `CVCRD01Y`, `COCOM01Y`, `DFHBMSCA`, `DFHAID`, `COTTL01Y`, `COCRDUP`, `CSDAT01Y`, `CSMSG01Y`, `CSMSG02Y`, `CSUSR01Y`, `CVACT02Y`, `CVCUS01Y`, `CSSTRPFY`
- **Operações CICS (12):** `{'HANDLE ABEND': 2, 'SYNCPOINT': 1, 'XCTL PROGRAM': 1, 'RETURN TRANSID': 1, 'RECEIVE MAP': 1, 'SEND MAP': 1, 'READ FILE': 2, 'REWRITE FILE': 1, 'SEND': 1, 'ABEND': 1}`
  - Arquivos CICS: `LIT-CARDFILENAME`
  - Mapas BMS: `CCARD-NEXT-MAP`, `LIT-THISMAP`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['LIT-THISTRANID']
- **Principais instruções COBOL:** `MOVE` (171), `SET` (104), `IF` (72), `PERFORM` (26), `EXIT` (23), `GO TO` (21), `CONTINUE` (10), `EVALUATE` (8)
- **Parágrafos (45):** `0000-MAIN`, `COMMON-RETURN`, `0000-MAIN-EXIT`, `1000-PROCESS-INPUTS`, `1000-PROCESS-INPUTS-EXIT`, `1100-RECEIVE-MAP`, `1100-RECEIVE-MAP-EXIT`, `1200-EDIT-MAP-INPUTS`, `1200-EDIT-MAP-INPUTS-EXIT`, `1210-EDIT-ACCOUNT`, `1210-EDIT-ACCOUNT-EXIT`, `1220-EDIT-CARD`, `1220-EDIT-CARD-EXIT`, `1230-EDIT-NAME`, `1230-EDIT-NAME-EXIT`, `1240-EDIT-CARDSTATUS`, `1240-EDIT-CARDSTATUS-EXIT`, `1250-EDIT-EXPIRY-MON`, `1250-EDIT-EXPIRY-MON-EXIT`, `1260-EDIT-EXPIRY-YEAR` ... (+25)

### COMEN01C

- **Arquivo:** `cbl/COMEN01C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 308 linhas (213 código, 53 comentários), 7 parágrafos, 2 estruturas `01`, 2 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 3}`
- **Copybooks (9):** `COCOM01Y`, `COMEN02Y`, `COMEN01`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (7):** `{'RETURN TRANSID': 1, 'INQUIRE PROGRAM': 1, 'XCTL PROGRAM': 3, 'SEND MAP': 1, 'RECEIVE MAP': 1}`
  - Mapas BMS: `COMEN1A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (53), `PERFORM` (13), `IF` (7), `EVALUATE` (3), `SET` (3), `STRING` (3), `CONTINUE` (1), `INSPECT` (1)
- **Parágrafos (7):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `RETURN-TO-SIGNON-SCREEN`, `SEND-MENU-SCREEN`, `RECEIVE-MENU-SCREEN`, `POPULATE-HEADER-INFO`, `BUILD-MENU-OPTIONS`

### CORPT00C

- **Arquivo:** `cbl/CORPT00C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 649 linhas (498 código, 63 comentários), 10 parágrafos, 4 estruturas `01`, 8 condições `88`, `REDEFINES`: 1, `OCCURS`: 2, usos numéricos: `{'COMP': 4}`
- **Copybooks (8):** `COCOM01Y`, `CORPT00`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CVTRA05Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (7):** `{'RETURN TRANSID': 2, 'WRITEQ TD': 1, 'XCTL PROGRAM': 1, 'SEND MAP': 2, 'RECEIVE MAP': 1}`
  - Mapas BMS: `CORPT0A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
  - Filas CICS (TDQ/TSQ): `JOBS`
- **Chamadas `CALL`:** `CSUTLDTC (STATIC)`
- **Principais instruções COBOL:** `MOVE` (125), `PERFORM` (34), `IF` (20), `COMPUTE` (7), `SET` (6), `CONTINUE` (5), `EVALUATE` (5), `STRING` (3)
- **Parágrafos (10):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `SUBMIT-JOB-TO-INTRDR`, `WIRTE-JOBSUB-TDQ`, `RETURN-TO-PREV-SCREEN`, `SEND-TRNRPT-SCREEN`, `RETURN-TO-CICS`, `RECEIVE-TRNRPT-SCREEN`, `POPULATE-HEADER-INFO`, `INITIALIZE-ALL-FIELDS`

### COSGN00C

- **Arquivo:** `cbl/COSGN00C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 260 linhas (172 código, 49 comentários), 6 parágrafos, 2 estruturas `01`, 2 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (8):** `COCOM01Y`, `COSGN00`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (10):** `{'RETURN TRANSID': 1, 'RECEIVE MAP': 1, 'SEND MAP': 1, 'SEND TEXT': 1, 'RETURN': 1, 'ASSIGN': 2, 'READ DATASET': 1, 'XCTL PROGRAM': 2}`
  - Arquivos CICS: `WS-USRSEC-FILE`
  - Mapas BMS: `COSGN0A`
  - Navegação: XCTL=['COADM01C', 'COMEN01C'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (41), `PERFORM` (11), `IF` (4), `EVALUATE` (3), `CONTINUE` (1), `SET` (1)
- **Parágrafos (6):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `SEND-SIGNON-SCREEN`, `SEND-PLAIN-TEXT`, `POPULATE-HEADER-INFO`, `READ-USER-SEC-FILE`

### COTRN00C

- **Arquivo:** `cbl/COTRN00C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 699 linhas (529 código, 82 comentários), 16 parágrafos, 2 estruturas `01`, 8 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 5}`
- **Copybooks (8):** `COCOM01Y`, `COTRN00`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CVTRA05Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (10):** `{'RETURN TRANSID': 1, 'XCTL PROGRAM': 2, 'SEND MAP': 2, 'RECEIVE MAP': 1, 'STARTBR DATASET': 1, 'READNEXT DATASET': 1, 'READPREV DATASET': 1, 'ENDBR DATASET': 1}`
  - Arquivos CICS: `WS-TRANSACT-FILE`
  - Mapas BMS: `COTRN0A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (178), `PERFORM` (42), `IF` (26), `SET` (14), `CONTINUE` (8), `EVALUATE` (8), `COMPUTE` (4), `DISPLAY` (3)
- **Parágrafos (16):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `PROCESS-PF7-KEY`, `PROCESS-PF8-KEY`, `PROCESS-PAGE-FORWARD`, `PROCESS-PAGE-BACKWARD`, `POPULATE-TRAN-DATA`, `INITIALIZE-TRAN-DATA`, `RETURN-TO-PREV-SCREEN`, `SEND-TRNLST-SCREEN`, `RECEIVE-TRNLST-SCREEN`, `POPULATE-HEADER-INFO`, `STARTBR-TRANSACT-FILE`, `READNEXT-TRANSACT-FILE`, `READPREV-TRANSACT-FILE`, `ENDBR-TRANSACT-FILE`

### COTRN01C

- **Arquivo:** `cbl/COTRN01C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 330 linhas (231 código, 57 comentários), 9 parágrafos, 2 estruturas `01`, 6 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (8):** `COCOM01Y`, `COTRN01`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CVTRA05Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (5):** `{'RETURN TRANSID': 1, 'XCTL PROGRAM': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'READ DATASET': 1}`
  - Arquivos CICS: `WS-TRANSACT-FILE`
  - Mapas BMS: `COTRN1A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (57), `PERFORM` (17), `IF` (7), `EVALUATE` (3), `SET` (3), `CONTINUE` (2), `DISPLAY` (1)
- **Parágrafos (9):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `RETURN-TO-PREV-SCREEN`, `SEND-TRNVIEW-SCREEN`, `RECEIVE-TRNVIEW-SCREEN`, `POPULATE-HEADER-INFO`, `READ-TRANSACT-FILE`, `CLEAR-CURRENT-SCREEN`, `INITIALIZE-ALL-FIELDS`

### COTRN02C

- **Arquivo:** `cbl/COTRN02C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 783 linhas (614 código, 85 comentários), 18 parágrafos, 3 estruturas `01`, 6 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (10):** `COCOM01Y`, `COTRN02`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CVTRA05Y`, `CVACT01Y`, `CVACT03Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (11):** `{'RETURN TRANSID': 2, 'XCTL PROGRAM': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'READ DATASET': 2, 'STARTBR DATASET': 1, 'READPREV DATASET': 1, 'ENDBR DATASET': 1, 'WRITE DATASET': 1}`
  - Arquivos CICS: `WS-CCXREF-FILE`, `WS-CXACAIX-FILE`, `WS-TRANSACT-FILE`
  - Mapas BMS: `COTRN2A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Chamadas `CALL`:** `CSUTLDTC (STATIC)`
- **Principais instruções COBOL:** `MOVE` (173), `PERFORM` (61), `IF` (14), `EVALUATE` (13), `CONTINUE` (11), `DISPLAY` (5), `COMPUTE` (4), `SET` (3)
- **Parágrafos (18):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `VALIDATE-INPUT-KEY-FIELDS`, `VALIDATE-INPUT-DATA-FIELDS`, `ADD-TRANSACTION`, `COPY-LAST-TRAN-DATA`, `RETURN-TO-PREV-SCREEN`, `SEND-TRNADD-SCREEN`, `RECEIVE-TRNADD-SCREEN`, `POPULATE-HEADER-INFO`, `READ-CXACAIX-FILE`, `READ-CCXREF-FILE`, `STARTBR-TRANSACT-FILE`, `READPREV-TRANSACT-FILE`, `ENDBR-TRANSACT-FILE`, `WRITE-TRANSACT-FILE`, `CLEAR-CURRENT-SCREEN`, `INITIALIZE-ALL-FIELDS`

### COUSR00C

- **Arquivo:** `cbl/COUSR00C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 695 linhas (531 código, 80 comentários), 16 parágrafos, 3 estruturas `01`, 8 condições `88`, `REDEFINES`: 0, `OCCURS`: 2, usos numéricos: `{'COMP': 5}`
- **Copybooks (8):** `COCOM01Y`, `COUSR00`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (11):** `{'RETURN TRANSID': 1, 'XCTL PROGRAM': 3, 'SEND MAP': 2, 'RECEIVE MAP': 1, 'STARTBR DATASET': 1, 'READNEXT DATASET': 1, 'READPREV DATASET': 1, 'ENDBR DATASET': 1}`
  - Arquivos CICS: `WS-USRSEC-FILE`
  - Mapas BMS: `COUSR0A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (173), `PERFORM` (41), `IF` (25), `SET` (14), `CONTINUE` (8), `EVALUATE` (8), `COMPUTE` (4), `DISPLAY` (3)
- **Parágrafos (16):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `PROCESS-PF7-KEY`, `PROCESS-PF8-KEY`, `PROCESS-PAGE-FORWARD`, `PROCESS-PAGE-BACKWARD`, `POPULATE-USER-DATA`, `INITIALIZE-USER-DATA`, `RETURN-TO-PREV-SCREEN`, `SEND-USRLST-SCREEN`, `RECEIVE-USRLST-SCREEN`, `POPULATE-HEADER-INFO`, `STARTBR-USER-SEC-FILE`, `READNEXT-USER-SEC-FILE`, `READPREV-USER-SEC-FILE`, `ENDBR-USER-SEC-FILE`

### COUSR01C

- **Arquivo:** `cbl/COUSR01C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 299 linhas (198 código, 61 comentários), 9 parágrafos, 2 estruturas `01`, 2 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (8):** `COCOM01Y`, `COUSR01`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (5):** `{'RETURN TRANSID': 1, 'XCTL PROGRAM': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'WRITE DATASET': 1}`
  - Arquivos CICS: `WS-USRSEC-FILE`
  - Mapas BMS: `COUSR1A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (58), `PERFORM` (20), `IF` (4), `EVALUATE` (3), `SET` (2), `CONTINUE` (1), `STRING` (1)
- **Parágrafos (9):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `RETURN-TO-PREV-SCREEN`, `SEND-USRADD-SCREEN`, `RECEIVE-USRADD-SCREEN`, `POPULATE-HEADER-INFO`, `WRITE-USER-SEC-FILE`, `CLEAR-CURRENT-SCREEN`, `INITIALIZE-ALL-FIELDS`

### COUSR02C

- **Arquivo:** `cbl/COUSR02C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 414 linhas (303 código, 63 comentários), 11 parágrafos, 2 estruturas `01`, 6 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (8):** `COCOM01Y`, `COUSR02`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (6):** `{'RETURN TRANSID': 1, 'XCTL PROGRAM': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'READ DATASET': 1, 'REWRITE DATASET': 1}`
  - Arquivos CICS: `WS-USRSEC-FILE`
  - Mapas BMS: `COUSR2A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (80), `PERFORM` (31), `IF` (13), `SET` (7), `EVALUATE` (5), `CONTINUE` (3), `DISPLAY` (2), `STRING` (1)
- **Parágrafos (11):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `UPDATE-USER-INFO`, `RETURN-TO-PREV-SCREEN`, `SEND-USRUPD-SCREEN`, `RECEIVE-USRUPD-SCREEN`, `POPULATE-HEADER-INFO`, `READ-USER-SEC-FILE`, `UPDATE-USER-SEC-FILE`, `CLEAR-CURRENT-SCREEN`, `INITIALIZE-ALL-FIELDS`

### COUSR03C

- **Arquivo:** `cbl/COUSR03C.cbl` | **Módulo:** `core` | **Tipo:** `ONLINE_CICS`
- **Métricas:** 359 linhas (251 código, 63 comentários), 11 parágrafos, 2 estruturas `01`, 6 condições `88`, `REDEFINES`: 0, `OCCURS`: 1, usos numéricos: `{'COMP': 2}`
- **Copybooks (8):** `COCOM01Y`, `COUSR03`, `COTTL01Y`, `CSDAT01Y`, `CSMSG01Y`, `CSUSR01Y`, `DFHAID`, `DFHBMSCA`
- **Operações CICS (6):** `{'RETURN TRANSID': 1, 'XCTL PROGRAM': 1, 'SEND MAP': 1, 'RECEIVE MAP': 1, 'READ DATASET': 1, 'DELETE DATASET': 1}`
  - Arquivos CICS: `WS-USRSEC-FILE`
  - Mapas BMS: `COUSR3A`
  - Navegação: XCTL=['CDEMO-TO-PROGRAM'], LINK=[], TRANSID=['WS-TRANID']
- **Principais instruções COBOL:** `MOVE` (61), `PERFORM` (26), `IF` (8), `EVALUATE` (5), `CONTINUE` (3), `SET` (3), `DISPLAY` (2), `STRING` (1)
- **Parágrafos (11):** `MAIN-PARA`, `PROCESS-ENTER-KEY`, `DELETE-USER-INFO`, `RETURN-TO-PREV-SCREEN`, `SEND-USRDEL-SCREEN`, `RECEIVE-USRDEL-SCREEN`, `POPULATE-HEADER-INFO`, `READ-USER-SEC-FILE`, `DELETE-USER-SEC-FILE`, `CLEAR-CURRENT-SCREEN`, `INITIALIZE-ALL-FIELDS`

### CSUTLDTC

- **Arquivo:** `cbl/CSUTLDTC.cbl` | **Módulo:** `core` | **Tipo:** `SUBROUTINE`
- **Métricas:** 157 linhas (114 código, 29 comentários), 2 parágrafos, 8 estruturas `01`, 9 condições `88`, `REDEFINES`: 3, `OCCURS`: 2, usos numéricos: `{'BINARY': 8}`
- **Copybooks (0):** Nenhum
- **Chamadas `CALL`:** `CEEDAYS (STATIC)`
- **Principais instruções COBOL:** `MOVE` (21), `EXIT` (2), `CALL` (1), `EVALUATE` (1), `INITIALIZE` (1), `PERFORM` (1)
- **Parágrafos (2):** `A000-MAIN`, `A000-MAIN-EXIT`

