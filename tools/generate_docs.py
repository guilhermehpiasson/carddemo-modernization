#!/usr/bin/env python3
"""
Generates deterministic reverse-engineering Markdown documentation (docs/02..06)
from the extracted JSON catalogs in docs/catalog/.
"""

import json
import collections
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CAT_DIR = REPO_ROOT / "docs" / "catalog"
DOCS_DIR = REPO_ROOT / "docs"

summary = json.loads((CAT_DIR / "summary.json").read_text())
programs = json.loads((CAT_DIR / "programs.json").read_text())
copybooks = json.loads((CAT_DIR / "copybooks.json").read_text())
bms_maps = json.loads((CAT_DIR / "bms_maps.json").read_text())
jcl_jobs = json.loads((CAT_DIR / "jcl_jobs.json").read_text())
jcl_procs = json.loads((CAT_DIR / "jcl_procs.json").read_text())
csds = json.loads((CAT_DIR / "csd_resources.json").read_text())
ddls = json.loads((CAT_DIR / "db2_ddl.json").read_text())
ims_defs = json.loads((CAT_DIR / "ims_defs.json").read_text())
asms = json.loads((CAT_DIR / "assembler.json").read_text())
call_graph = json.loads((CAT_DIR / "call_graph.json").read_text())


def gen_doc_02():
    lines = [
        "# 02 — Catálogo de Símbolos, Instruções e Operações",
        "",
        "Este documento consolida todos os **símbolos** (programas, parágrafos, estruturas de dados, copybooks, mapas, transações), **instruções COBOL** e **operações de middleware** (`EXEC CICS`, `EXEC SQL`, `EXEC DLI`/`CBLTDLI`, `IBM MQ`, `CALL`) extraídos de forma determinística dos 44 programas COBOL do AWS CardDemo (Core + 3 módulos opcionais).",
        "",
        "## 1. Resumo Quantitativo de Símbolos",
        "",
        "| Categoria de Símbolo | Quantidade | Observação |",
        "|---|---:|---|",
        f"| Programas COBOL (`PROGRAM-ID`) | {summary['counts']['cobol_programs']} | {summary['counts']['total_cobol_lines']:,} linhas totais ({summary['counts']['total_cobol_code_lines']:,} linhas de código) |",
        f"| Parágrafos (`PROCEDURE DIVISION`) | {summary['counts']['total_paragraphs']} | Unidades de fluxo e `PERFORM` |",
        f"| Estruturas de dados nível `01` (em programas) | {sum(p['metrics']['data_01_count'] for p in programs)} | Working-Storage, File e Linkage Section |",
        f"| Condições nível `88` (em programas) | {sum(p['metrics']['cond_88_count'] for p in programs)} | Flags e domínios booleanos/enumerados |",
        f"| Cláusulas `REDEFINES` (em programas) | {sum(p['metrics']['redefines_count'] for p in programs)} | Sobreposição de memória / unions |",
        f"| Cláusulas `OCCURS` (em programas) | {sum(p['metrics']['occurs_count'] for p in programs)} | Arrays fixos e variáveis (`DEPENDING ON`) |",
        f"| Copybooks (`.cpy`) | {summary['counts']['copybooks']} | Layouts de registro, COMMAREA e mapas BMS |",
        f"| Mapas de Tela BMS (`.bms`) | {summary['counts']['bms_maps']} | Telas 3270 (24×80) |",
        f"| Jobs JCL / PROCs | {summary['counts']['jcl_jobs']} / {summary['counts']['jcl_procs']} | Malha batch, utilitários e carga |",
        f"| Rotinas Assembler (`.asm`) | {summary['counts']['assembler_files']} | `MVSWAIT` e `COBDATFT` |",
        "",
        "## 2. Frequência Global de Instruções (Verbos COBOL)",
        "",
        "Contagem exata na `PROCEDURE DIVISION` (excluindo comentários, literais e blocos `EXEC ... END-EXEC`), com equivalência alvo em Java:",
        "",
        "| Instrução COBOL | Ocorrências | Impacto / Mapeamento para Java |",
        "|---|---:|---|",
    ]
    verb_notes = {
        "MOVE": "Atribuição de campos, conversões implícitas de formato e padding de strings/números",
        "PERFORM": "Chamada de métodos privados e loops (`PERFORM UNTIL`, `PERFORM VARYING`)",
        "IF": "Condicionais (`if/else`); atenção a condições nível 88 e comparações alfanuméricas",
        "SET": "Atribuição de flags booleanas (`88-level`), índices de tabela e ponteiros",
        "DISPLAY": "Logging estruturado (SLF4J/Logback) ou saída stdout de jobs batch",
        "EXIT": "Retorno de método / fim de bloco (`return`)",
        "CONTINUE": "No-op explícito em ramos condicionais",
        "EVALUATE": "`switch` moderno (Java 21 pattern matching / switch expressions)",
        "GO TO": "**Ponto de atenção**: refatorar para controle estruturado (métodos/early return)",
        "STRING": "Concatenação com `StringBuilder` / `String.format`",
        "WRITE": "Escrita em repositório/banco ou `ItemWriter` (Spring Batch) / S3",
        "ADD": "Aritmética decimal (`BigDecimal.add` para valores monetários)",
        "INITIALIZE": "Construtores/DTOs Java com valores padrão",
        "COMPUTE": "Expressões aritméticas com `BigDecimal` e `RoundingMode` explícito",
        "CALL": "Injeção de dependência / chamada a serviço ou biblioteca Java",
        "OPEN": "Abertura de cursor/stream/repositório gerenciado pelo Spring",
        "CLOSE": "Fechamento gerenciado por `try-with-resources` / Spring Batch",
        "READ": "Leitura em repositório JPA/JDBC ou `ItemReader` (Spring Batch)",
        "GOBACK": "Retorno ao chamador (`return`)",
        "SUBTRACT": "Aritmética decimal (`BigDecimal.subtract`)",
        "INSPECT": "Regex / `String.replace` / contagem de caracteres",
        "ACCEPT": "Leitura de data/hora do sistema (`Clock` / `LocalDateTime`) ou `SYSIN`",
        "ALTER": "**Crítico (fluxo auto-modificável em `CBSTM03A`)**: converter em máquina de estados / Strategy",
        "REWRITE": "`UPDATE` transacional em banco relacional",
        "ENTRY": "Ponto de entrada alternativo (IMS `DLITCBL` / sub-rotinas) -> método dedicado",
        "STOP RUN": "Encerramento do processo batch (`ExitCode`)",
        "UNSTRING": "`String.split` / parser dedicado",
        "SEARCH": "Busca em `List`/`Map` ou consulta indexada",
    }
    for v, cnt in summary["global_cobol_verbs"].items():
        lines.append(f"| `{v}` | {cnt:,} | {verb_notes.get(v, 'Operação padrão')} |")

    lines += [
        "",
        "## 3. Operações de Middleware Extraídas",
        "",
        "### 3.1 Operações `EXEC CICS`",
        "",
        "| Operação CICS | Ocorrências | Equivalente Alvo (Java / AWS) |",
        "|---|---:|---|",
    ]
    cics_map = {
        "XCTL PROGRAM": "Roteamento / navegação entre controllers ou rotas SPA (sem retorno)",
        "SEND MAP": "Resposta JSON da API REST renderizada pelo frontend React/Angular",
        "RETURN TRANSID": "Stateless REST + estado de sessão/navegação no cliente ou Redis",
        "RECEIVE MAP": "Request payload JSON (DTO validado via Bean Validation)",
        "READ DATASET": "`SELECT` por chave primária (Aurora PostgreSQL / DynamoDB)",
        "READ FILE": "`SELECT` por chave primária / índice alternativo",
        "SYNCPOINT": "`@Transactional` commit (Spring Transaction Management)",
        "SYNCPOINT ROLLBACK": "Rollback transacional (`@Transactional` / Saga compensatória)",
        "RETURN": "Retorno HTTP / fim de execução do handler",
        "HANDLE ABEND": "`@ControllerAdvice` / handler global de exceções",
        "SEND TEXT": "Resposta de erro/mensagem de texto ou HTTP status + body",
        "STARTBR DATASET": "Início de paginação (`Pageable` / keyset pagination `WHERE id >= ?`)",
        "READNEXT DATASET": "Próxima página (`ORDER BY id ASC LIMIT N`)",
        "READPREV DATASET": "Página anterior (`ORDER BY id DESC LIMIT N`)",
        "ENDBR DATASET": "Fechamento automático de cursor/paginação",
        "ENDBR FILE": "Fechamento automático de cursor/paginação",
        "REWRITE FILE": "`UPDATE` com controle de concorrência otimista (`@Version`)",
        "REWRITE DATASET": "`UPDATE` com controle de concorrência otimista (`@Version`)",
        "WRITE DATASET": "`INSERT` em tabela relacional",
        "DELETE DATASET": "`DELETE` em tabela relacional",
        "WRITEQ TD": "**Trigger de batch (`QUEUE('JOBS')` -> `INTRDR`)**: publicar evento no SQS/EventBridge para disparar AWS Batch / Step Functions",
        "RETRIEVE": "Consumo de mensagem disparada assincronamente (SQS/MQ listener)",
        "ASKTIME": "`Instant.now(clock)`",
        "FORMATTIME": "`DateTimeFormatter`",
        "ABEND": "Exceção de negócio/sistema + alerta CloudWatch",
        "LINK PROGRAM": "Chamada síncrona a serviço/módulo interno (ou cliente REST/gRPC)",
        "ASSIGN": "Contexto de execução / metadata da requisição",
        "INQUIRE PROGRAM": "Feature flag / descoberta de serviço",
    }
    for op, cnt in summary["global_cics_operations"].items():
        lines.append(f"| `{op}` | {cnt} | {cics_map.get(op, 'Substituir por componente Spring/AWS')} |")

    lines += [
        "",
        "### 3.2 Operações `EXEC SQL` (DB2)",
        "",
        "| Operação SQL | Ocorrências | Observação |",
        "|---|---:|---|",
    ]
    for op, cnt in summary["global_sql_operations"].items():
        lines.append(f"| `{op}` | {cnt} | Módulos `app-transaction-type-db2` e `app-authorization-ims-db2-mq` |")

    lines += [
        "",
        "### 3.3 Operações IMS (`EXEC DLI` e `CALL 'CBLTDLI'`)",
        "",
        "| Operação DLI | Ocorrências | Significado IMS | Equivalente Relacional (PostgreSQL) |",
        "|---|---:|---|---|",
    ]
    dli_desc = {
        "SCHD": ("Schedule PSB", "Abertura de sessão/conexão transacional"),
        "TERM": ("Terminate PSB", "Encerramento/commit da unidade de trabalho"),
        "GU": ("Get Unique", "`SELECT ... WHERE pk = ?`"),
        "GN": ("Get Next", "`SELECT ... ORDER BY pk LIMIT 1` (cursor)"),
        "GNP": ("Get Next within Parent", "`SELECT ... FROM child WHERE parent_id = ?`"),
        "ISRT": ("Insert segment", "`INSERT INTO ...`"),
        "REPL": ("Replace segment", "`UPDATE ... WHERE pk = ?`"),
        "DLET": ("Delete segment", "`DELETE FROM ... WHERE pk = ?` (cascata nos filhos)"),
        "CHKP": ("Checkpoint", "Commit de chunk no Spring Batch"),
    }
    for op, cnt in summary["global_ims_dli_operations"].items():
        desc, eq = dli_desc.get(op, ("Operação IMS", "Operação JPA/JDBC"))
        lines.append(f"| `{op}` | {cnt} | {desc} | {eq} |")

    lines += [
        "",
        "### 3.4 Operações IBM MQ (`CALL 'MQ*'`) ",
        "",
        "| Chamada MQ | Ocorrências | Equivalente AWS |",
        "|---|---:|---|",
    ]
    mq_map = {
        "MQOPEN": "Conexão/criação de producer ou consumer (Amazon MQ / SQS)",
        "MQCLOSE": "Fechamento gerenciado pelo Spring JMS / AWS SDK",
        "MQPUT": "Envio de mensagem (`JmsTemplate.convertAndSend` / `SqsClient.sendMessage`)",
        "MQPUT1": "Envio one-shot (`SqsClient.sendMessage`)",
        "MQGET": "Consumo (`@JmsListener` / `@SqsListener`)",
    }
    for op, cnt in summary["global_mq_operations"].items():
        lines.append(f"| `{op}` | {cnt} | {mq_map.get(op, 'Messaging Spring/AWS')} |")

    # Critical legacy patterns section
    lines += [
        "",
        "## 4. Padrões Legados Críticos para Modernização",
        "",
        "### 4.1 Programas com `ALTER` (fluxo auto-modificável) e alto uso de `GO TO`",
        "",
        "| Programa | Módulo | `ALTER` | `GO TO` | Linhas | Risco na Migração |",
        "|---|---|---:|---:|---:|---|",
    ]
    for p in sorted(programs, key=lambda x: (-x["cobol_verbs"].get("ALTER", 0), -x["cobol_verbs"].get("GO TO", 0))):
        alt = p["cobol_verbs"].get("ALTER", 0)
        gt = p["cobol_verbs"].get("GO TO", 0)
        if alt > 0 or gt > 0:
            risk = "ALTO — exige redesenho estrutural (state machine)" if alt > 0 else ("MÉDIO — refatorar fluxo em métodos" if gt >= 15 else "BAIXO — early returns")
            lines.append(f"| `{p['program_id']}` | `{p['module']}` | {alt} | {gt} | {p['metrics']['total_lines']} | {risk} |")

    lines += [
        "",
        "### 4.2 Grafo de Chamadas Inter-Programas (`XCTL`, `LINK`, `CALL`)",
        "",
        "| Origem | Destino | Mecanismo |",
        "|---|---|---|",
    ]
    for edge in sorted(call_graph, key=lambda e: (e["from"], e["mechanism"], e["to"])):
        lines.append(f"| `{edge['from']}` | `{edge['to']}` | `{edge['mechanism']}` |")

    (DOCS_DIR / "02-simbolos-instrucoes-operacoes.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def gen_doc_03():
    lines = [
        "# 03 — Catálogo Completo de Programas COBOL (44 Programas)",
        "",
        "Ficha técnica determinística de cada programa COBOL do CardDemo (Core + 3 módulos opcionais), incluindo tipo de execução, métricas, copybooks, arquivos/tabelas/segmentos manipulados, operações de middleware e parágrafos principais.",
        "",
        "## Visão Consolidada",
        "",
        "| Programa | Módulo | Tipo | Linhas | Parágrafos | Copybooks | CICS | SQL | IMS | MQ |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for p in sorted(programs, key=lambda x: (x["module"], x["type"], x["program_id"])):
        m = p["metrics"]
        ims_tot = p["ims"]["dli_count"] + p["ims"]["cbltdli_calls"]
        lines.append(
            f"| [`{p['program_id']}`](#{p['program_id'].lower()}) | `{p['module']}` | `{p['type']}` | {m['total_lines']} | {m['paragraphs_count']} | {len(p['copybooks'])} | {p['cics']['count']} | {p['sql']['count']} | {ims_tot} | {p['mq']['total_calls']} |"
        )

    lines += ["", "---", "", "## Fichas Individuais por Programa", ""]
    for p in sorted(programs, key=lambda x: (x["module"], x["program_id"])):
        m = p["metrics"]
        lines += [
            f"### {p['program_id']}",
            "",
            f"- **Arquivo:** `{p['file']}` | **Módulo:** `{p['module']}` | **Tipo:** `{p['type']}`",
            f"- **Métricas:** {m['total_lines']} linhas ({m['code_lines']} código, {m['comment_lines']} comentários), {m['paragraphs_count']} parágrafos, {m['data_01_count']} estruturas `01`, {m['cond_88_count']} condições `88`, `REDEFINES`: {m['redefines_count']}, `OCCURS`: {m['occurs_count']}, usos numéricos: `{m['comp_usages']}`",
            f"- **Copybooks ({len(p['copybooks'])}):** " + (", ".join(f"`{c}`" for c in p["copybooks"]) if p["copybooks"] else "Nenhum"),
        ]
        if p["files"]:
            fdesc = "; ".join(
                f"`{f['select']}` -> DD `{f['assign_to']}` ({f['organization']}/{f['access_mode']}"
                + (f", key `{f['record_key']}`" if f["record_key"] else "")
                + ")"
                for f in p["files"]
            )
            lines.append(f"- **Arquivos COBOL (`FILE-CONTROL`):** {fdesc}")
        if p["cics"]["count"]:
            c = p["cics"]
            lines.append(f"- **Operações CICS ({c['count']}):** `{c['summary']}`")
            if c["files"]:
                lines.append(f"  - Arquivos CICS: {', '.join(f'`{x}`' for x in c['files'])}")
            if c["maps"]:
                lines.append(f"  - Mapas BMS: {', '.join(f'`{x}`' for x in c['maps'])}")
            if c["xctl_targets"] or c["link_targets"]:
                lines.append(f"  - Navegação: XCTL={c['xctl_targets']}, LINK={c['link_targets']}, TRANSID={c['transids']}")
            if c["queues"]:
                lines.append(f"  - Filas CICS (TDQ/TSQ): {', '.join(f'`{x}`' for x in c['queues'])}")
        if p["sql"]["count"]:
            s = p["sql"]
            lines.append(f"- **Operações DB2 SQL ({s['count']}):** `{s['summary']}` | Tabelas: {s['tables']} | Includes: {s['includes']}")
        if p["ims"]["dli_count"] or p["ims"]["cbltdli_calls"]:
            im = p["ims"]
            lines.append(f"- **Operações IMS:** `EXEC DLI`={im['dli_count']} (`{im['summary']}`), `CBLTDLI`={im['cbltdli_calls']}, Segmentos={im['segments']}")
        if p["mq"]["total_calls"]:
            lines.append(f"- **Operações IBM MQ ({p['mq']['total_calls']}):** `{p['mq']['calls']}`")
        if p["calls"]:
            uniq_calls = sorted({f"{c['target']} ({c['type']})" for c in p["calls"]})
            lines.append(f"- **Chamadas `CALL`:** {', '.join(f'`{x}`' for x in uniq_calls)}")
        top_verbs = sorted(p["cobol_verbs"].items(), key=lambda kv: -kv[1])[:8]
        if top_verbs:
            lines.append("- **Principais instruções COBOL:** " + ", ".join(f"`{k}` ({v})" for k, v in top_verbs))
        if p["paragraphs"]:
            plist = ", ".join(f"`{x}`" for x in p["paragraphs"][:20])
            suffix = f" ... (+{len(p['paragraphs'])-20})" if len(p["paragraphs"]) > 20 else ""
            lines.append(f"- **Parágrafos ({len(p['paragraphs'])}):** {plist}{suffix}")
        lines.append("")

    (DOCS_DIR / "03-catalogo-programas-cobol.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def gen_doc_04():
    data_cbs = [c for c in copybooks if c["category"] != "BMS_MAP_COPYBOOK"]
    bms_cbs = [c for c in copybooks if c["category"] == "BMS_MAP_COPYBOOK"]

    lines = [
        "# 04 — Modelo de Dados, Copybooks, VSAM, DB2 e IMS",
        "",
        "Mapeamento completo das estruturas de dados do CardDemo: **8 datasets VSAM KSDS/AIX**, **62 copybooks** (41 de dados/controle + 21 gerados de mapas BMS), **6 DDLs DB2** e **8 definições IMS (4 DBDs + 4 PSBs)**.",
        "",
        "## 1. Datasets VSAM (Core CICS/Batch)",
        "",
        "Extraídos de `app/csd/CARDDEMO.CSD` e dos copybooks de registro:",
        "",
        "| CICS File | DSNAME (Mainframe) | Tipo VSAM | Copybook Principal | Chave Primária / AIX | Operações CSD |",
        "|---|---|---|---|---|---|",
        "| `ACCTDAT` | `AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS` | KSDS | `CVACT01Y` | `ACCT-ID` (PIC 9(11)) | ADD, BROWSE, DELETE, READ, UPDATE |",
        "| `CARDDAT` | `AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS` | KSDS | `CVACT02Y` | `CARD-NUM` (PIC X(16)) | ADD, BROWSE, DELETE, READ, UPDATE |",
        "| `CARDAIX` | `AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX.PATH` | AIX Path sobre `CARDDAT` | `CVACT02Y` | `CARD-ACCT-ID` (PIC 9(11)) | ADD, BROWSE, DELETE, READ, UPDATE |",
        "| `CCXREF` | `AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS` | KSDS | `CVACT03Y` | `XREF-CARD-NUM` (PIC X(16)) | ADD, BROWSE, DELETE, READ, UPDATE |",
        "| `CXACAIX` | `AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH` | AIX Path sobre `CCXREF` | `CVACT03Y` | `XREF-ACCT-ID` (PIC 9(11)) | ADD, BROWSE, DELETE, READ, UPDATE |",
        "| `CUSTDAT` | `AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS` | KSDS | `CVCUS01Y` | `CUST-ID` (PIC 9(09)) | ADD, BROWSE, DELETE, READ, UPDATE |",
        "| `TRANSACT` | `AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS` | KSDS | `CVTRA05Y` | `TRAN-ID` (PIC X(16)) | ADD, BROWSE, DELETE, READ, UPDATE |",
        "| `USRSEC` | `AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS` | KSDS | `CSUSR01Y` | `SEC-USR-ID` (PIC X(08)) | ADD, BROWSE, DELETE, READ, UPDATE |",
        "",
        "Datasets adicionais usados exclusivamente em Batch (VSAM KSDS / Sequenciais / GDG):",
        "- `TRANTYPE` (`CVTRA03Y`) — Tipos de transação (`TRAN-TYPE`, PIC X(02))",
        "- `TRANCATG` (`CVTRA04Y`) — Categorias de transação (`TRAN-TYPE` + `TRAN-CAT-CD`)",
        "- `TCATBALF` (`CVTRA01Y`) — Saldo por conta × tipo × categoria (`TRANCAT-ACCT-ID` + `TRANCAT-TYPE-CD` + `TRANCAT-CD`)",
        "- `DISCGRP` (`CVTRA02Y`) — Grupos de taxa de juros (`DIS-ACCT-GROUP-ID` + `DIS-TRAN-TYPE-CD` + `DIS-TRAN-CAT-CD`)",
        "- `DALYTRAN` / `DALYREJS` (`CVTRA06Y`) — Transações diárias de entrada e rejeitadas (GDG)",
        "- `EXPORT` (`CVEXPORT`) — Registro multi-entidade com `REDEFINES` para exportação/importação (`CBEXPORT`/`CBIMPORT`)",
        "",
        "## 2. Diagrama Entidade-Relacionamento Lógico (Legado -> Relacional)",
        "",
        "```mermaid",
        "erDiagram",
        "    CUSTOMER ||--o{ CARD_XREF : \"CUST_ID\"",
        "    ACCOUNT ||--o{ CARD_XREF : \"ACCT_ID\"",
        "    CARD ||--|| CARD_XREF : \"CARD_NUM\"",
        "    ACCOUNT ||--o{ CARD : \"CARD_ACCT_ID (CARDAIX)\"",
        "    CARD ||--o{ TRANSACTION : \"TRAN_CARD_NUM\"",
        "    TRANSACTION_TYPE ||--o{ TRANSACTION_CATEGORY : \"TR_TYPE\"",
        "    ACCOUNT ||--o{ TRAN_CAT_BALANCE : \"ACCT_ID\"",
        "    DISCLOSURE_GROUP ||--o{ ACCOUNT : \"ACCT_GROUP_ID\"",
        "    ACCOUNT ||--o| IMS_PENDING_AUTH_SUMMARY : \"PA_ACCT_ID (IMS HIDAM)\"",
        "    IMS_PENDING_AUTH_SUMMARY ||--o{ IMS_PENDING_AUTH_DETAIL : \"CHILD SEGMENT\"",
        "    CARD ||--o{ DB2_AUTH_FRAUD : \"CARD_NUM (DB2 AUTHFRDS)\"",
        "```",
        "",
        "## 3. Catálogo de Copybooks de Dados e Controle (41 Copybooks)",
        "",
        "| Copybook | Módulo | Estruturas `01` | Campos | `88` | `REDEFINES` | `OCCURS` | `COMP`/`COMP-3` | Usado por Programas |",
        "|---|---|---|---:|---:|---:|---:|---|---|",
    ]
    for c in sorted(data_cbs, key=lambda x: (x["module"], x["name"])):
        top01 = ", ".join(f"`{x}`" for x in c["top_01_fields"][:3]) or "-"
        used = ", ".join(f"`{u}`" for u in c["used_by_programs"][:6])
        if len(c["used_by_programs"]) > 6:
            used += f" (+{len(c['used_by_programs'])-6})"
        lines.append(
            f"| `{c['name']}` | `{c['module']}` | {top01} | {c['fields_count']} | {c['cond_88_count']} | {len(c['redefines'])} | {len(c['occurs'])} | `{c['comp_usages'] or '{}'}` | {used or 'Não referenciado diretamente'} |"
        )

    lines += [
        "",
        "### Copybooks de Mapas BMS (`cpy-bms/`, 21 arquivos)",
        "",
        "Gerados automaticamente a partir dos arquivos `.bms` (`DFHMSD`/`DFHMDI`/`DFHMDF`): " + ", ".join(f"`{c['name']}`" for c in sorted(bms_cbs, key=lambda x: x["name"])) + ".",
        "",
        "## 4. Tabelas DB2 (Módulos Opcionais)",
        "",
    ]
    for d in sorted(ddls, key=lambda x: (x["module"], x["file"])):
        lines.append(f"### `{d['file']}` (`{d['module']}`)")
        if d["tables"]:
            for t in d["tables"]:
                lines.append(f"- **Tabela:** `{t['table']}`")
                for col in t["columns_raw"][:25]:
                    lines.append(f"  - `{col}`")
        if d["indexes"]:
            for ix in d["indexes"]:
                uniq = "UNIQUE " if ix["unique"] else ""
                lines.append(f"- **Índice:** `{uniq}{ix['index']}` ON `{ix['table']}`")
        lines.append("")

    lines += [
        "## 5. Bases Hierárquicas IMS (DBD e PSB — Módulo de Autorizações)",
        "",
    ]
    for im in sorted(ims_defs, key=lambda x: (x["kind"], x["name"])):
        if im["kind"] == "DBD":
            lines.append(f"### DBD `{im['name']}` (`{im['file']}`) — Access: `{im['access']}`")
            for seg in im["segments"]:
                lines.append(f"- Segmento `{seg['name']}` (Parent: `{seg['parent']}`, Bytes: {seg['bytes']})")
            for fld in im["fields"]:
                lines.append(f"  - Campo-chave `{fld['name']}` (Seq: `{fld['seq']}`, Start: {fld['start']}, Bytes: {fld['bytes']})")
            lines.append("")
        else:
            lines.append(f"### PSB `{im['name']}` (`{im['file']}`)")
            for pcb in im["pcbs"]:
                lines.append(f"- PCB Type=`{pcb['type']}`, DBD=`{pcb['dbd']}`, PROCOPT=`{pcb['procopt']}`")
            if im["sensegs"]:
                lines.append("- SENSEGs: " + ", ".join(f"`{s['name']}` (parent `{s['parent']}`)" for s in im["sensegs"]))
            lines.append("")

    (DOCS_DIR / "04-modelo-dados-e-copybooks.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def gen_doc_05():
    # Collect all CSD transactions
    txs = []
    for c in csds:
        for t in c["resources"].get("TRANSACTION", []):
            txs.append({"module": c["module"], "transid": t["name"], "program": t.get("program", "-"), "group": t.get("group", "-")})

    prog_by_id = {p["program_id"]: p for p in programs}

    lines = [
        "# 05 — Sistema Online CICS, Transações e Mapas BMS",
        "",
        "O subsistema online do CardDemo opera sob **CICS** com arquitetura **pseudo-conversacional** (`SEND MAP` -> `RETURN TRANSID(...) COMMAREA(...)` -> `RECEIVE MAP`), mantendo o estado de navegação no copybook `COCOM01Y` (`CARDDEMO-COMMAREA`).",
        "",
        "## 1. Inventário de Transações CICS (25 Transações)",
        "",
        "| TRANSID | Programa COBOL | Módulo | Mapas BMS | Arquivos/DB/MQ | Alvos `XCTL`/`LINK` |",
        "|---|---|---|---|---|---|",
    ]
    for t in sorted(txs, key=lambda x: (x["module"], x["transid"])):
        p = prog_by_id.get(t["program"])
        if p:
            maps = ", ".join(f"`{m}`" for m in p["cics"]["maps"]) or "-"
            res = []
            if p["cics"]["files"]:
                res.append("VSAM: " + ", ".join(p["cics"]["files"]))
            if p["sql"]["tables"]:
                res.append("DB2: " + ", ".join(p["sql"]["tables"]))
            if p["ims"]["segments"]:
                res.append("IMS: " + ", ".join(p["ims"]["segments"]))
            if p["mq"]["total_calls"]:
                res.append("MQ")
            if p["cics"]["queues"]:
                res.append("TDQ: " + ", ".join(p["cics"]["queues"]))
            nav = ", ".join(f"`{x}`" for x in (p["cics"]["xctl_targets"] + p["cics"]["link_targets"])) or "-"
            lines.append(f"| `{t['transid']}` | `{t['program']}` | `{t['module']}` | {maps} | {'; '.join(res) or '-'} | {nav} |")
        else:
            lines.append(f"| `{t['transid']}` | `{t['program']}` | `{t['module']}` | - | Definido no CSD (sem `.cbl` no repo) | - |")

    lines += [
        "",
        "## 2. Fluxo de Navegação Online (CICS `XCTL`)",
        "",
        "```mermaid",
        "flowchart TD",
        "    CC00[CC00 / COSGN00C<br/>Sign-on USRSEC] -->|Regular User| CM00[CM00 / COMEN01C<br/>Main Menu]",
        "    CC00 -->|Admin User| CA00[CA00 / COADM01C<br/>Admin Menu]",
        "    CM00 --> CAVW[CAVW / COACTVWC<br/>Account View]",
        "    CM00 --> CAUP[CAUP / COACTUPC<br/>Account Update]",
        "    CM00 --> CCLI[CCLI / COCRDLIC<br/>Card List]",
        "    CCLI --> CCDL[CCDL / COCRDSLC<br/>Card Detail]",
        "    CCLI --> CCUP[CCUP / COCRDUPC<br/>Card Update]",
        "    CM00 --> CT00[CT00 / COTRN00C<br/>Transaction List]",
        "    CT00 --> CT01[CT01 / COTRN01C<br/>Transaction View]",
        "    CM00 --> CT02[CT02 / COTRN02C<br/>Transaction Add]",
        "    CM00 --> CR00[CR00 / CORPT00C<br/>Report Submit via TDQ JOBS]",
        "    CM00 --> CB00[CB00 / COBIL00C<br/>Bill Payment]",
        "    CM00 --> CPVS[CPVS / COPAUS0C<br/>Pending Auth Summary - IMS]",
        "    CPVS --> CPVD[CPVD / COPAUS1C<br/>Pending Auth Detail - IMS]",
        "    CPVD -->|LINK| COPAUS2C[COPAUS2C<br/>Fraud Insert - DB2]",
        "    CA00 --> CU00[CU00 / COUSR00C<br/>User List]",
        "    CA00 --> CU01[CU01 / COUSR01C<br/>User Add]",
        "    CA00 --> CU02[CU02 / COUSR02C<br/>User Update]",
        "    CA00 --> CU03[CU03 / COUSR03C<br/>User Delete]",
        "    CA00 --> CTLI[CTLI / COTRTLIC<br/>Tran Type List - DB2]",
        "    CA00 --> CTTU[CTTU / COTRTUPC<br/>Tran Type Add/Edit - DB2]",
        "```",
        "",
        "## 3. Catálogo de Telas BMS (21 Mapas 3270)",
        "",
        "| Mapset | Módulo | Mapas (`DFHMDI`) | Campos Nomeados | Editáveis (`UNPROT`) | Principais Campos de Entrada |",
        "|---|---|---|---:|---:|---|",
    ]
    for b in sorted(bms_maps, key=lambda x: (x["module"], x["mapset"])):
        mlist = ", ".join(f"`{m['name']}` ({m['size']})" for m in b["maps"])
        eflds = ", ".join(f"`{f}`" for f in b["editable_fields"][:8])
        if len(b["editable_fields"]) > 8:
            eflds += f" (+{len(b['editable_fields'])-8})"
        lines.append(f"| `{b['mapset']}` | `{b['module']}` | {mlist} | {b['named_fields_count']} | {b['editable_fields_count']} | {eflds or '-'} |")

    lines += [
        "",
        "## 4. Segurança e Controle de Acesso (Legado)",
        "- **Autenticação de aplicação:** `COSGN00C` valida `SEC-USR-ID` e `SEC-USR-PWD` diretamente contra o arquivo VSAM `USRSEC` (senha em texto claro no dataset de demonstração — **crítico**: substituir por Amazon Cognito / OAuth2 + OIDC na AWS).",
        "- **Perfis:** `SEC-USR-TYPE = 'A'` (Admin -> `COADM01C`) vs `'U'` (Regular -> `COMEN01C`).",
        "- **RACF:** Scripts de referência em `samples/jcl/RACFCMDS.jcl` controlam acesso a datasets e transações CICS.",
    ]

    (DOCS_DIR / "05-sistema-online-cics-e-bms.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def gen_doc_06():
    lines = [
        "# 06 — Sistema Batch (JCL, PROCs, Assembler, Utilitários e Schedulers)",
        "",
        "Mapeamento completo dos **46 JCLs**, **2 PROCs** (`REPROC`, `TRANREPT`), **2 rotinas Assembler** (`MVSWAIT`, `COBDATFT`) e definições de agendamento **CA-7** (`CardDemo.ca7`) e **Control-M** (`CardDemo.controlm`).",
        "",
        "## 1. Rotinas Assembler",
        "",
        "| Rotina | Arquivo | Macros / SVCs | Função | Equivalente Java/AWS |",
        "|---|---|---|---|---|",
        "| `MVSWAIT` | `app/asm/MVSWAIT.asm` | `ASMWAIT` (`STIMER`) | Pausa execução batch em centésimos de segundo (chamada por `COBSWAIT` / `WAITSTEP.jcl`) | `Thread.sleep` / Step Functions `Wait` state |",
        "| `COBDATFT` | `app/asm/COBDATFT.asm` | `COCDATFT` macro | Converte datas entre `YYYYMMDD` (tipo `1`) e `YYYY-MM-DD` (tipo `2`); retorna `'INVALID INPUT'` em caso de erro | `java.time.LocalDate` + `DateTimeFormatter` |",
        "",
        "## 2. Catálogo Completo de Jobs JCL (46 Jobs)",
        "",
        "| Job | Arquivo | Módulo | Steps | Programas / Utilitários (`PGM=`) | PROCs | Datasets Principais |",
        "|---|---|---|---:|---|---|---|",
    ]
    for j in sorted(jcl_jobs, key=lambda x: (x["module"], x["job_name"], x["file"])):
        pgms = ", ".join(f"`{p}`" for p in j["programs"]) or "-"
        prcs = ", ".join(f"`{p}`" for p in j["procs"]) or "-"
        dsns = ", ".join(f"`{d}`" for d in j["datasets"][:3])
        if len(j["datasets"]) > 3:
            dsns += f" (+{len(j['datasets'])-3})"
        lines.append(f"| `{j['job_name']}` | `{j['file']}` | `{j['module']}` | {j['steps_count']} | {pgms} | {prcs} | {dsns or '-'} |")

    lines += [
        "",
        "## 3. PROCs Reutilizáveis",
        "",
    ]
    for pr in jcl_procs:
        lines.append(f"- **`{pr['job_name']}`** (`{pr['file']}`): {pr['steps_count']} steps — Programas: {', '.join(f'`{p}`' for p in pr['programs'])}")

    lines += [
        "",
        "## 4. Utilitários Mainframe Identificados e Equivalentes na AWS",
        "",
        "| Utilitário Mainframe | Uso no CardDemo | Equivalente Java / AWS |",
        "|---|---|---|",
        "| `IDCAMS` | `DELETE`, `DEFINE CLUSTER`, `DEFINE AIX`, `BLDINDEX`, `REPRO` de VSAM e GDGs | Flyway/Liquibase DDL (Aurora PostgreSQL) + AWS DMS / S3 versionado |",
        "| `SORT` (DFSORT/SyncSort) | Ordenação e combinação de transações (`COMBTRAN`, `TRANREPT`, `CREASTMT`) | `ORDER BY` SQL no Aurora ou Spring Batch `ItemReader` / AWS Glue |",
        "| `IEBGENER` / `IEFBR14` | Cópia e alocação/exclusão de datasets sequenciais | S3 Copy/Put/Delete via AWS SDK / Step Functions |",
        "| `IKJEFT01` / `DSNTEP4` / `DSNTIAUL` / `DSNUTILB` | Execução de SQL/DDL e carga/descarga DB2 | `psql` / Flyway / Spring Batch JDBC / Aurora S3 Import-Export |",
        "| `DFSRRC00` | Execução de programas batch IMS (DLI/BMP: `CBPAUP0C`, `PAUDBLOD`, `PAUDBUNL`, `DBUNLDGS`) | Spring Batch container (AWS Batch / ECS Task) sobre Aurora PostgreSQL |",
        "| `FTP` (`FTPJCL.JCL`) | Transferência de arquivos | AWS Transfer Family (SFTP) ou S3 presigned/event-driven |",
        "| `TXT2PDF` (`TXT2PDF1.JCL`) | Conversão de extrato texto para PDF | Biblioteca Java (OpenPDF / Apache PDFBox) gravando PDF no S3 |",
        "| `INTRDR` (`INTRDRJ1`/`J2`, CICS TDQ `JOBS`) | Submissão dinâmica de JCL | Amazon EventBridge / SQS disparando Step Functions / AWS Batch |",
        "| `COBSWAIT` + `MVSWAIT` | Espera sincronizada entre jobs (`WAITSTEP.jcl`) | Estado `Wait` do AWS Step Functions (zero custo de compute ocioso) |",
        "",
        "## 5. Cadeia de Orquestração Batch (CA-7 / Control-M)",
        "",
        "Baseado em `app/scheduler/CardDemo.ca7`, `app/scheduler/CardDemo.controlm` e `scripts/run_full_batch.sh`:",
        "",
        "```mermaid",
        "flowchart LR",
        "    CLOSEFIL[CLOSEFIL<br/>Fecha arquivos CICS] --> CBPAUP0J[CBPAUP0J<br/>Expurgo Auth IMS]",
        "    CBPAUP0J --> POSTTRAN[POSTTRAN / CBTRN02C<br/>Postagem Diária de Transações]",
        "    POSTTRAN --> WAITSTEP[WAITSTEP / MVSWAIT]",
        "    WAITSTEP --> INTCALC[INTCALC / CBACT04C<br/>Cálculo de Juros Mensal]",
        "    INTCALC --> CREASTMT[CREASTMT / CBSTM03A+B<br/>Geração de Extratos]",
        "    CREASTMT --> TRANBKP[TRANBKP + COMBTRAN<br/>Backup & Consolidação GDG]",
        "    TRANBKP --> TRANREPT[TRANREPT / CBTRN03C<br/>Relatório de Transações]",
        "    TRANREPT --> OPENFIL[OPENFIL<br/>Reabre arquivos CICS]",
        "```",
        "",
        "> **Nota de modernização:** No mainframe, `CLOSEFIL`/`OPENFIL` existem porque CICS e Batch disputam acesso exclusivo aos arquivos VSAM. Ao migrar para **Aurora PostgreSQL** (MVCC), essa janela de indisponibilidade online desaparece completamente.",
    ]

    (DOCS_DIR / "06-sistema-batch-jcl-e-schedulers.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    gen_doc_02()
    gen_doc_03()
    gen_doc_04()
    gen_doc_05()
    gen_doc_06()
    print("Generated docs/02..06 successfully.")


if __name__ == "__main__":
    main()
