# 05 — Sistema Online CICS, Transações e Mapas BMS

O subsistema online do CardDemo opera sob **CICS** com arquitetura **pseudo-conversacional** (`SEND MAP` -> `RETURN TRANSID(...) COMMAREA(...)` -> `RECEIVE MAP`), mantendo o estado de navegação no copybook `COCOM01Y` (`CARDDEMO-COMMAREA`).

## 1. Inventário de Transações CICS (25 Transações)

| TRANSID | Programa COBOL | Módulo | Mapas BMS | Arquivos/DB/MQ | Alvos `XCTL`/`LINK` |
|---|---|---|---|---|---|
| `CP00` | `COPAUA0C` | `app-authorization-ims-db2-mq` | - | VSAM: WS-ACCTFILENAME, WS-CCXREF-FILE, WS-CUSTFILENAME; IMS: PAUTDTL1, PAUTSUM0; MQ; TDQ: CSSL | - |
| `CPVD` | `COPAUS1C` | `app-authorization-ims-db2-mq` | `COPAU1A` | IMS: PAUTDTL1, PAUTSUM0 | `CDEMO-TO-PROGRAM`, `WS-PGM-AUTH-FRAUD` |
| `CPVS` | `COPAUS0C` | `app-authorization-ims-db2-mq` | `COPAU0A` | VSAM: WS-ACCTFILENAME, WS-CARDXREFNAME-ACCT-PATH, WS-CUSTFILENAME; IMS: PAUTDTL1, PAUTSUM0 | `CDEMO-TO-PROGRAM` |
| `CTLI` | `COTRTLIC` | `app-transaction-type-db2` | `LIT-THISMAP` | DB2: CARDDEMO.TRANSACTION_TYPE | `CDEMO-TO-PROGRAM`, `LIT-ADDTPGM` |
| `CTTU` | `COTRTUPC` | `app-transaction-type-db2` | `CCARD-NEXT-MAP`, `LIT-THISMAP` | DB2: CARDDEMO.TRANSACTION_TYPE | `CDEMO-TO-PROGRAM` |
| `CDRA` | `COACCT01` | `app-vsam-mq` | - | VSAM: LIT-ACCTFILENAME; MQ | - |
| `CDRD` | `CODATE01` | `app-vsam-mq` | - | MQ | - |
| `CA00` | `COADM01C` | `core` | `COADM1A` | - | `CDEMO-TO-PROGRAM` |
| `CAUP` | `COACTUPC` | `core` | `CCARD-NEXT-MAP`, `LIT-THISMAP` | VSAM: LIT-ACCTFILENAME, LIT-CARDXREFNAME-ACCT-PATH, LIT-CUSTFILENAME | `CDEMO-TO-PROGRAM` |
| `CAVW` | `COACTVWC` | `core` | `CCARD-NEXT-MAP`, `LIT-THISMAP` | VSAM: LIT-ACCTFILENAME, LIT-CARDXREFNAME-ACCT-PATH, LIT-CUSTFILENAME | `CDEMO-TO-PROGRAM` |
| `CB00` | `COBIL00C` | `core` | `COBIL0A` | VSAM: WS-ACCTDAT-FILE, WS-CXACAIX-FILE, WS-TRANSACT-FILE | `CDEMO-TO-PROGRAM` |
| `CC00` | `COSGN00C` | `core` | `COSGN0A` | VSAM: WS-USRSEC-FILE | `COADM01C`, `COMEN01C` |
| `CCDL` | `COCRDSLC` | `core` | `CCARD-NEXT-MAP`, `LIT-THISMAP` | VSAM: LIT-CARDFILENAME, LIT-CARDFILENAME-ACCT-PATH | `CDEMO-TO-PROGRAM` |
| `CCLI` | `COCRDLIC` | `core` | `LIT-THISMAP` | VSAM: LIT-CARD-FILE | `CCARD-NEXT-PROG`, `LIT-MENUPGM` |
| `CCUP` | `COCRDUPC` | `core` | `CCARD-NEXT-MAP`, `LIT-THISMAP` | VSAM: LIT-CARDFILENAME | `CDEMO-TO-PROGRAM` |
| `CDV1` | `COCRDSEC` | `core` | - | Definido no CSD (sem `.cbl` no repo) | - |
| `CM00` | `COMEN01C` | `core` | `COMEN1A` | - | `CDEMO-TO-PROGRAM` |
| `CR00` | `CORPT00C` | `core` | `CORPT0A` | TDQ: JOBS | `CDEMO-TO-PROGRAM` |
| `CT00` | `COTRN00C` | `core` | `COTRN0A` | VSAM: WS-TRANSACT-FILE | `CDEMO-TO-PROGRAM` |
| `CT01` | `COTRN01C` | `core` | `COTRN1A` | VSAM: WS-TRANSACT-FILE | `CDEMO-TO-PROGRAM` |
| `CT02` | `COTRN02C` | `core` | `COTRN2A` | VSAM: WS-CCXREF-FILE, WS-CXACAIX-FILE, WS-TRANSACT-FILE | `CDEMO-TO-PROGRAM` |
| `CU00` | `COUSR00C` | `core` | `COUSR0A` | VSAM: WS-USRSEC-FILE | `CDEMO-TO-PROGRAM` |
| `CU01` | `COUSR01C` | `core` | `COUSR1A` | VSAM: WS-USRSEC-FILE | `CDEMO-TO-PROGRAM` |
| `CU02` | `COUSR02C` | `core` | `COUSR2A` | VSAM: WS-USRSEC-FILE | `CDEMO-TO-PROGRAM` |
| `CU03` | `COUSR03C` | `core` | `COUSR3A` | VSAM: WS-USRSEC-FILE | `CDEMO-TO-PROGRAM` |

## 2. Fluxo de Navegação Online (CICS `XCTL`)

```mermaid
flowchart TD
    CC00[CC00 / COSGN00C<br/>Sign-on USRSEC] -->|Regular User| CM00[CM00 / COMEN01C<br/>Main Menu]
    CC00 -->|Admin User| CA00[CA00 / COADM01C<br/>Admin Menu]
    CM00 --> CAVW[CAVW / COACTVWC<br/>Account View]
    CM00 --> CAUP[CAUP / COACTUPC<br/>Account Update]
    CM00 --> CCLI[CCLI / COCRDLIC<br/>Card List]
    CCLI --> CCDL[CCDL / COCRDSLC<br/>Card Detail]
    CCLI --> CCUP[CCUP / COCRDUPC<br/>Card Update]
    CM00 --> CT00[CT00 / COTRN00C<br/>Transaction List]
    CT00 --> CT01[CT01 / COTRN01C<br/>Transaction View]
    CM00 --> CT02[CT02 / COTRN02C<br/>Transaction Add]
    CM00 --> CR00[CR00 / CORPT00C<br/>Report Submit via TDQ JOBS]
    CM00 --> CB00[CB00 / COBIL00C<br/>Bill Payment]
    CM00 --> CPVS[CPVS / COPAUS0C<br/>Pending Auth Summary - IMS]
    CPVS --> CPVD[CPVD / COPAUS1C<br/>Pending Auth Detail - IMS]
    CPVD -->|LINK| COPAUS2C[COPAUS2C<br/>Fraud Insert - DB2]
    CA00 --> CU00[CU00 / COUSR00C<br/>User List]
    CA00 --> CU01[CU01 / COUSR01C<br/>User Add]
    CA00 --> CU02[CU02 / COUSR02C<br/>User Update]
    CA00 --> CU03[CU03 / COUSR03C<br/>User Delete]
    CA00 --> CTLI[CTLI / COTRTLIC<br/>Tran Type List - DB2]
    CA00 --> CTTU[CTTU / COTRTUPC<br/>Tran Type Add/Edit - DB2]
```

## 3. Catálogo de Telas BMS (21 Mapas 3270)

| Mapset | Módulo | Mapas (`DFHMDI`) | Campos Nomeados | Editáveis (`UNPROT`) | Principais Campos de Entrada |
|---|---|---|---:|---:|---|
| `COPAU00` | `app-authorization-ims-db2-mq` | `COPAU0A` (24x80) | 62 | 6 | `ACCTID`, `SEL0001`, `SEL0002`, `SEL0003`, `SEL0004`, `SEL0005` |
| `COPAU01` | `app-authorization-ims-db2-mq` | `COPAU1A` (24x80) | 27 | 0 | - |
| `COTRTLI` | `app-transaction-type-db2` | `CTRTLIA` (24x80) | 40 | 9 | `TRTYPE`, `TRDESC`, `TRTYPD1`, `TRTYPD2`, `TRTYPD3`, `TRTYPD4`, `TRTYPD5`, `TRTYPD6` (+1) |
| `COTRTUP` | `app-transaction-type-db2` | `CTRTUPA` (24x80) | 15 | 2 | `TRTYPCD`, `TRTYDSC` |
| `COACTUP` | `core` | `CACTUPA` (24x80) | 54 | 43 | `ACCTSID`, `ACSTTUS`, `OPNYEAR`, `OPNMON`, `OPNDAY`, `ACRDLIM`, `EXPYEAR`, `EXPMON` (+35) |
| `COACTVW` | `core` | `CACTVWA` (24x80) | 37 | 1 | `ACCTSID` |
| `COADM01` | `core` | `COADM1A` (24x80) | 20 | 1 | `OPTION` |
| `COBIL00` | `core` | `COBIL0A` (24x80) | 10 | 2 | `ACTIDIN`, `CONFIRM` |
| `COCRDLI` | `core` | `CCRDLIA` (24x80) | 45 | 2 | `ACCTSID`, `CARDSID` |
| `COCRDSL` | `core` | `CCRDSLA` (24x80) | 15 | 2 | `ACCTSID`, `CARDSID` |
| `COCRDUP` | `core` | `CCRDUPA` (24x80) | 17 | 5 | `CARDSID`, `CRDNAME`, `CRDSTCD`, `EXPMON`, `EXPYEAR` |
| `COMEN01` | `core` | `COMEN1A` (24x80) | 20 | 1 | `OPTION` |
| `CORPT00` | `core` | `CORPT0A` (24x80) | 17 | 10 | `MONTHLY`, `YEARLY`, `CUSTOM`, `SDTMM`, `SDTDD`, `SDTYYYY`, `EDTMM`, `EDTDD` (+2) |
| `COSGN00` | `core` | `COSGN0A` (24x80) | 11 | 2 | `USERID`, `PASSWD` |
| `COTRN00` | `core` | `COTRN0A` (24x80) | 59 | 11 | `TRNIDIN`, `SEL0001`, `SEL0002`, `SEL0003`, `SEL0004`, `SEL0005`, `SEL0006`, `SEL0007` (+3) |
| `COTRN01` | `core` | `COTRN1A` (24x80) | 21 | 1 | `TRNIDIN` |
| `COTRN02` | `core` | `COTRN2A` (24x80) | 21 | 14 | `ACTIDIN`, `CARDNIN`, `TTYPCD`, `TCATCD`, `TRNSRC`, `TDESC`, `TRNAMT`, `TORIGDT` (+6) |
| `COUSR00` | `core` | `COUSR0A` (24x80) | 59 | 11 | `USRIDIN`, `SEL0001`, `SEL0002`, `SEL0003`, `SEL0004`, `SEL0005`, `SEL0006`, `SEL0007` (+3) |
| `COUSR01` | `core` | `COUSR1A` (24x80) | 12 | 5 | `FNAME`, `LNAME`, `USERID`, `PASSWD`, `USRTYPE` |
| `COUSR02` | `core` | `COUSR2A` (24x80) | 12 | 5 | `USRIDIN`, `FNAME`, `LNAME`, `PASSWD`, `USRTYPE` |
| `COUSR03` | `core` | `COUSR3A` (24x80) | 11 | 1 | `USRIDIN` |

## 4. Segurança e Controle de Acesso (Legado)
- **Autenticação de aplicação:** `COSGN00C` valida `SEC-USR-ID` e `SEC-USR-PWD` diretamente contra o arquivo VSAM `USRSEC` (senha em texto claro no dataset de demonstração — **crítico**: substituir por Amazon Cognito / OAuth2 + OIDC na AWS).
- **Perfis:** `SEC-USR-TYPE = 'A'` (Admin -> `COADM01C`) vs `'U'` (Regular -> `COMEN01C`).
- **RACF:** Scripts de referência em `samples/jcl/RACFCMDS.jcl` controlam acesso a datasets e transações CICS.
