"""Inspect SQL text from a local input without executing it."""

from __future__ import annotations

import re

from sqlglot import exp, parse


def _jinja_end(text: str, start: int) -> int:
    """End index of a Jinja tag, ignoring closers that sit inside quotes."""
    index = start + 2
    depth = 1
    quote = ""
    limit = len(text)
    while index < limit:
        if quote:
            if text[index] == "\\":
                index += 2
                continue
            if text[index] == quote:
                quote = ""
            index += 1
            continue
        if text[index] in {"'", '"'}:
            quote = text[index]
            index += 1
            continue
        token = text[index:index + 2]
        if token in {"{{", "{%", "{#"}:
            depth += 1
            index += 2
            continue
        if token in {"}}", "%}", "#}"}:
            depth -= 1
            index += 2
            if depth == 0:
                return index
            continue
        index += 1
    return limit


def strip_jinja(text: str) -> str:
    out = []
    index = 0
    while index < len(text):
        if text.startswith(("{{", "{%", "{#"), index):
            end = _jinja_end(text, index)
            out.append(" __jinja_removed__ ")
            index = end
        else:
            out.append(text[index])
            index += 1
    pieces = "".join(out).split("__jinja_removed__")
    rebuilt = [pieces[0]]
    for piece in pieces[1:]:
        tail = rebuilt[-1].rstrip().lower()
        rebuilt.append(" jinja_ref " if tail.endswith(("from", "join", ",")) else " ")
        rebuilt.append(piece)
    return "".join(rebuilt)


def _tables_from_expressions(expressions) -> list[dict]:
    found = []
    seen = set()
    for expression in expressions:
        if expression is None:
            continue
        cte_names = {cte.alias for cte in expression.find_all(exp.CTE) if cte.alias}
        for table in expression.find_all(exp.Table):
            name = table.name
            if not name or name in {"__jinja_removed__", "jinja_ref"}:
                continue
            if not table.db and name in cte_names:
                continue
            key = (table.catalog or "", table.db or "", name)
            if key in seen:
                continue
            seen.add(key)
            found.append({"database": key[0], "schema": key[1], "name": key[2]})
    return found


def _failure_class(cleaned: str, message: str) -> str:
    """One primary cause. Full-file failure stays a failure even if a fragment parses."""
    body = cleaned.lower()
    error = message.lower()
    if "{{" in cleaned or "{%" in cleaned or "}}" in cleaned:
        return "jinja_not_expanded"
    if "expressions.union" in error:
        return "jinja_not_expanded"
    if "expressions.eq" in error or "expressions.predicate" in error:
        return "jinja_not_expanded"
    if re.search(r"\bwhere\s*(union\b|select\b|group\b|order\b|having\b|limit\b|\)|$)", body):
        return "incremental_predicate"
    if "expressions.where" in error or "expressions.and" in error or "multiple 'where'" in error:
        return "incremental_predicate"
    if "expressions.cte" in error:
        return "dynamic_macro"
    if "required keyword" in error and any(name in error for name in (
        "expressions.gte", "expressions.lte", "expressions.lt", "expressions.gt",
        "expressions.lower", "expressions.arrayagg", "expressions.or", "expressions.if", "expressions.like",
    )):
        return "jinja_not_expanded"
    if "expected table name" in error:
        return "jinja_not_expanded"
    if re.search(r"\b(and|or)\s*(union\b|select\b|where\b|group\b|order\b|having\b|limit\b|,|\))", body):
        return "incremental_predicate"
    if any(token in error for token in ("uint256", "int256", "varbinary", "decimal256")):
        return "dunesql_dialect"
    if "jinja_ref" in body and ("macro" in error or "function" in error or "unexpected" in error):
        return "dynamic_macro"
    if "tokenerror" in error:
        return "parser_unsupported"
    if any(token in error for token in ("no such", "does not exist", "unresolved")):
        return "missing_context"
    return "source_syntax"


def _statement_fragments(cleaned: str) -> list[str]:
    parts = re.split(r"(?im)(?=^\s*(?:select|with)\b)", cleaned)
    return [part.strip() for part in parts if re.search(r"(?i)\bselect\b", part)]


def analyze_sql(text: str) -> dict:
    cleaned = strip_jinja(text)
    lowered = cleaned.lower()
    if "select" not in lowered and "from" not in lowered:
        return {
            "full_status": "no_sql_residue",
            "failure_class": "",
            "fragment_status": "",
            "fragment_parsed": 0,
            "fragment_total": 0,
            "tables": [],
            "message": "",
        }
    try:
        expressions = parse(cleaned, read="trino")
    except Exception as exc:
        message = str(exc).splitlines()[0][:240]
        fragments = _statement_fragments(cleaned)
        parsed = []
        parsed_fragments = 0
        for fragment in fragments:
            try:
                expressions = [item for item in parse(fragment, read="trino") if item is not None]
            except Exception:
                continue
            if expressions:
                parsed_fragments += 1
                parsed.extend(expressions)
        if fragments and parsed_fragments == len(fragments):
            fragment_status = "ok"
        elif parsed_fragments:
            fragment_status = "partial"
        else:
            fragment_status = "failed"
        return {
            "full_status": "failed",
            "failure_class": _failure_class(cleaned, f"{exc.__class__.__name__} {message}"),
            "fragment_status": fragment_status,
            "fragment_parsed": parsed_fragments,
            "fragment_total": len(fragments),
            "tables": _tables_from_expressions(parsed),
            "message": f"{exc.__class__.__name__}: {message}",
        }
    return {
        "full_status": "ok",
        "failure_class": "",
        "fragment_status": "",
        "fragment_parsed": 0,
        "fragment_total": 0,
        "tables": _tables_from_expressions(expressions),
        "message": "",
    }
