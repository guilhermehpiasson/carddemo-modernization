#!/usr/bin/env python3
"""
Deterministic Reverse-Engineering Extractor for AWS Mainframe Modernization CardDemo.
Extracts symbols, instructions, operations, data structures, CICS/SQL/DLI/MQ calls,
BMS maps, JCL job steps/datasets, CSD resources, DB2 DDL/DCL, IMS DBD/PSB, Assembler,
and scheduler definitions across Core + all optional modules.
"""

import os
import re
import json
import collections
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_ROOT = REPO_ROOT / "legacy-carddemo" / "app"
OUT_DIR = REPO_ROOT / "docs" / "catalog"
OUT_DIR.mkdir(parents=True, exist_ok=True)

COBOL_VERBS = [
    "ACCEPT", "ADD", "ALTER", "CALL", "CANCEL", "CLOSE", "COMPUTE", "CONTINUE",
    "DELETE", "DISPLAY", "DIVIDE", "ENTRY", "EVALUATE", "EXIT", "GOBACK", "GO TO",
    "IF", "INITIALIZE", "INSPECT", "MERGE", "MOVE", "MULTIPLY", "OPEN", "PERFORM",
    "READ", "RELEASE", "RETURN", "REWRITE", "SEARCH", "SET", "SORT", "START",
    "STOP RUN", "STRING", "SUBTRACT", "UNSTRING", "WRITE"
]

CICS_VERBS = [
    "SEND", "RECEIVE", "XCTL", "LINK", "RETURN", "READ", "WRITE", "REWRITE",
    "DELETE", "STARTBR", "READNEXT", "READPREV", "ENDBR", "RESETBR", "UNLOCK",
    "SYNCPOINT", "ABEND", "ASKTIME", "FORMATTIME", "HANDLE", "IGNORE", "ASSIGN",
    "ADDRESS", "WRITEQ", "READQ", "DELETEQ", "START", "RETRIEVE", "DELAY",
    "ENQ", "DEQ", "INQUIRE", "SET", "GETMAIN", "FREEMAIN", "SPOOLOPEN", "SPOOLWRITE",
    "SPOOLCLOSE", "CONVERSE", "ISSUE", "PUSH", "POP", "LOAD", "RELEASE"
]

MQ_FUNCS = [
    "MQCONN", "MQCONNX", "MQDISC", "MQOPEN", "MQCLOSE", "MQGET", "MQPUT",
    "MQPUT1", "MQINQ", "MQSET", "MQCMIT", "MQBACK"
]


def get_module(path: Path) -> str:
    rel = path.relative_to(SRC_ROOT)
    parts = rel.parts
    if parts and parts[0].startswith("app-"):
        return parts[0]
    return "core"


def read_lines(path: Path):
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def strip_cobol_lines(raw_lines):
    """Return list of (lineno, code_7_72, is_comment) handling fixed-format COBOL."""
    result = []
    for idx, line in enumerate(raw_lines, 1):
        # Some files may have shorter lines or tabs
        expanded = line.expandtabs(4)
        if len(expanded) >= 7:
            ind = expanded[6]
            code = expanded[7:72]
        else:
            ind = " "
            code = expanded
        is_comment = ind in ("*", "/") or expanded.lstrip().startswith("*>")
        result.append((idx, ind, code, is_comment))
    return result


def parse_cobol_program(path: Path):
    raw = read_lines(path)
    lines = strip_cobol_lines(raw)
    total_lines = len(raw)
    comment_lines = sum(1 for _, _, _, c in lines if c)
    blank_lines = sum(1 for _, _, code, c in lines if not c and not code.strip())
    code_lines = total_lines - comment_lines - blank_lines

    non_comment = [(ln, code) for ln, _, code, c in lines if not c and code.strip()]
    full_code = "\n".join(code for _, code in non_comment)

    # PROGRAM-ID
    m_pid = re.search(r"PROGRAM-ID\.\s+([A-Z0-9_-]+)", full_code, re.IGNORECASE)
    program_id = m_pid.group(1).upper() if m_pid else path.stem.upper()

    # Divisions & Sections
    divisions = []
    sections = []
    paragraphs = []
    in_proc_div = False
    in_data_div = False
    in_env_div = False
    in_linkage = False
    linkage_items = []
    data_01_items = []
    data_77_items = []
    cond_88_items = []
    redefines_count = 0
    occurs_count = 0
    comp_counts = collections.Counter()

    # Track COPY statements
    copybooks = []
    for ln, code in non_comment:
        up = code.upper()
        for m in re.finditer(r"\bCOPY\s+['\"]?([A-Z0-9_-]+)['\"]?", up):
            cb = m.group(1)
            if cb not in copybooks:
                copybooks.append(cb)

        if re.search(r"\bENVIRONMENT\s+DIVISION\b", up):
            in_env_div, in_data_div, in_proc_div = True, False, False
            divisions.append("ENVIRONMENT")
        elif re.search(r"\bDATA\s+DIVISION\b", up):
            in_env_div, in_data_div, in_proc_div = False, True, False
            divisions.append("DATA")
        elif re.search(r"\bPROCEDURE\s+DIVISION\b", up):
            in_env_div, in_data_div, in_proc_div, in_linkage = False, False, True, False
            divisions.append("PROCEDURE")
        elif re.search(r"\bIDENTIFICATION\s+DIVISION\b", up):
            divisions.append("IDENTIFICATION")

        if in_data_div:
            if re.search(r"\bLINKAGE\s+SECTION\b", up):
                in_linkage = True
            elif re.search(r"\b(WORKING-STORAGE|FILE|LOCAL-STORAGE|COMMUNICATION)\s+SECTION\b", up):
                in_linkage = False

            m_01 = re.match(r"^\s*01\s+([A-Z0-9_-]+)", up)
            if m_01:
                name = m_01.group(1)
                if name != "FILLER":
                    data_01_items.append(name)
                    if in_linkage:
                        linkage_items.append(name)
            m_77 = re.match(r"^\s*77\s+([A-Z0-9_-]+)", up)
            if m_77:
                data_77_items.append(m_77.group(1))
            m_88 = re.match(r"^\s*88\s+([A-Z0-9_-]+)", up)
            if m_88:
                cond_88_items.append(m_88.group(1))
            if re.search(r"\bREDEFINES\b", up):
                redefines_count += 1
            if re.search(r"\bOCCURS\b", up):
                occurs_count += 1
            for cm in re.finditer(r"\b(COMP-3|COMP-1|COMP-2|COMP-4|COMP-5|COMPUTATIONAL-3|PACKED-DECIMAL|BINARY|COMP)\b", up):
                comp_counts[cm.group(1)] += 1

        if in_proc_div:
            m_sec = re.match(r"^\s{0,4}([A-Z0-9][A-Z0-9_-]*)\s+SECTION\.", up)
            if m_sec:
                sections.append(m_sec.group(1))
            else:
                # Area A paragraph name (cols 8-11 -> index 0-3 of code)
                m_para = re.match(r"^(\s{0,3})([A-Z0-9][A-Z0-9_-]*)\.\s*$", up)
                if m_para:
                    pname = m_para.group(2)
                    if pname not in ("EXIT", "EJECT", "SKIP1", "SKIP2", "SKIP3", "END-IF", "END-PERFORM", "END-EVALUATE", "END-EXEC", "END-READ", "END-WRITE", "END-CALL", "END-COMPUTE", "END-SEARCH"):
                        paragraphs.append({"name": pname, "line": ln})

    # PROCEDURE DIVISION USING
    m_using = re.search(r"PROCEDURE\s+DIVISION\s+USING\s+([^.]+)\.", full_code, re.IGNORECASE | re.DOTALL)
    proc_using = []
    if m_using:
        proc_using = [tok for tok in re.findall(r"[A-Z0-9_-]+", m_using.group(1).upper()) if tok not in ("BY", "REFERENCE", "VALUE", "CONTENT")]

    # FILE-CONTROL SELECTs
    files = []
    for m_sel in re.finditer(r"SELECT\s+(?:OPTIONAL\s+)?([A-Z0-9_-]+)\s+ASSIGN\s+TO\s+([A-Z0-9_'-]+)(.*?)\.", full_code, re.IGNORECASE | re.DOTALL):
        fname = m_sel.group(1).upper()
        assign = m_sel.group(2).strip("'\"").upper()
        rest = m_sel.group(3).upper()
        org = "SEQUENTIAL"
        m_org = re.search(r"ORGANIZATION\s+(?:IS\s+)?(INDEXED|RELATIVE|SEQUENTIAL|LINE\s+SEQUENTIAL)", rest)
        if m_org:
            org = m_org.group(1)
        acc = "SEQUENTIAL"
        m_acc = re.search(r"ACCESS\s+(?:MODE\s+)?(?:IS\s+)?(DYNAMIC|RANDOM|SEQUENTIAL)", rest)
        if m_acc:
            acc = m_acc.group(1)
        rkey = None
        m_rk = re.search(r"RECORD\s+KEY\s+(?:IS\s+)?([A-Z0-9_-]+)", rest)
        if m_rk:
            rkey = m_rk.group(1)
        akeys = re.findall(r"ALTERNATE\s+RECORD\s+KEY\s+(?:IS\s+)?([A-Z0-9_-]+)", rest)
        fstat = None
        m_fs = re.search(r"FILE\s+STATUS\s+(?:IS\s+)?([A-Z0-9_-]+)", rest)
        if m_fs:
            fstat = m_fs.group(1)
        files.append({
            "select": fname,
            "assign_to": assign,
            "organization": org,
            "access_mode": acc,
            "record_key": rkey,
            "alternate_keys": akeys,
            "file_status": fstat
        })

    # Procedure code only for verbs/EXEC extraction
    proc_split = re.split(r"\bPROCEDURE\s+DIVISION\b", full_code, maxsplit=1, flags=re.IGNORECASE)
    proc_code = proc_split[1] if len(proc_split) > 1 else ""
    proc_upper = proc_code.upper()

    # EXEC CICS blocks
    cics_ops = []
    cics_summary = collections.Counter()
    cics_files = set()
    cics_maps = set()
    cics_xctl = set()
    cics_link = set()
    cics_transids = set()
    cics_queues = set()
    for m_ec in re.finditer(r"EXEC\s+CICS\s+(.*?)END-EXEC", proc_upper, re.DOTALL):
        body = " ".join(m_ec.group(1).split())
        tokens = body.split()
        verb = tokens[0] if tokens else "UNKNOWN"
        # Capture two-word verbs like SEND MAP, RECEIVE MAP, READ FILE, WRITEQ TD
        sub = tokens[1].split("(")[0] if len(tokens) > 1 else ""
        op_key = f"{verb} {sub}" if sub in ("MAP", "TEXT", "FILE", "DATASET", "PROGRAM", "TRANSID", "TD", "TS", "ABEND", "CONDITION", "AID", "ROLLBACK") else verb
        cics_summary[op_key] += 1
        entry = {"verb": verb, "op": op_key, "raw": body[:200]}
        for param, target_set in [
            (r"FILE\s*\(\s*'?([A-Z0-9_-]+)'?\s*\)", cics_files),
            (r"DATASET\s*\(\s*'?([A-Z0-9_-]+)'?\s*\)", cics_files),
            (r"MAP\s*\(\s*'?([A-Z0-9_-]+)'?\s*\)", cics_maps),
            (r"TRANSID\s*\(\s*'?([A-Z0-9_-]+)'?\s*\)", cics_transids),
            (r"QUEUE\s*\(\s*'?([A-Z0-9_-]+)'?\s*\)", cics_queues),
        ]:
            for pm in re.finditer(param, body):
                target_set.add(pm.group(1))
        if verb == "XCTL":
            for pm in re.finditer(r"PROGRAM\s*\(\s*'?([A-Z0-9_-]+)'?\s*\)", body):
                cics_xctl.add(pm.group(1))
        elif verb == "LINK":
            for pm in re.finditer(r"PROGRAM\s*\(\s*'?([A-Z0-9_-]+)'?\s*\)", body):
                cics_link.add(pm.group(1))
        cics_ops.append(entry)

    # EXEC SQL blocks (search full_code for INCLUDE and DECLARE CURSOR, proc_code for runtime SQL)
    sql_ops = []
    sql_summary = collections.Counter()
    sql_tables = set()
    sql_includes = set()
    for m_es in re.finditer(r"EXEC\s+SQL\s+(.*?)END-EXEC", full_code.upper(), re.DOTALL):
        body = " ".join(m_es.group(1).split())
        tokens = body.split()
        verb = tokens[0] if tokens else "UNKNOWN"
        if verb == "INCLUDE" and len(tokens) > 1:
            sql_includes.add(tokens[1])
        sql_summary[verb] += 1
        for tm in re.finditer(r"\b(?:FROM|INTO|UPDATE|JOIN)\s+([A-Z0-9_.-]+)", body):
            tname = tm.group(1).rstrip(",();")
            if tname not in ("SQLCA", "SELECT", "WHERE", "SET", "VALUES") and not tname.startswith(":"):
                sql_tables.add(tname)
        sql_ops.append({"verb": verb, "raw": body[:240]})

    # EXEC DLI blocks & CBLTDLI calls (IMS)
    dli_ops = []
    dli_summary = collections.Counter()
    dli_segments = set()
    for m_ed in re.finditer(r"EXEC\s+DLI\s+(.*?)END-EXEC", proc_upper, re.DOTALL):
        body = " ".join(m_ed.group(1).split())
        tokens = body.split()
        verb = tokens[0] if tokens else "UNKNOWN"
        dli_summary[verb] += 1
        for sm in re.finditer(r"SEGMENT\s*\(\s*'?([A-Z0-9_-]+)'?\s*\)", body):
            dli_segments.add(sm.group(1))
        dli_ops.append({"verb": verb, "raw": body[:200]})

    # CALL statements (static & dynamic, incl. MQ, CBLTDLI, ASM, COBOL subprograms)
    calls = []
    mq_calls = collections.Counter()
    cbltdli_calls = 0
    for m_call in re.finditer(r"\bCALL\s+(['\"])?([A-Z0-9_-]+)\1?", proc_upper):
        is_literal = bool(m_call.group(1))
        target = m_call.group(2)
        calls.append({"target": target, "type": "STATIC" if is_literal else "DYNAMIC"})
        if target in MQ_FUNCS:
            mq_calls[target] += 1
        if target in ("CBLTDLI", "AIBTDLI"):
            cbltdli_calls += 1

    # Remove EXEC ... END-EXEC blocks before counting COBOL verbs
    proc_no_exec = re.sub(r"EXEC\s+(?:CICS|SQL|DLI).*?END-EXEC", " ", proc_upper, flags=re.DOTALL)
    # Remove string literals
    proc_no_lit = re.sub(r"'[^']*'|\"[^\"]*\"", " ", proc_no_exec)

    verb_counts = {}
    for v in COBOL_VERBS:
        pat = r"(?<![A-Z0-9_-])" + v.replace(" ", r"\s+") + r"(?![A-Z0-9_-])"
        cnt = len(re.findall(pat, proc_no_lit))
        if cnt > 0:
            verb_counts[v] = cnt

    # Classify program type
    true_subroutines = {"CBSTM03B", "CSUTLDTC"}
    if cics_ops:
        if mq_calls and (dli_ops or cbltdli_calls):
            prog_type = "ONLINE_CICS_IMS_MQ"
        elif mq_calls:
            prog_type = "ONLINE_CICS_MQ"
        elif sql_ops and (dli_ops or cbltdli_calls):
            prog_type = "ONLINE_CICS_DB2_IMS"
        elif sql_ops:
            prog_type = "ONLINE_CICS_DB2"
        elif dli_ops or cbltdli_calls:
            prog_type = "ONLINE_CICS_IMS"
        else:
            prog_type = "ONLINE_CICS"
    elif program_id in true_subroutines:
        prog_type = "SUBROUTINE"
    elif mq_calls:
        prog_type = "BATCH_MQ"
    elif sql_ops and (dli_ops or cbltdli_calls):
        prog_type = "BATCH_DB2_IMS"
    elif sql_ops:
        prog_type = "BATCH_DB2"
    elif dli_ops or cbltdli_calls:
        prog_type = "BATCH_IMS"
    else:
        prog_type = "BATCH"

    return {
        "program_id": program_id,
        "file": str(path.relative_to(SRC_ROOT)),
        "module": get_module(path),
        "type": prog_type,
        "metrics": {
            "total_lines": total_lines,
            "code_lines": code_lines,
            "comment_lines": comment_lines,
            "blank_lines": blank_lines,
            "paragraphs_count": len(paragraphs),
            "sections_count": len(sections),
            "data_01_count": len(data_01_items),
            "data_77_count": len(data_77_items),
            "cond_88_count": len(cond_88_items),
            "redefines_count": redefines_count,
            "occurs_count": occurs_count,
            "comp_usages": dict(comp_counts),
        },
        "copybooks": copybooks,
        "files": files,
        "linkage_items": linkage_items,
        "procedure_using": proc_using,
        "sections": sections,
        "paragraphs": [p["name"] for p in paragraphs],
        "cobol_verbs": verb_counts,
        "calls": calls,
        "cics": {
            "count": len(cics_ops),
            "summary": dict(cics_summary),
            "files": sorted(cics_files),
            "maps": sorted(cics_maps),
            "xctl_targets": sorted(cics_xctl),
            "link_targets": sorted(cics_link),
            "transids": sorted(cics_transids),
            "queues": sorted(cics_queues),
        },
        "sql": {
            "count": len(sql_ops),
            "summary": dict(sql_summary),
            "tables": sorted(sql_tables),
            "includes": sorted(sql_includes),
        },
        "ims": {
            "dli_count": len(dli_ops),
            "cbltdli_calls": cbltdli_calls,
            "summary": dict(dli_summary),
            "segments": sorted(dli_segments),
        },
        "mq": {
            "calls": dict(mq_calls),
            "total_calls": sum(mq_calls.values()),
        }
    }


def parse_copybook(path: Path):
    raw = read_lines(path)
    lines = strip_cobol_lines(raw)
    non_comment = [(ln, code) for ln, _, code, c in lines if not c and code.strip()]
    fields = []
    cond_88 = []
    redefines = []
    occurs = []
    comp_usages = collections.Counter()

    # Join statements ending with period
    buf = ""
    stmts = []
    for ln, code in non_comment:
        buf += " " + code.strip()
        if "." in code:
            parts = buf.split(".")
            for p in parts[:-1]:
                if p.strip():
                    stmts.append(p.strip())
            buf = parts[-1]
    if buf.strip():
        stmts.append(buf.strip())

    for st in stmts:
        up = " ".join(st.upper().split())
        m = re.match(r"^(0?[1-9]|[1-4][0-9]|66|77|88)\s+([A-Z0-9_-]+)(.*)$", up)
        if not m:
            continue
        lvl = int(m.group(1))
        name = m.group(2)
        rest = m.group(3)
        pic = None
        m_pic = re.search(r"\bPIC(?:TURE)?\s+(?:IS\s+)?([^\s]+)", rest)
        if m_pic:
            pic = m_pic.group(1)
        usage = None
        m_usg = re.search(r"\b(COMP-3|COMP-1|COMP-2|COMP-4|COMP-5|COMPUTATIONAL-3|PACKED-DECIMAL|BINARY|COMP|DISPLAY)\b", rest)
        if m_usg:
            usage = m_usg.group(1)
            comp_usages[usage] += 1
        m_red = re.search(r"\bREDEFINES\s+([A-Z0-9_-]+)", rest)
        if m_red:
            redefines.append({"field": name, "redefines": m_red.group(1)})
        m_occ = re.search(r"\bOCCURS\s+(\d+)(?:\s+TO\s+(\d+)\s+TIMES\s+DEPENDING\s+ON\s+([A-Z0-9_-]+))?", rest)
        if m_occ:
            occurs.append({
                "field": name,
                "min": int(m_occ.group(1)),
                "max": int(m_occ.group(2)) if m_occ.group(2) else int(m_occ.group(1)),
                "depending_on": m_occ.group(3)
            })
        if lvl == 88:
            m_val = re.search(r"\bVALUES?\s+(?:ARE\s+|IS\s+)?(.+)$", rest)
            cond_88.append({"name": name, "value": m_val.group(1) if m_val else ""})
        else:
            fields.append({
                "level": lvl,
                "name": name,
                "pic": pic,
                "usage": usage,
                "redefines": m_red.group(1) if m_red else None
            })

    rel = str(path.relative_to(SRC_ROOT))
    category = "BMS_MAP_COPYBOOK" if "cpy-bms" in rel else "DATA_OR_CONTROL_COPYBOOK"
    return {
        "name": path.stem.upper(),
        "file": rel,
        "module": get_module(path),
        "category": category,
        "total_lines": len(raw),
        "fields_count": len(fields),
        "cond_88_count": len(cond_88),
        "redefines": redefines,
        "occurs": occurs,
        "comp_usages": dict(comp_usages),
        "top_01_fields": [f["name"] for f in fields if f["level"] == 1],
        "fields": fields if category != "BMS_MAP_COPYBOOK" else fields[:10],
        "cond_88": cond_88[:30],
    }


def parse_bms(path: Path):
    raw = read_lines(path)
    # Join continued BMS lines (col 72 non-blank)
    joined = []
    cur = ""
    for line in raw:
        if line.startswith("*") or not line.strip():
            continue
        code = line[:71]
        cont = len(line) >= 72 and line[71] != " "
        cur = (cur + " " + code.strip()) if cur else code.rstrip()
        if not cont:
            joined.append(cur)
            cur = ""
    if cur:
        joined.append(cur)

    mapset = None
    maps = []
    fields = []
    for st in joined:
        up = st.upper()
        if "DFHMSD" in up:
            m = re.match(r"^([A-Z0-9@#$]+)\s+DFHMSD", up)
            if m:
                mapset = m.group(1)
        elif "DFHMDI" in up:
            m = re.match(r"^([A-Z0-9@#$]+)\s+DFHMDI", up)
            m_sz = re.search(r"SIZE=\((\d+),(\d+)\)", up)
            maps.append({
                "name": m.group(1) if m else "UNKNOWN",
                "size": f"{m_sz.group(1)}x{m_sz.group(2)}" if m_sz else None
            })
        elif "DFHMDF" in up:
            m = re.match(r"^([A-Z0-9@#$]*)\s+DFHMDF", up)
            fname = m.group(1).strip() if m else ""
            m_pos = re.search(r"POS=\((\d+),(\d+)\)", up)
            m_len = re.search(r"LENGTH=(\d+)", up)
            m_attr = re.search(r"ATTRB=\(([^)]+)\)", up)
            m_init = re.search(r"INITIAL='([^']*)'", st)
            if fname or (m_init and m_init.group(1).strip()):
                fields.append({
                    "name": fname or "(LABEL)",
                    "pos": f"({m_pos.group(1)},{m_pos.group(2)})" if m_pos else None,
                    "length": int(m_len.group(1)) if m_len else None,
                    "attrb": m_attr.group(1) if m_attr else None,
                    "initial": m_init.group(1) if m_init else None,
                    "editable": bool(m_attr and "UNPROT" in m_attr.group(1))
                })
    return {
        "file": str(path.relative_to(SRC_ROOT)),
        "module": get_module(path),
        "mapset": mapset or path.stem.upper(),
        "maps": maps,
        "named_fields_count": sum(1 for f in fields if f["name"] != "(LABEL)"),
        "editable_fields_count": sum(1 for f in fields if f["editable"]),
        "editable_fields": [f["name"] for f in fields if f["editable"] and f["name"] != "(LABEL)"],
        "screen_title_hints": [f["initial"] for f in fields if f["initial"] and f["pos"] and f["pos"].startswith("(1,") or (f["pos"] and f["pos"].startswith("(2,")) or (f["pos"] and f["pos"].startswith("(3,"))][:6],
    }


def parse_jcl(path: Path):
    raw = read_lines(path)
    job_name = path.stem.upper()
    steps = []
    cur_step = None
    in_sysin = False
    sysin_lines = []
    datasets = set()
    programs = set()
    procs = set()

    for line in raw:
        if line.startswith("//*"):
            continue
        if line.startswith("//"):
            if in_sysin and cur_step is not None:
                cur_step["sysin_preview"] = sysin_lines[:15]
                sysin_lines = []
                in_sysin = False
            m_job = re.match(r"^//([A-Z0-9@#$]+)\s+JOB\b", line, re.IGNORECASE)
            if m_job:
                job_name = m_job.group(1).upper()
                continue
            m_exec = re.match(r"^//([A-Z0-9@#$]*)\s+EXEC\s+(.*)", line, re.IGNORECASE)
            if m_exec:
                sname = m_exec.group(1).upper() or f"STEP{len(steps)+1}"
                rest = m_exec.group(2).upper()
                pgm = None
                proc = None
                m_pgm = re.search(r"PGM=([A-Z0-9@#$]+)", rest)
                if m_pgm:
                    pgm = m_pgm.group(1)
                    programs.add(pgm)
                else:
                    m_proc = re.search(r"(?:PROC=)?([A-Z0-9@#$]+)", rest)
                    if m_proc:
                        proc = m_proc.group(1)
                        procs.add(proc)
                cur_step = {"step": sname, "pgm": pgm, "proc": proc, "dds": [], "sysin_preview": []}
                steps.append(cur_step)
                continue
            m_dd = re.match(r"^//([A-Z0-9@#$]+)\s+DD\s+(.*)", line, re.IGNORECASE)
            if m_dd and cur_step is not None:
                ddname = m_dd.group(1).upper()
                rest = m_dd.group(2)
                m_dsn = re.search(r"DSN=([^\s,]+)", rest, re.IGNORECASE)
                m_disp = re.search(r"DISP=([^\s,]+|\([^)]+\))", rest, re.IGNORECASE)
                dsn = m_dsn.group(1).upper() if m_dsn else None
                if dsn:
                    datasets.add(dsn)
                cur_step["dds"].append({
                    "dd": ddname,
                    "dsn": dsn,
                    "disp": m_disp.group(1).upper() if m_disp else None
                })
                if rest.strip().startswith("*") or "DATA" in rest.upper():
                    in_sysin = True
                    sysin_lines = []
                continue
            # Continuation DD line
            if cur_step is not None:
                m_dsn = re.search(r"DSN=([^\s,]+)", line, re.IGNORECASE)
                if m_dsn:
                    dsn = m_dsn.group(1).upper()
                    datasets.add(dsn)
                    if cur_step["dds"] and not cur_step["dds"][-1]["dsn"]:
                        cur_step["dds"][-1]["dsn"] = dsn
        elif line.startswith("/*"):
            if in_sysin and cur_step is not None:
                cur_step["sysin_preview"] = sysin_lines[:15]
                sysin_lines = []
                in_sysin = False
        elif in_sysin:
            if line.strip():
                sysin_lines.append(line.strip()[:120])

    if in_sysin and cur_step is not None and sysin_lines:
        cur_step["sysin_preview"] = sysin_lines[:15]

    return {
        "job_name": job_name,
        "file": str(path.relative_to(SRC_ROOT)),
        "module": get_module(path),
        "steps_count": len(steps),
        "programs": sorted(programs),
        "procs": sorted(procs),
        "datasets": sorted(datasets),
        "steps": steps,
    }


def parse_csd(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    # Join lines
    stmts = re.split(r"(?im)^\s*DEFINE\s+", text)
    resources = collections.defaultdict(list)
    for st in stmts[1:]:
        clean = " ".join(st.split())
        m = re.match(r"([A-Z0-9]+)\s*\(\s*([^)]+)\s*\)(.*)", clean, re.IGNORECASE)
        if not m:
            continue
        rtype = m.group(1).upper()
        rname = m.group(2).strip().upper()
        rest = m.group(3)
        entry = {"name": rname}
        for attr in ("GROUP", "PROGRAM", "DSNAME", "TRANSID", "ADD", "BROWSE", "DELETE", "READ", "UPDATE", "MQNAME", "PLAN", "THREADLIMIT"):
            ma = re.search(rf"\b{attr}\s*\(\s*([^)]+)\s*\)", rest, re.IGNORECASE)
            if ma:
                entry[attr.lower()] = ma.group(1).strip()
        resources[rtype].append(entry)
    return {
        "file": str(path.relative_to(SRC_ROOT)),
        "module": get_module(path),
        "resources": dict(resources)
    }


def parse_ddl(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    tables = []
    indexes = []
    for m in re.finditer(r"CREATE\s+TABLE\s+([A-Z0-9_.\"]+)\s*\((.*?)\)", text, re.IGNORECASE | re.DOTALL):
        tname = m.group(1).strip()
        cols = [c.strip() for c in m.group(2).splitlines() if c.strip() and not c.strip().startswith("--")]
        tables.append({"table": tname, "columns_raw": cols})
    for m in re.finditer(r"CREATE\s+(UNIQUE\s+)?INDEX\s+([A-Z0-9_.\"]+)\s+ON\s+([A-Z0-9_.\"]+)", text, re.IGNORECASE):
        indexes.append({"unique": bool(m.group(1)), "index": m.group(2), "table": m.group(3)})
    return {
        "file": str(path.relative_to(SRC_ROOT)),
        "module": get_module(path),
        "tables": tables,
        "indexes": indexes,
    }


def parse_ims(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    ext = path.suffix.lower()
    if ext == ".dbd":
        m_dbd = re.search(r"DBD\s+NAME=([A-Z0-9]+),ACCESS=([^\s,]+)", text, re.IGNORECASE)
        segs = re.findall(r"SEGM\s+NAME=([A-Z0-9]+),PARENT=([A-Z0-9]+),BYTES=(\d+)", text, re.IGNORECASE)
        fields = re.findall(r"FIELD\s+NAME=\(([A-Z0-9]+)(?:,(SEQ,U|SEQ,M))?\),BYTES=(\d+),START=(\d+)", text, re.IGNORECASE)
        return {
            "kind": "DBD",
            "file": str(path.relative_to(SRC_ROOT)),
            "module": get_module(path),
            "name": m_dbd.group(1) if m_dbd else path.stem.upper(),
            "access": m_dbd.group(2) if m_dbd else None,
            "segments": [{"name": s[0], "parent": s[1], "bytes": int(s[2])} for s in segs],
            "fields": [{"name": f[0], "seq": f[1] or None, "bytes": int(f[2]), "start": int(f[3])} for f in fields],
        }
    else:
        pcbs = re.findall(r"PCB\s+TYPE=([A-Z]+),DBDNAME=([A-Z0-9]+),PROCOPT=([A-Z]+)", text, re.IGNORECASE)
        sensegs = re.findall(r"SENSEG\s+NAME=([A-Z0-9]+)(?:,PARENT=([A-Z0-9]+))?", text, re.IGNORECASE)
        m_psb = re.search(r"PSBGEN\s+.*?PSBNAME=([A-Z0-9]+)", text, re.IGNORECASE)
        return {
            "kind": "PSB",
            "file": str(path.relative_to(SRC_ROOT)),
            "module": get_module(path),
            "name": m_psb.group(1) if m_psb else path.stem.upper(),
            "pcbs": [{"type": p[0], "dbd": p[1], "procopt": p[2]} for p in pcbs],
            "sensegs": [{"name": s[0], "parent": s[1] or None} for s in sensegs],
        }


def parse_asm(path: Path):
    raw = read_lines(path)
    text = "\n".join(raw)
    csects = re.findall(r"^([A-Z0-9@#$]+)\s+CSECT\b", text, re.MULTILINE)
    svcs = re.findall(r"\b(STIMER|WTO|ABEND|TIME|SVC|CALL|LINK|LOAD|SAVE|RETURN|GETMAIN|FREEMAIN)\b", text)
    return {
        "file": str(path.relative_to(SRC_ROOT)),
        "module": get_module(path),
        "total_lines": len(raw),
        "csects": csects,
        "system_macros": sorted(set(svcs)),
    }


def main():
    programs = []
    copybooks = []
    bms_maps = []
    jcls = []
    procs = []
    csds = []
    ddls = []
    ims_defs = []
    asms = []

    for dirpath, _, files in os.walk(SRC_ROOT):
        for fname in sorted(files):
            if fname.startswith("."):
                continue
            p = Path(dirpath) / fname
            ext = p.suffix.lower()
            if ext == ".cbl":
                programs.append(parse_cobol_program(p))
            elif ext == ".cpy":
                copybooks.append(parse_copybook(p))
            elif ext == ".bms":
                bms_maps.append(parse_bms(p))
            elif ext == ".jcl":
                jcls.append(parse_jcl(p))
            elif ext == ".prc":
                procs.append(parse_jcl(p))
            elif ext == ".csd":
                csds.append(parse_csd(p))
            elif ext == ".ddl":
                ddls.append(parse_ddl(p))
            elif ext in (".dbd", ".psb"):
                ims_defs.append(parse_ims(p))
            elif ext == ".asm":
                asms.append(parse_asm(p))

    # Build cross-references
    copybook_usage = collections.defaultdict(list)
    call_graph = []
    global_verbs = collections.Counter()
    global_cics = collections.Counter()
    global_sql = collections.Counter()
    global_dli = collections.Counter()
    global_mq = collections.Counter()
    by_type = collections.Counter()
    by_module = collections.Counter()

    for prog in programs:
        pid = prog["program_id"]
        by_type[prog["type"]] += 1
        by_module[prog["module"]] += 1
        for cb in prog["copybooks"]:
            copybook_usage[cb].append(pid)
        for v, cnt in prog["cobol_verbs"].items():
            global_verbs[v] += cnt
        for op, cnt in prog["cics"]["summary"].items():
            global_cics[op] += cnt
        for op, cnt in prog["sql"]["summary"].items():
            global_sql[op] += cnt
        for op, cnt in prog["ims"]["summary"].items():
            global_dli[op] += cnt
        for op, cnt in prog["mq"]["calls"].items():
            global_mq[op] += cnt
        for tgt in prog["cics"]["xctl_targets"]:
            call_graph.append({"from": pid, "to": tgt, "mechanism": "CICS_XCTL"})
        for tgt in prog["cics"]["link_targets"]:
            call_graph.append({"from": pid, "to": tgt, "mechanism": "CICS_LINK"})
        seen_calls = set()
        for c in prog["calls"]:
            key = (c["target"], c["type"])
            if key not in seen_calls:
                seen_calls.add(key)
                call_graph.append({"from": pid, "to": c["target"], "mechanism": f"CALL_{c['type']}"})

    for cb in copybooks:
        cb["used_by_programs"] = sorted(copybook_usage.get(cb["name"], []))

    summary = {
        "counts": {
            "cobol_programs": len(programs),
            "copybooks": len(copybooks),
            "bms_maps": len(bms_maps),
            "jcl_jobs": len(jcls),
            "jcl_procs": len(procs),
            "csd_files": len(csds),
            "db2_ddl_files": len(ddls),
            "ims_dbd_psb_files": len(ims_defs),
            "assembler_files": len(asms),
            "total_cobol_lines": sum(p["metrics"]["total_lines"] for p in programs),
            "total_cobol_code_lines": sum(p["metrics"]["code_lines"] for p in programs),
            "total_paragraphs": sum(p["metrics"]["paragraphs_count"] for p in programs),
        },
        "programs_by_type": dict(by_type),
        "programs_by_module": dict(by_module),
        "global_cobol_verbs": dict(global_verbs.most_common()),
        "global_cics_operations": dict(global_cics.most_common()),
        "global_sql_operations": dict(global_sql.most_common()),
        "global_ims_dli_operations": dict(global_dli.most_common()),
        "global_mq_operations": dict(global_mq.most_common()),
    }

    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (OUT_DIR / "programs.json").write_text(json.dumps(programs, indent=2), encoding="utf-8")
    (OUT_DIR / "copybooks.json").write_text(json.dumps(copybooks, indent=2), encoding="utf-8")
    (OUT_DIR / "bms_maps.json").write_text(json.dumps(bms_maps, indent=2), encoding="utf-8")
    (OUT_DIR / "jcl_jobs.json").write_text(json.dumps(jcls, indent=2), encoding="utf-8")
    (OUT_DIR / "jcl_procs.json").write_text(json.dumps(procs, indent=2), encoding="utf-8")
    (OUT_DIR / "csd_resources.json").write_text(json.dumps(csds, indent=2), encoding="utf-8")
    (OUT_DIR / "db2_ddl.json").write_text(json.dumps(ddls, indent=2), encoding="utf-8")
    (OUT_DIR / "ims_defs.json").write_text(json.dumps(ims_defs, indent=2), encoding="utf-8")
    (OUT_DIR / "assembler.json").write_text(json.dumps(asms, indent=2), encoding="utf-8")
    (OUT_DIR / "call_graph.json").write_text(json.dumps(call_graph, indent=2), encoding="utf-8")

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
