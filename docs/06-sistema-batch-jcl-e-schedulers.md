# 06 — Sistema Batch (JCL, PROCs, Assembler, Utilitários e Schedulers)

Mapeamento completo dos **46 JCLs**, **2 PROCs** (`REPROC`, `TRANREPT`), **2 rotinas Assembler** (`MVSWAIT`, `COBDATFT`) e definições de agendamento **CA-7** (`CardDemo.ca7`) e **Control-M** (`CardDemo.controlm`).

## 1. Rotinas Assembler

| Rotina | Arquivo | Macros / SVCs | Função | Equivalente Java/AWS |
|---|---|---|---|---|
| `MVSWAIT` | `app/asm/MVSWAIT.asm` | `ASMWAIT` (`STIMER`) | Pausa execução batch em centésimos de segundo (chamada por `COBSWAIT` / `WAITSTEP.jcl`) | `Thread.sleep` / Step Functions `Wait` state |
| `COBDATFT` | `app/asm/COBDATFT.asm` | `COCDATFT` macro | Converte datas entre `YYYYMMDD` (tipo `1`) e `YYYY-MM-DD` (tipo `2`); retorna `'INVALID INPUT'` em caso de erro | `java.time.LocalDate` + `DateTimeFormatter` |

## 2. Catálogo Completo de Jobs JCL (46 Jobs)

| Job | Arquivo | Módulo | Steps | Programas / Utilitários (`PGM=`) | PROCs | Datasets Principais |
|---|---|---|---:|---|---|---|
| `CBPAUP0J` | `app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl` | `app-authorization-ims-db2-mq` | 1 | `DFSRRC00` | - | `IMS.DBDLIB`, `IMS.PROCLIB`, `IMS.PSBLIB` (+2) |
| `DBPAUTP0` | `app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl` | `app-authorization-ims-db2-mq` | 2 | `DFSRRC00`, `IEFBR14` | - | `AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0`, `AWS.M2.CARDDEMO.LOADLIB`, `OEM.IMS.IMSP.DBDLIB` (+8) |
| `LOADPADB` | `app-authorization-ims-db2-mq/jcl/LOADPADB.JCL` | `app-authorization-ims-db2-mq` | 1 | `DFSRRC00` | - | `AWS.M2.CARDDEMO.LOADLIB`, `AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO`, `AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO` (+5) |
| `UNLDGSAM` | `app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL` | `app-authorization-ims-db2-mq` | 1 | `DFSRRC00` | - | `AWS.M2.CARDDEMO.LOADLIB`, `AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM`, `AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM` (+7) |
| `UNLDPADB` | `app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL` | `app-authorization-ims-db2-mq` | 2 | `DFSRRC00`, `IEFBR14` | - | `AWS.M2.CARDDEMO.LOADLIB`, `AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO`, `AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO` (+7) |
| `CREADB2` | `app-transaction-type-db2/jcl/CREADB21.jcl` | `app-transaction-type-db2` | 5 | `IEFBR14`, `IKJEFT01` | - | `&LBNM..CNTL(DB2CREAT)`, `&LBNM..CNTL(DB2FREE)`, `&LBNM..CNTL(DB2LTCAT)` (+6) |
| `MNTTRDB2` | `app-transaction-type-db2/jcl/MNTTRDB2.jcl` | `app-transaction-type-db2` | 1 | `IKJEFT01` | - | `AWS.M2.CARDDEMO.DBRMLIB`, `AWS.M2.CARDDEMO.LOADLIB`, `INPFILE` (+2) |
| `TRANEXTR` | `app-transaction-type-db2/jcl/TRANEXTR.jcl` | `app-transaction-type-db2` | 5 | `IEBGENER`, `IEFBR14`, `IKJEFT01` | - | `&HLQ..TRANCATG.PS`, `&HLQ..TRANCATG.PS.BKUP(+1)`, `&HLQ..TRANTYPE.BKUP(+1)` (+3) |
| `ACCTFILE` | `jcl/ACCTFILE.jcl` | `core` | 3 | `IDCAMS` | - | `AWS.M2.CARDDEMO.ACCTDATA.PS`, `AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS` |
| `CARDFILE` | `jcl/CARDFILE.jcl` | `core` | 8 | `IDCAMS`, `SDSF` | - | `AWS.M2.CARDDEMO.CARDDATA.PS`, `AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS` |
| `CBADMCDJ` | `jcl/CBADMCDJ.jcl` | `core` | 1 | `DFHCSDUP` | - | `OEM.CICSTS.DFHCSD`, `OEM.CICSTS.V05R06M0.CICS.SDFHLOAD` |
| `CBEXPORT` | `jcl/CBEXPORT.jcl` | `core` | 2 | `CBEXPORT`, `IDCAMS` | - | `AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS`, `AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS`, `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS` (+4) |
| `CBIMPORT` | `jcl/CBIMPORT.jcl` | `core` | 1 | `CBIMPORT` | - | `AWS.M2.CARDDEMO.ACCTDATA.IMPORT`, `AWS.M2.CARDDEMO.CARDXREF.IMPORT`, `AWS.M2.CARDDEMO.CUSTDATA.IMPORT` (+4) |
| `CLOSEFIL` | `jcl/CLOSEFIL.jcl` | `core` | 1 | `SDSF` | - | - |
| `COMBTRAN` | `jcl/COMBTRAN.jcl` | `core` | 2 | `IDCAMS`, `SORT` | - | `AWS.M2.CARDDEMO.SYSTRAN(0)`, `AWS.M2.CARDDEMO.TRANSACT.BKUP(0)`, `AWS.M2.CARDDEMO.TRANSACT.COMBINED(+1)` (+1) |
| `CREASTMT` | `jcl/CREASTMT.JCL` | `core` | 5 | `CBSTM03A`, `IDCAMS`, `IEFBR14`, `SORT` | - | `AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS`, `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS`, `AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS` (+6) |
| `CUSTFILE` | `jcl/CUSTFILE.jcl` | `core` | 5 | `IDCAMS`, `SDSF` | - | `AWS.M2.CARDDEMO.CUSTDATA.PS`, `AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS` |
| `DALYREJS` | `jcl/DALYREJS.jcl` | `core` | 1 | `IDCAMS` | - | - |
| `DEFCUST` | `jcl/DEFCUST.jcl` | `core` | 2 | `IDCAMS` | - | - |
| `DEFGDGB` | `jcl/DEFGDGB.jcl` | `core` | 1 | `IDCAMS` | - | - |
| `DEFGDGD` | `jcl/DEFGDGD.jcl` | `core` | 6 | `IDCAMS`, `IEBGENER` | - | `AWS.M2.CARDDEMO.DISCGRP.BKUP(+1)`, `AWS.M2.CARDDEMO.DISCGRP.PS`, `AWS.M2.CARDDEMO.TRANCATG.PS` (+3) |
| `DISCGRP` | `jcl/DISCGRP.jcl` | `core` | 3 | `IDCAMS` | - | `AWS.M2.CARDDEMO.DISCGRP.PS`, `AWS.M2.CARDDEMO.DISCGRP.VSAM.KSDS` |
| `DUSRSECJ` | `jcl/DUSRSECJ.jcl` | `core` | 4 | `IDCAMS`, `IEBGENER`, `IEFBR14` | - | `AWS.M2.CARDDEMO.USRSEC.PS`, `AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS` |
| `ESDSRRDS` | `jcl/ESDSRRDS.jcl` | `core` | 6 | `IDCAMS`, `IEBGENER`, `IEFBR14` | - | `AWS.M2.CARDDEMO.ESDSRRDS.PS`, `AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS`, `AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS` |
| `FTPJCLS` | `jcl/FTPJCL.JCL` | `core` | 1 | `FTP` | - | - |
| `INTCALC` | `jcl/INTCALC.jcl` | `core` | 1 | `CBACT04C` | - | `AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS`, `AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH`, `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS` (+4) |
| `INTRDRJ1` | `jcl/INTRDRJ1.JCL` | `core` | 2 | `IDCAMS`, `IEBGENER` | - | `AWS.M2.CARDDEMO.JCL(INTRDRJ2)`, `AWS.M2.CARDEMO.FTP.TEST`, `AWS.M2.CARDEMO.FTP.TEST.BKUP` |
| `INTRDRJ2` | `jcl/INTRDRJ2.JCL` | `core` | 1 | `IDCAMS` | - | `AWS.M2.CARDEMO.FTP.TEST.BKUP`, `AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR` |
| `OPENFIL` | `jcl/OPENFIL.jcl` | `core` | 1 | `SDSF` | - | - |
| `POSTTRAN` | `jcl/POSTTRAN.jcl` | `core` | 1 | `CBTRN02C` | - | `AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS`, `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS`, `AWS.M2.CARDDEMO.DALYREJS(+1)` (+4) |
| `PRTCATBL` | `jcl/PRTCATBL.jcl` | `core` | 3 | `IEFBR14`, `SORT` | `REPROC` | `AWS.M2.CARDDEMO.TCATBALF.BKUP(+1)`, `AWS.M2.CARDDEMO.TCATBALF.REPT`, `AWS.M2.CARDDEMO.TCATBALF.VSAM.KSDS` |
| `READACCT` | `jcl/READACCT.jcl` | `core` | 2 | `CBACT01C`, `IEFBR14` | - | `AWS.M2.CARDDEMO.ACCTDATA.ARRYPS`, `AWS.M2.CARDDEMO.ACCTDATA.PSCOMP`, `AWS.M2.CARDDEMO.ACCTDATA.VBPS` (+2) |
| `READCARD` | `jcl/READCARD.jcl` | `core` | 1 | `CBACT02C` | - | `AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS`, `AWS.M2.CARDDEMO.LOADLIB` |
| `READCUST` | `jcl/READCUST.jcl` | `core` | 1 | `CBCUS01C` | - | `AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS`, `AWS.M2.CARDDEMO.LOADLIB` |
| `READXREF` | `jcl/READXREF.jcl` | `core` | 1 | `CBACT03C` | - | `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS`, `AWS.M2.CARDDEMO.LOADLIB` |
| `REPTFILE` | `jcl/REPTFILE.jcl` | `core` | 1 | `IDCAMS` | - | - |
| `TCATBALF` | `jcl/TCATBALF.jcl` | `core` | 3 | `IDCAMS` | - | `AWS.M2.CARDDEMO.TCATBALF.PS`, `AWS.M2.CARDDEMO.TCATBALF.VSAM.KSDS` |
| `TRANBKP` | `jcl/TRANBKP.jcl` | `core` | 3 | `IDCAMS` | `REPROC` | `AWS.M2.CARDDEMO.TRANSACT.BKUP(+1)`, `AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS` |
| `TRANCATG` | `jcl/TRANCATG.jcl` | `core` | 3 | `IDCAMS` | - | `AWS.M2.CARDDEMO.TRANCATG.PS`, `AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS` |
| `TRANFILE` | `jcl/TRANFILE.jcl` | `core` | 8 | `IDCAMS`, `SDSF` | - | `AWS.M2.CARDDEMO.DALYTRAN.PS.INIT`, `AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS` |
| `TRANIDX` | `jcl/TRANIDX.jcl` | `core` | 3 | `IDCAMS` | - | - |
| `TRANREPT` | `jcl/TRANREPT.jcl` | `core` | 3 | `CBTRN03C`, `SORT` | `REPROC` | `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS`, `AWS.M2.CARDDEMO.DATEPARM`, `AWS.M2.CARDDEMO.LOADLIB` (+6) |
| `TRANTYPE` | `jcl/TRANTYPE.jcl` | `core` | 3 | `IDCAMS` | - | `AWS.M2.CARDDEMO.TRANTYPE.PS`, `AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS` |
| `TXT2PDF1` | `jcl/TXT2PDF1.JCL` | `core` | 1 | `IKJEFT1B` | - | `AWS.M2.CARDDEMO.STATEMNT.PS`, `AWS.M2.LBD.TXT2PDF.EXEC`, `AWS.M2.LBD.TXT2PDF.LOAD` |
| `WAITSTEP` | `jcl/WAITSTEP.jcl` | `core` | 1 | `COBSWAIT` | - | `AWS.M2.CARDDEMO.LOADLIB` |
| `XREFFILE` | `jcl/XREFFILE.jcl` | `core` | 6 | `IDCAMS` | - | `AWS.M2.CARDDEMO.CARDXREF.PS`, `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS` |

## 3. PROCs Reutilizáveis

- **`REPROC`** (`proc/REPROC.prc`): 1 steps — Programas: `IDCAMS`
- **`TRANREPT`** (`proc/TRANREPT.prc`): 3 steps — Programas: `CBTRN03C`, `SORT`

## 4. Utilitários Mainframe Identificados e Equivalentes na AWS

| Utilitário Mainframe | Uso no CardDemo | Equivalente Java / AWS |
|---|---|---|
| `IDCAMS` | `DELETE`, `DEFINE CLUSTER`, `DEFINE AIX`, `BLDINDEX`, `REPRO` de VSAM e GDGs | Flyway/Liquibase DDL (Aurora PostgreSQL) + AWS DMS / S3 versionado |
| `SORT` (DFSORT/SyncSort) | Ordenação e combinação de transações (`COMBTRAN`, `TRANREPT`, `CREASTMT`) | `ORDER BY` SQL no Aurora ou Spring Batch `ItemReader` / AWS Glue |
| `IEBGENER` / `IEFBR14` | Cópia e alocação/exclusão de datasets sequenciais | S3 Copy/Put/Delete via AWS SDK / Step Functions |
| `IKJEFT01` / `DSNTEP4` / `DSNTIAUL` / `DSNUTILB` | Execução de SQL/DDL e carga/descarga DB2 | `psql` / Flyway / Spring Batch JDBC / Aurora S3 Import-Export |
| `DFSRRC00` | Execução de programas batch IMS (DLI/BMP: `CBPAUP0C`, `PAUDBLOD`, `PAUDBUNL`, `DBUNLDGS`) | Spring Batch container (AWS Batch / ECS Task) sobre Aurora PostgreSQL |
| `FTP` (`FTPJCL.JCL`) | Transferência de arquivos | AWS Transfer Family (SFTP) ou S3 presigned/event-driven |
| `TXT2PDF` (`TXT2PDF1.JCL`) | Conversão de extrato texto para PDF | Biblioteca Java (OpenPDF / Apache PDFBox) gravando PDF no S3 |
| `INTRDR` (`INTRDRJ1`/`J2`, CICS TDQ `JOBS`) | Submissão dinâmica de JCL | Amazon EventBridge / SQS disparando Step Functions / AWS Batch |
| `COBSWAIT` + `MVSWAIT` | Espera sincronizada entre jobs (`WAITSTEP.jcl`) | Estado `Wait` do AWS Step Functions (zero custo de compute ocioso) |

## 5. Cadeia de Orquestração Batch (CA-7 / Control-M)

Baseado em `app/scheduler/CardDemo.ca7`, `app/scheduler/CardDemo.controlm` e `scripts/run_full_batch.sh`:

```mermaid
flowchart LR
    CLOSEFIL[CLOSEFIL<br/>Fecha arquivos CICS] --> CBPAUP0J[CBPAUP0J<br/>Expurgo Auth IMS]
    CBPAUP0J --> POSTTRAN[POSTTRAN / CBTRN02C<br/>Postagem Diária de Transações]
    POSTTRAN --> WAITSTEP[WAITSTEP / MVSWAIT]
    WAITSTEP --> INTCALC[INTCALC / CBACT04C<br/>Cálculo de Juros Mensal]
    INTCALC --> CREASTMT[CREASTMT / CBSTM03A+B<br/>Geração de Extratos]
    CREASTMT --> TRANBKP[TRANBKP + COMBTRAN<br/>Backup & Consolidação GDG]
    TRANBKP --> TRANREPT[TRANREPT / CBTRN03C<br/>Relatório de Transações]
    TRANREPT --> OPENFIL[OPENFIL<br/>Reabre arquivos CICS]
```

> **Nota de modernização:** No mainframe, `CLOSEFIL`/`OPENFIL` existem porque CICS e Batch disputam acesso exclusivo aos arquivos VSAM. Ao migrar para **Aurora PostgreSQL** (MVCC), essa janela de indisponibilidade online desaparece completamente.
