"""Valida o backlog CardDemo e exporta uma linha por item, em ordem de hierarquia."""

import csv
import json
import re
from pathlib import Path

BACKLOG_DIR = Path(__file__).resolve().parents[1] / "docs" / "backlog"
CSV_NAME = "backlog.csv"
COLUMNS = (
    "ID", "Work Item Type", "Title", "Description", "Parent", "Wave",
    "Priority", "Story Points", "Original Estimate", "Dependencies",
    "Legacy Artifacts", "Target Component", "Technology", "Tags", "Acceptance Criteria",
)


def items(backlog):
    for epic in backlog["epics"]:
        yield "Epic", None, epic
        for story in epic["stories"]:
            yield "User Story", epic, story
            for task in story["subtasks"]:
                yield "Task", story, task


def validate_schema(value, rule, definitions, path="$"):
    if "$ref" in rule:
        name = rule["$ref"].removeprefix("#/$defs/")
        validate_schema(value, definitions[name], definitions, path)
        return

    types = {"object": dict, "array": list, "string": str, "integer": int}
    kind = rule.get("type")
    if kind and type(value) is not types[kind]:
        raise ValueError(f"{path}: esperado {kind}")
    if ("const" in rule and (type(value) is not type(rule["const"]) or value != rule["const"])) or (
        "enum" in rule and value not in rule["enum"]
    ):
        raise ValueError(f"{path}: valor não permitido: {value!r}")
    if kind == "object":
        keys = rule["properties"]
        missing = set(rule.get("required", ())) - value.keys()
        extra = value.keys() - keys.keys() if rule.get("additionalProperties") is False else set()
        if missing or extra:
            raise ValueError(f"{path}: campos ausentes {sorted(missing)} ou não previstos {sorted(extra)}")
        for key in value.keys() & keys.keys():
            validate_schema(value[key], keys[key], definitions, f"{path}.{key}")
    elif kind == "array":
        if not rule.get("minItems", 0) <= len(value) <= rule.get("maxItems", len(value)):
            raise ValueError(f"{path}: quantidade de itens inválida")
        for index, item in enumerate(value):
            validate_schema(item, rule["items"], definitions, f"{path}[{index}]")
        if rule.get("uniqueItems") and any(item in value[:i] for i, item in enumerate(value)):
            raise ValueError(f"{path}: itens duplicados")
    elif kind == "string":
        if len(value) < rule.get("minLength", 0) or ("pattern" in rule and not re.search(rule["pattern"], value)):
            raise ValueError(f"{path}: texto em formato inválido")
    elif kind == "integer":
        if not rule.get("minimum", value) <= value <= rule.get("maximum", value):
            raise ValueError(f"{path}: número fora do intervalo permitido")


def validate_backlog(backlog, schema):
    validate_schema(backlog, schema, schema["$defs"])
    if sorted(wave["id"] for wave in backlog["waves"]) != list(range(5)):
        raise ValueError("O backlog deve definir as ondas de 0 a 4 sem duplicatas")

    by_id = {}
    for kind, parent, item in items(backlog):
        item_id = item["id"]
        if kind == "Epic" and item["estimate"] != sum(story["estimate"] for story in item["stories"]):
            raise ValueError(f"{item_id}: estimativa deve ser a soma dos pontos das histórias")
        if item_id in by_id:
            raise ValueError(f"Identificador duplicado: {item_id}")
        if parent:
            prefix = "US-" if kind == "User Story" else "ST-"
            if not item_id.startswith(prefix + parent["id"].split("-", 1)[1] + "."):
                raise ValueError(f"{item_id}: identificador incompatível com o pai {parent['id']}")
            if item["wave"] != parent["wave"]:
                raise ValueError(f"{item_id}: onda diferente da do pai")
        by_id[item_id] = item

    visited, active = set(), set()

    def visit(item_id):
        if item_id in active:
            raise ValueError(f"Dependência circular: {item_id}")
        if item_id in visited:
            return
        active.add(item_id)
        item = by_id[item_id]
        for dependency in item["dependencies"]:
            if dependency not in by_id:
                raise ValueError(f"{item_id}: dependência desconhecida {dependency}")
            if by_id[dependency]["wave"] > item["wave"]:
                raise ValueError(f"{item_id}: dependência de onda posterior {dependency}")
            visit(dependency)
        active.remove(item_id)
        visited.add(item_id)

    for item_id in by_id:
        visit(item_id)


def load_backlog(directory=BACKLOG_DIR):
    backlog = json.loads((directory / "backlog.json").read_text(encoding="utf-8"))
    schema = json.loads((directory / "backlog.schema.json").read_text(encoding="utf-8"))
    validate_backlog(backlog, schema)
    return backlog


def write_csv(backlog, destination):
    with destination.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(COLUMNS)
        for kind, parent, item in items(backlog):
            writer.writerow((
                item["id"], "Sub-task" if kind == "Task" else kind, item["title"], item["description"],
                parent["id"] if parent else "",
                item["wave"], item["priority"], item["estimate"] if kind != "Task" else "",
                item["estimate"] if kind == "Task" else "", "; ".join(item["dependencies"]),
                "; ".join(item["legacy_artifacts"]), item["target"], "; ".join(item["tech"]),
                "; ".join(item["labels"]), "\n".join(item.get("acceptance_criteria", [])),
            ))


def main():
    try:
        backlog = load_backlog()
    except ValueError as exc:
        raise SystemExit(f"Backlog inválido: {exc}") from exc
    destination = BACKLOG_DIR / CSV_NAME
    write_csv(backlog, destination)
    print(f"Backlog validado e exportado: {destination} ({sum(1 for _ in items(backlog))} itens)")


if __name__ == "__main__":
    main()
