#!/usr/bin/env python3
"""Gera a documentação HTML offline do CardDemo usando o inventário do repositório."""

import json
import re
from collections import defaultdict
from pathlib import Path
from shutil import copyfile
from xml.etree import ElementTree

from export_backlog import CSV_NAME, load_backlog, write_csv
from extract_carddemo import REPO_ROOT, SRC_ROOT, strip_cobol_lines


DOCS = REPO_ROOT / "docs"
SITE = DOCS / "site"
TEMPLATES = Path(__file__).with_name("site")
DATA_PREFIX = "AWS.M2.CARDDEMO."

PURPOSES = {
    "CBACT01C": "Lê contas e gera saídas sequenciais, incluindo leiautes com array e registros de tamanho variável.",
    "CBACT02C": "Percorre e exibe os registros de cartões.",
    "CBACT03C": "Percorre e exibe os vínculos de cartões com contas.",
    "CBACT04C": "Aplica taxas dos grupos de divulgação ao saldo por categoria e registra juros.",
    "CBCUS01C": "Percorre e exibe os registros de clientes.",
    "CBEXPORT": "Exporta registros das entidades de origem em um leiaute discriminado por tipo (CVEXPORT).",
    "CBIMPORT": "Lê o arquivo exportado e distribui registros por tipo para os arquivos de importação.",
    "CBSTM03A": "Gera extratos por conta em texto e HTML a partir de transações, vínculos, contas e clientes.",
    "CBSTM03B": "Fecha, abre ou lê arquivos de extrato conforme a operação solicitada por CBSTM03A.",
    "CBTRN01C": "Lê transações diárias e consulta o vínculo do cartão e sua conta.",
    "CBTRN02C": "Valida transações diárias, posta as aceitas e atualiza saldos; separa as rejeitadas.",
    "CBTRN03C": "Filtra transações pelo período e produz relatório com totais por página, conta e geral.",
    "COACTUPC": "Valida e atualiza dados de conta e cliente; verifica mudanças concorrentes antes de gravar.",
    "COACTVWC": "Consulta detalhes da conta, do cliente e do vínculo pelo identificador da conta.",
    "COADM01C": "Interpreta a opção do operador e encaminha ao programa do menu administrativo.",
    "COBIL00C": "Após confirmação, paga o saldo integral da conta e grava a transação de pagamento.",
    "COBSWAIT": "Delega a espera batch à rotina Assembler MVSWAIT.",
    "COCRDLIC": "Lista cartões com navegação paginada e permite selecionar detalhe ou alteração.",
    "COCRDSLC": "Mostra dados de um cartão e seu vínculo com a conta.",
    "COCRDUPC": "Valida e atualiza dados do cartão com checagem de concorrência.",
    "COMEN01C": "Interpreta a opção de menu do usuário e encaminha ao programa selecionado.",
    "CORPT00C": "Valida o período e submete o JCL de relatório ao leitor interno pela fila transiente JOBS.",
    "COSGN00C": "Valida usuário e senha em USRSEC e encaminha ao menu conforme o perfil.",
    "COTRN00C": "Lista transações com paginação para frente e para trás e seleção do detalhe.",
    "COTRN01C": "Consulta e exibe uma transação pelo identificador.",
    "COTRN02C": "Valida conta/cartão e campos de entrada antes de incluir uma transação.",
    "COUSR00C": "Lista usuários com paginação e seleção de registro.",
    "COUSR01C": "Valida os dados de cadastro e inclui um usuário em USRSEC.",
    "COUSR02C": "Localiza e altera o registro de usuário em USRSEC.",
    "COUSR03C": "Localiza o usuário pelo identificador e exclui o registro mediante confirmação.",
    "CSUTLDTC": "Valida a data recebida no formato informado e retorna o resultado ao chamador.",
    "COBTUPDT": "Processa um arquivo de manutenção e aplica inclusão, atualização ou exclusão no catálogo DB2.",
    "COTRTLIC": "Pagina tipos de transação com cursores DB2 e permite manutenção no catálogo.",
    "COTRTUPC": "Valida código e descrição e inclui ou altera um tipo de transação no DB2.",
    "COACCT01": "Recebe ACCT com o número da conta por MQ, consulta ACCTDAT e responde pela fila.",
    "CODATE01": "Recebe DATE por MQ, obtém a data do sistema CICS e responde pela fila.",
    "CBPAUP0C": "Expurga autorizações expiradas da hierarquia IMS e registra checkpoints.",
    "COPAUA0C": "Consome pedidos MQ, consulta VSAM, avalia a autorização, registra o resultado no IMS e responde por MQ.",
    "COPAUS0C": "Busca autorizações pendentes por conta e apresenta resumo paginado.",
    "COPAUS1C": "Exibe o detalhe no IMS; aciona a atualização de fraude no DB2 com controle transacional.",
    "COPAUS2C": "Executa a manutenção da informação de fraude no DB2 a partir dos dados do chamador CICS.",
    "DBUNLDGS": "Descarrega os segmentos raiz e filho da base IMS para arquivos GSAM.",
    "PAUDBLOD": "Lê arquivos de segmentos raiz e filho para carregar a base IMS.",
    "PAUDBUNL": "Percorre a hierarquia IMS e exporta segmentos raiz e filho para arquivos.",
}

JOB_TARGETS = {
    "POSTTRAN": ("posting-batch", "Validação, postagem contábil e rejeições no Aurora/S3."),
    "INTCALC": ("interest-batch", "Cálculo de juros com precisão decimal no Aurora."),
    "CREASTMT TXT2PDF1": ("statement-batch", "Extração SQL e geração de extratos com PDFBox para S3."),
    "TRANREPT": ("report-batch", "Consulta ordenada, totais e relatório publicado no S3."),
    "CBPAUP0J": ("auth-purge-batch", "Expurgo idempotente de autorizações no Aurora."),
    "CBEXPORT CBIMPORT LOADPADB UNLDGSAM UNLDPADB MNTTRDB2": (
        "export-import-batch", "Carga, extração ou manutenção em Spring Batch, Aurora e S3."),
    "READACCT READCARD READCUST READXREF": (
        "Spring Batch / consultas SQL", "Leitura do domínio no Aurora; preserve saídas de validação necessárias."),
    "ACCTFILE CARDFILE CUSTFILE DEFCUST DISCGRP TCATBALF TRANCATG TRANFILE TRANTYPE XREFFILE DBPAUTP0 CREADB2": (
        "Flyway + carga Spring Batch", "Definições relacionais no Aurora e cargas a partir de objetos no S3."),
    "COMBTRAN PRTCATBL": ("Spring Batch / SQL", "Combine, ordene ou consolide registros com consultas e arquivos versionados."),
    "DALYREJS DEFGDGB DEFGDGD REPTFILE TRANBKP REPROC": (
        "Spring Batch / SDK do S3", "Substitua GDG, cópia e retenção por chaves de execução e objetos versionados."),
    "CLOSEFIL OPENFIL": ("Sem contêiner dedicado", "Retirar após convergência no Aurora; MVCC dispensa o fechamento de VSAM."),
    "TRANEXTR": ("Sem contêiner dedicado", "Retirar a sincronização DB2 → VSAM quando todos os consumidores usarem o Aurora."),
    "CBADMCDJ": ("IaC / ECS", "Definições CICS dão lugar a rotas, implantação de serviços e configuração gerenciada."),
    "DUSRSECJ": ("Carga de identidade", "Provisionamento Cognito por importação controlada; não reutilizar senha em claro."),
    "ESDSRRDS": ("Sem contêiner dedicado", "Validar se o utilitário demonstrativo precisa ser mantido; modelar o acesso no Aurora se necessário."),
    "FTPJCLS": ("AWS Transfer Family / S3", "Transferência gerenciada ou entrega versionada por objeto."),
    "INTRDRJ1 INTRDRJ2": ("EventBridge → Step Functions", "Eventos substituem a submissão dinâmica ao leitor interno."),
    "TRANIDX": ("Flyway", "Definição de índices PostgreSQL para o padrão de acesso equivalente."),
    "WAITSTEP": ("Step Functions Wait", "Espera orquestrada; não ocupa um contêiner."),
}

DATA_TARGETS = {
    "ACCTDATA": "accounts", "CARDDATA": "cards", "CARDXREF": "card_account_xref",
    "CUSTDATA": "customers", "TRANSACT": "transactions", "TCATBALF": "tran_cat_balances",
    "DISCGRP": "disclosure_groups", "TRANTYPE": "transaction_types",
    "TRANCATG": "transaction_categories", "TRXFL": "transactions",
}


def catalog(name):
    return json.loads((DOCS / "catalog" / f"{name}.json").read_text(encoding="utf-8"))


def source(path):
    return (SRC_ROOT / path).read_text(encoding="utf-8", errors="replace").splitlines()


def markdown_rows(doc, prefix):
    for line in doc.splitlines():
        if line.startswith(prefix):
            yield [part.strip().replace("**", "").replace("`", "") for part in line.strip("|").split("|")]


def cobol_evidence(lines, program, copy_records):
    code = [(n, part.strip()) for n, _, part, comment in strip_cobol_lines(lines) if not comment and part.strip()]
    sections, rules, accesses = [], [], []
    paragraphs = set(program["paragraphs"])
    division = None
    for n, part in code:
        words = part.upper().split()
        if len(words) >= 2 and (words[1] in ("DIVISION.", "SECTION.") or
                                words[1] == "DIVISION" and words[0] == "PROCEDURE"):
            if words[1].startswith("DIVISION"):
                division = words[0]
            sections.append([n, " ".join(words[:2]).rstrip("."), division])
        if words[0].rstrip(".") in paragraphs and words[0].endswith("."):
            rules.append([n, words[0].rstrip(".")])

    text = "\n".join(part.upper() for _, part in code)
    literals = dict(re.findall(r"\b\d{2}\s+([\w-]+)\s+PIC\s+X(?:\(\d+\))?\s+VALUE\s+['\"]([\w-]+) *['\"]", text))
    fd = {item["select"]: item["assign_to"] for item in program["files"]}
    current = None
    records = {}
    for _, part in code:
        found = re.match(r"(FD|SD|01|COPY)\s+([\w-]+)", part, re.I)
        if found:
            kind, name = found.groups()
            if kind.upper() in ("FD", "SD"):
                current = fd.get(name.upper())
            elif current:
                names = copy_records.get(name.upper(), []) if kind.upper() == "COPY" else [name.upper()]
                records.update((record, current) for record in names)
        elif re.match(r"(?:[A-Z-]+ (?:SECTION|DIVISION)\.|SELECT\b)", part, re.I):
            current = None

    for found in re.finditer(r"\bEXEC\s+(CICS|SQL|DLI)\s+(.*?)\s*END-EXEC\b", text, re.S):
        domain, command = found.groups()
        words = command.split()
        if not words:
            continue
        op = words[0]
        n = code[text.count("\n", 0, found.start())][0]
        if domain == "CICS":
            for kind, token in re.findall(r"\b(FILE|DATASET|MAP|QUEUE|COMMAREA)\s*\(\s*['\"]?([\w-]+)", command):
                value = literals.get(token, token)
                if kind in ("FILE", "DATASET"):
                    direction = "Saída" if op in ("WRITE", "REWRITE", "DELETE") else "Entrada" if op in ("READ", "READNEXT", "READPREV", "STARTBR") else "Controle"
                    accesses.append([n, direction, f"CICS {op}", value, "arquivo"])
                elif kind == "MAP":
                    accesses.append([n, "Entrada" if op == "RECEIVE" else "Saída", f"CICS {op}", value, "mapa"])
                elif kind == "QUEUE":
                    accesses.append([n, "Saída" if op.startswith("WRITE") else "Entrada" if op.startswith("READ") else "Controle", f"CICS {op}", value, "fila"])
                elif kind == "COMMAREA":
                    directions = ("Saída", "Entrada") if op == "LINK" else ("Saída",) if op in ("RETURN", "XCTL") else ("Controle",)
                    for direction in directions:
                        accesses.append([n, direction, f"CICS {op}", value, "COMMAREA"])
            if op == "SEND" and words[1:2] == ["TEXT"]:
                accesses.append([n, "Saída", "CICS SEND TEXT", "Terminal 3270", "terminal"])
        elif domain == "SQL" and op in ("SELECT", "FETCH", "DECLARE", "INSERT", "UPDATE", "DELETE"):
            tables = re.findall(r"\b(?:FROM|INTO|UPDATE)\s+([\w]+\.[\w]+)", command)
            for table in tables or (["SQL / cursor"] if op == "FETCH" else []):
                accesses.append([n, "Entrada" if op in ("SELECT", "DECLARE", "FETCH") else "Saída", f"SQL {op}", table, "DB2"])
        elif domain == "DLI":
            for segment in program["ims"]["segments"]:
                if re.search(rf"\b{re.escape(segment)}\b", command):
                    direction = "Entrada" if op in ("GU", "GN", "GNP") else "Saída" if op in ("ISRT", "REPL", "DLET") else "Controle"
                    accesses.append([n, direction, f"DLI {op}", segment, "IMS"])

    for index, (n, part) in enumerate(code):
        upper = part.upper()
        match = re.match(r"(READ|START|WRITE|REWRITE|DELETE)\s+([\w-]+)", upper)
        if match:
            op, name = match.groups()
            dd = fd.get(name) or records.get(name)
            if dd:
                accesses.append([n, "Entrada" if op in ("READ", "START") else "Saída", f"COBOL {op}", dd, "DD"])
        mq = re.search(r"\bCALL\s+['\"](MQGET|MQPUT1?)['\"]", upper)
        if mq:
            op = mq.group(1)
            accesses.append([n, "Entrada" if op == "MQGET" else "Saída", op, "IBM MQ", "fila"])
        if program["type"].startswith("BATCH") and re.match(r"DISPLAY\b", upper):
            accesses.append([n, "Saída", "COBOL DISPLAY", "Log do job", "log"])
        if re.search(r"\bCALL\s+['\"]CBLTDLI['\"]", upper):
            operands = " ".join(part.upper() for _, part in code[index:index + 4])
            ims = re.search(r"\bUSING\s+FUNC-(GN|GNP|GU|ISRT)\s+([\w-]+)", operands)
            if ims:
                op, pcb = ims.groups()
                accesses.append([n, "Saída" if op == "ISRT" else "Entrada", f"CBLTDLI {op}", pcb, "IMS"])
    for arg in program["procedure_using"]:
        accesses.append([None, "Interface", "PROCEDURE USING", arg, "parâmetro"])
    if re.search(r"\b01\s+DFHCOMMAREA\b", text):
        accesses.append([next(n for n, part in code if re.match(r"01\s+DFHCOMMAREA\b", part, re.I)),
                         "Entrada", "LINKAGE", "DFHCOMMAREA", "COMMAREA"])
    return sections, rules, sorted(accesses, key=lambda row: row[0] or 0)


def dataset_target(name):
    leaf = name.removeprefix(DATA_PREFIX)
    stem = leaf.split(".")[0]
    if leaf == "CARDDATA.VSAM.AIX.PATH":
        return "Aurora: índice idx_cards_acct_id"
    if leaf == "CARDXREF.VSAM.AIX.PATH":
        return "Aurora: índice idx_xref_acct_id"
    if stem == "USRSEC":
        return "Cognito: usuários/grupos; carga controlada sem levar senhas em claro"
    if stem in DATA_TARGETS and ".VSAM." in leaf:
        return "Aurora: " + DATA_TARGETS[stem]
    if leaf.startswith("IMSDATA."):
        return "Aurora: pending_auth_summary / pending_auth_detail e índices"
    if leaf.startswith("PAUTDB."):
        return "S3: carga/descarga; dados relacionais no Aurora"
    if "LOADLIB" in leaf or re.search(r"(?:DB[DR]LIB|PSBLIB|PROCLIB|SDSN|SDFHLOAD|\.LOAD\b|\.EXEC\b)", leaf):
        return "Sem migração direta: imagem no ECR ou configuração da implantação"
    if "&" in leaf or re.search(r"\b(?:CNTL|JCL|DFHCSD)\b", leaf):
        return "Resolver símbolos no ambiente; substituir controle JCL/CSD por IaC ou configuração do job"
    if name.startswith(DATA_PREFIX) or "FTP.TEST" in leaf:
        return "S3: artefato de batch/carga; validar formato e retenção com o consumidor"
    return "A confirmar: nome local ou externo; validar alocação, conteúdo e consumidor"


def proc_overrides(lines):
    overrides = []
    header = re.compile(r"^//([A-Z0-9@#$]+(?:\.[A-Z0-9@#$]+)+)\s+DD\b(.*)", re.I)
    for i, line in enumerate(lines):
        found = header.match(line)
        if not found:
            continue
        parts = [found[2].strip()]
        for continuation in lines[i + 1:]:
            if continuation.startswith("//*"):
                continue
            if not parts[-1].endswith(",") or not re.match(r"^//\s+", continuation):
                break
            parts.append(continuation[2:].strip())
        statement = " ".join(parts).upper()
        dsn = re.search(r"\bDSN\s*=\s*([^\s,]+)", statement)
        disp = re.search(r"\bDISP\s*=\s*(\([^)]*\)|[^\s,]+)", statement)
        overrides.append({"dd": found[1].upper(), "dsn": dsn[1] if dsn else None, "disp": disp[1] if disp else None})
    return overrides


def build():
    docs = {p.name[:2]: p for p in sorted(DOCS.glob("0*.md"))}
    blueprint = docs["08"].read_text(encoding="utf-8")
    online = docs["05"].read_text(encoding="utf-8")
    model = docs["04"].read_text(encoding="utf-8")
    vsam_layouts = {r[1]: r[3:5] for r in markdown_rows(model, "| `") if len(r) == 6 and r[1].startswith(DATA_PREFIX)}
    job_targets = {name: value for names, value in JOB_TARGETS.items() for name in names.split()}
    program_targets = {}
    for line in blueprint.splitlines():
        if not line.startswith(("| **`", "| *(Descontinuados)")):
            continue
        cells = line.split("|")
        for name in re.findall(r"`([\w-]+)`", cells[3]):
            program_targets[name] = [cells[1].strip(" *`"), cells[2].strip(), cells[5].strip().replace("**", "").replace("`", "")]
    program_targets["COBSWAIT"] = ["Step Functions Wait", "Utilitários mainframe", "Sem contêiner dedicado"]
    program_targets["CSUTLDTC"] = ["java.time", "Utilitários mainframe", "Biblioteca no contêiner chamador"]

    entities, edges = {}, set()

    def add(kind, name, file, **fields):
        key = f"{kind}/{file if kind in ('jcl', 'proc', 'copybook') else name}"
        entities[key] = {"kind": kind, "name": name, "source": file, **fields}
        return key

    def edge(origin, target, label):
        if origin != target:
            edges.add((origin, target, label))

    resources = catalog("csd_resources")
    datasets, aliases = {}, {}
    for entry in resources:
        for item in entry["resources"].get("FILE", []):
            name = item["dsname"]
            layout, key = vsam_layouts.get(name, ["", ""])
            path = entry["file"]
            n = line_of(source(path), rf"DEFINE\s+FILE\({re.escape(item['name'])}\)")
            datasets[name] = add("dataset", name, path, alias=item["name"], line=n,
                                 layout=layout, record_key=key, uses=[], target=dataset_target(name))
            aliases[item["name"]] = datasets[name]
    copies = defaultdict(list)
    for item in catalog("copybooks"):
        name, path = item["name"], item["file"]
        declarations = [(n, re.match(r"\s*(\d\d)\s+([\w-]+)", code, re.I))
                        for n, _, code, comment in strip_cobol_lines(source(path)) if not comment]
        lines = defaultdict(list)
        for n, match in declarations:
            if match:
                lines[match[2].upper()].append(n)
        for field in item["fields"]:
            found = lines[field["name"]]
            field["line"] = found.pop(0) if found else None
        copies[name].append(add("copybook", name, path, definition=item))
    maps = {}
    for item in catalog("bms_maps"):
        path = item["file"]
        lines = source(path)
        for screen in item["maps"]:
            screen["line"] = line_of(lines, rf"^\s*{re.escape(screen['name'])}\s+DFHMDI\b")
        key = add("bms", item["mapset"], path, definition=item)
        for screen in item["maps"]:
            maps[screen["name"]] = key
        maps[item["mapset"]] = key
        for copy in copies[item["mapset"]]:
            edge(key, copy, "Leiaute simbólico")
    programs = {}
    for item in catalog("programs"):
        name, path = item["program_id"], item["file"]
        copy_refs = []
        copy_records = defaultdict(list)
        for copy in item["copybooks"]:
            candidates = copies[copy]
            local = [k for k in candidates if entities[k]["definition"]["module"] == item["module"]]
            core = [k for k in candidates if entities[k]["definition"]["module"] == "core"]
            for key in local or core:
                copy_refs.append(key)
                copy_records[copy].extend(entities[key]["definition"]["top_01_fields"])
        sections, paragraphs, accesses = cobol_evidence(source(path), item, copy_records)
        programs[name] = add("programa", name, path, definition=item, target=program_targets[name],
                             purpose=PURPOSES[name], sections=sections, paragraphs=paragraphs, accesses=accesses)
        for key in copy_refs:
            edge(programs[name], key, "COPY")
        for copy in item["copybooks"]:
            if copy in maps:
                edge(programs[name], maps[copy], "Mapa próprio (COPY)")
        for _, _, command, value, kind in accesses:
            if kind == "arquivo" and value in aliases:
                edge(programs[name], aliases[value], command)
            if kind == "mapa" and value in maps:
                edge(programs[name], maps[value], command)
    for item in catalog("assembler"):
        name = Path(item["file"]).stem
        programs[name] = add("assembler", name, item["file"], definition=item, target=program_targets[name],
                             purpose="Rotina de espera do batch." if name == "MVSWAIT" else "Rotina de formatação de datas.")
    for call in catalog("call_graph"):
        if call["from"] in programs and call["to"] in programs:
            edge(programs[call["from"]], programs[call["to"]], call["mechanism"])
    screen_docs = {r[0]: r[3] for r in markdown_rows(online, "| `") if len(r) == 6 and len(r[0]) == 4}
    for entry in resources:
        for item in entry["resources"].get("TRANSACTION", []):
            name, program, path = item["name"], item["program"], entry["file"]
            trn = add("transacao", name, path, program=programs.get(program), program_name=program,
                      module=entry["module"], map_ref=None if screen_docs[name] == "-" else screen_docs[name],
                      line=line_of(source(path), rf"DEFINE\s+TRANSACTION\({re.escape(name)}\)"))
            if program in programs:
                edge(trn, programs[program], "Programa no CSD")

    jobs, procs = {}, {}
    for kind, collection, lookup in (("jcl", "jcl_jobs", jobs), ("proc", "jcl_procs", procs)):
        for item in catalog(collection):
            name, path = item["job_name"], item["file"]
            lines = source(path)
            key = add(kind, name, path, definition=item, target=list(job_targets[name]))
            lookup[name] = key
            exec_lines = [n for n, line in enumerate(lines, 1) if re.match(r"^//[A-Z0-9@#$]*\s+EXEC\s+", line, re.I)]
            steps = item["steps"]
            if len(steps) != len(exec_lines):
                raise ValueError(f"{path}: {len(steps)} cataloged steps but {len(exec_lines)} EXEC statements")
            ends = exec_lines[1:] + [len(lines) + 1]
            for step, start, end in zip(steps, exec_lines, ends):
                step.pop("sysin_preview", None)
                step["line"] = start
                if step["proc"]:
                    step["dds"].extend(proc_overrides(lines[start:end - 1]))
                for dd in step["dds"]:
                    dsn = dd["dsn"]
                    if dsn:
                        dd["dataset"] = datasets.get(dsn) or add("dataset", dsn, path, uses=[], target=dataset_target(dsn))
                        datasets[dsn] = dd["dataset"]
                        entities[dd["dataset"]]["uses"].append([key, step["step"], dd["dd"], dd["disp"]])
                        edge(key, dd["dataset"], f"DD {dd['dd']}")
                if step["pgm"] in programs:
                    edge(key, programs[step["pgm"]], "EXEC PGM")
                for n in range(start - 1, end - 1):
                    line = lines[n].upper()
                    found = re.search(r"\b(?:PARM\s*=\s*'\s*(?:DLI|BMP),|RUN\s+PROGRAM\()([\w-]+)", line)
                    if found and found[1] in programs:
                        step["invokes"] = [programs[found[1]], n + 1]
                        edge(key, programs[found[1]], "Programa via utilitário")
            for dsn in item["datasets"]:
                if dsn not in datasets:
                    datasets[dsn] = add("dataset", dsn, path, uses=[], target=dataset_target(dsn))
                if not any(use[0] == key for use in entities[datasets[dsn]]["uses"]):
                    entities[datasets[dsn]]["uses"].append([key, None, None, None])
                    edge(key, datasets[dsn], "DSN no JCL")
    report_program = programs["CORPT00C"]
    report_path = entities[report_program]["source"]
    report_source = source(report_path)
    report_line = line_of(report_source, r'"//[\w#$@]+\s+JOB\b')
    report_proc_line = line_of(report_source, r'"//[\w#$@]+\s+EXEC\s+PROC=')
    report_name = re.search(r"//([\w#$@]+)\s+JOB", report_source[report_line - 1])[1]
    report_proc_name = re.search(r"PROC=([\w#$@]+)", report_source[report_proc_line - 1])[1]
    report_submission = {"name": report_name, "source": report_path, "line": report_line, "proc": procs[report_proc_name]}
    edge(report_program, procs[report_proc_name], f"Submete {report_name} via TDQ JOBS")
    for key in [*jobs.values(), *procs.values()]:
        for step in entities[key]["definition"]["steps"]:
            if step["proc"] in procs:
                edge(key, procs[step["proc"]], "EXEC PROC")
            program_key = step["invokes"][0] if "invokes" in step else programs.get(step["pgm"])
            accesses = entities[program_key].get("accesses", []) if program_key else []
            for dd in step["dds"]:
                directions = sorted({direction for _, direction, _, name, kind in accesses
                                     if kind == "DD" and name == dd["dd"]})
                if directions:
                    dd["directions"] = directions
                    if "dataset" in dd:
                        edge(program_key, dd["dataset"], f"{' / '.join(directions)} · DD {dd['dd']}")
    for key in datasets.values():
        for copy in copies[entities[key].get("layout", "")]:
            edge(key, copy, "Leiaute de registro")

    for item in catalog("db2_ddl"):
        for table in item["tables"]:
            name = table["table"]
            key = add("db2", name, item["file"], definition=table, target=(
                "Aurora: " + {"AUTHFRDS": "auth_frauds", "TRANSACTION_TYPE": "transaction_types",
                              "TRANSACTION_TYPE_CATEGORY": "transaction_categories"}[name.split(".")[-1]]))
            for program, pk in programs.items():
                if name in entities[pk]["definition"].get("sql", {}).get("tables", []):
                    edge(pk, key, "Acesso SQL")
    for item in catalog("ims_defs"):
        add("ims", item["name"], item["file"], definition=item,
            target="Aurora: hierarquia pending_auth_summary / pending_auth_detail; configuração PSB substituída pelo acesso da aplicação")

    script = (SRC_ROOT.parent / "scripts/run_full_batch.sh").read_text(encoding="utf-8")
    scheduler = source("scheduler/CardDemo.ca7")
    triggers = []
    parent = None
    triggered = False
    for line in scheduler:
        owner = re.match(r"\s*1LJOB,JOB=(\w+),", line)
        trigger = re.match(r"\s+JOB=(\w+) SCHID=(\d+)", line)
        if owner:
            parent = owner[1]
            triggered = False
        elif line.lstrip().startswith("---"):
            triggered = "TRIGGERED JOBS" in line
        elif trigger and triggered:
            triggers.append([parent, trigger[1], trigger[2]])

    controlm = {}
    produces, consumes = defaultdict(list), defaultdict(list)
    for folder in ElementTree.parse(SRC_ROOT / "scheduler/CardDemo.controlm").iter():
        if folder.tag not in ("FOLDER", "SMART_FOLDER"):
            continue
        folder_name = folder.get("FOLDER_NAME") or folder.get("JOBNAME")
        controlm[folder_name] = []
        for job in folder.findall("JOB"):
            name = job.get("MEMNAME") or job.get("JOBNAME")
            for condition in job.findall("OUTCOND"):
                if condition.get("SIGN") == "+":
                    produces[condition.get("NAME"), condition.get("ODATE")].append(name)
            for condition in job.findall("INCOND"):
                consumes[condition.get("NAME"), condition.get("ODATE")].append((folder_name, name))
    for condition, origins in produces.items():
        for folder_name, dest in consumes[condition]:
            controlm[folder_name].extend([origin, dest] for origin in origins)

    tree = {}
    for path in sorted(SRC_ROOT.parent.rglob("*")):
        if path.is_file():
            parent = tree
            for part in path.relative_to(SRC_ROOT.parent).parts[:-1]:
                parent = parent.setdefault(part, {})
            parent[path.name] = None

    return {
        "summary": catalog("summary"), "entities": entities, "edges": [list(edge) for edge in sorted(edges)],
        "docs": {i: p.name for i, p in docs.items()}, "tree": tree,
        "waves": list(markdown_rows(blueprint, "| **Onda ")),
        "backlog": load_backlog(),
        "batch_script": [jobs[name.upper()] for name in re.findall(r"^put jcl/(\w+)\.jcl", script, re.M | re.I)],
        "ca7": triggers, "controlm": controlm, "report_submission": report_submission,
    }


def line_of(lines, pattern):
    return next((n for n, line in enumerate(lines, 1) if re.search(pattern, line, re.I)), None)


def main():
    SITE.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "style.css", "site.js", "graph.js"):
        copyfile(TEMPLATES / name, SITE / name)
    def compact(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))

    content = build()
    write_csv(content["backlog"], SITE / CSV_NAME)
    records = ",\n".join(f"{compact(k)}:{compact(v)}" for k, v in content.pop("entities").items())
    fields = ",\n".join(f"{compact(k)}:{compact(v)}" for k, v in content.items())
    (SITE / "data.js").write_text(
        f'window.CARDDEMO = {{\n"entities":{{\n{records}\n}},\n{fields}\n}};\n', encoding="utf-8"
    )
    print(f"Documentação gerada: {SITE / 'index.html'}")


if __name__ == "__main__":
    main()
