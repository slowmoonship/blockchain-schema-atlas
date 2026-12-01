"""Static Jinja evaluation for dbt ref(), source(), and config()."""

from __future__ import annotations

from jinja2 import Environment, nodes

ENV = Environment(autoescape=False)
BUILTINS = {
    "ref", "source", "config", "return", "log", "exceptions", "var", "env_var",
    "is_incremental", "adapter", "target", "this",
}


def _expr(node) -> str:
    try:
        return node.dump().replace("\n", " ")[:240]
    except Exception:
        return type(node).__name__


def preprocess_dbt(text: str) -> str:
    """dbt tags are not stock Jinja. Tests become macros; docs blocks are removed."""
    out = []
    index = 0
    while True:
        start = text.find("{%", index)
        if start < 0:
            out.append(text[index:])
            break
        out.append(text[index:start])
        end = text.find("%}", start)
        if end < 0:
            out.append(text[start:])
            break
        tag = text[start:end + 2]
        body = tag[2:-2].strip().lstrip("-").rstrip("-").strip()
        replacement = tag
        if body.startswith("docs ") or body == "docs":
            # Skip dbt documentation blocks.
            marker = text.find("enddocs", end)
            close = text.find("%}", marker) if marker >= 0 else -1
            if close >= 0:
                out.append("{# docs omitted #}")
                index = close + 2
                continue
        if body.startswith("test ") or body.startswith("test("):
            replacement = tag.replace("test", "macro test_", 1)
        elif body.startswith("endtest"):
            replacement = tag.replace("endtest", "endmacro", 1)
        elif body.startswith("snapshot"):
            replacement = tag.replace("snapshot", "macro snapshot_block", 1)
        elif body.startswith("endsnapshot"):
            replacement = tag.replace("endsnapshot", "endmacro", 1)
        out.append(replacement)
        index = end + 2
    return "".join(out)


class StaticTemplate:
    def __init__(self, list_macros: dict[str, list[str]] | None = None):
        self.list_macros = list_macros or {}
        self.refs: list[dict] = []
        self.sources: list[dict] = []
        self.macro_calls: list[dict] = []
        self.config: dict = {}
        self.config_unparsed: list[str] = []
        self.errors: list[str] = []
        self.loop_chain_lists: list[dict] = []
        self.self_references = 0

    def parse(self, text: str) -> bool:
        try:
            ast = ENV.parse(preprocess_dbt(text))
        except Exception as exc:
            self.errors.append(f"jinja parse failed: {exc.__class__.__name__}: {exc}")
            return False
        self._walk(ast, {})
        return True

    def _walk(self, node, bindings):
        if isinstance(node, nodes.For):
            values = self._string_list(node.iter, bindings)
            target = node.target.name if isinstance(node.target, nodes.Name) else None
            if values and target:
                if len(values) > 1:
                    self.loop_chain_lists.append({
                        "target": target,
                        "values": values,
                        "iterator": _expr(node.iter),
                    })
                for value in values:
                    inner = dict(bindings)
                    inner[target] = value
                    for child in node.body:
                        self._walk(child, inner)
                for child in node.else_:
                    self._walk(child, bindings)
                return
            self.errors.append(f"unresolved loop over {_expr(node.iter)}")
            for child in node.body:
                self._walk(child, bindings)
            return
        if isinstance(node, nodes.If):
            decision = self._bool(node.test, bindings)
            if decision is True:
                for child in node.body:
                    self._walk(child, bindings)
                return
            if decision is False:
                for child in node.else_:
                    self._walk(child, bindings)
                return
            if not self._control_predicate(node.test):
                self.errors.append(f"unresolved conditional {_expr(node.test)}")
            for child in list(node.body) + list(node.else_):
                self._walk(child, bindings)
            return
        if isinstance(node, nodes.Assign):
            self._walk(node.node, bindings)
            if isinstance(node.target, nodes.Name):
                value = self._value(node.node, bindings)
                if value is not None:
                    bindings[node.target.name] = value
            return
        if isinstance(node, nodes.Call):
            self._call(node, bindings)
            return
        if isinstance(node, nodes.Name) and node.name == "this":
            self.self_references = self.self_references + 1
        if isinstance(node, nodes.Macro):
            for child in node.body:
                self._walk(child, bindings)
            return
        for child in node.iter_child_nodes():
            self._walk(child, bindings)

    def _call(self, node: nodes.Call, bindings):
        name = node.node.name if isinstance(node.node, nodes.Name) else ""
        if name == "ref":
            self._ref(node, bindings)
        elif name == "source":
            self._source(node, bindings)
        elif name == "config":
            self._config(node, bindings)
        elif name and name not in BUILTINS:
            kwargs = {}
            for key in node.kwargs:
                value = self._value(key.value, bindings)
                if isinstance(value, str):
                    kwargs[key.key] = value
            self.macro_calls.append({"name": name, "kwargs": kwargs})
        for child in list(node.args) + [key.value for key in node.kwargs]:
            self._walk(child, bindings)

    def _ref(self, node, bindings):
        if not node.args:
            self.refs.append({"name": "", "resolution": "UNRESOLVED", "expression": "ref()"})
            self.errors.append("ref() without a name")
            return
        value = self._value(node.args[0], bindings)
        if isinstance(value, str) and value:
            self.refs.append({"name": value, "resolution": "STATIC_RESOLVED", "expression": value})
        else:
            expression = _expr(node.args[0])
            self.refs.append({"name": "", "resolution": "UNRESOLVED", "expression": expression})
            self.errors.append(f"unresolved ref {expression}")

    def _source(self, node, bindings):
        if len(node.args) < 2:
            self.sources.append({"source": "", "table": "", "resolution": "UNRESOLVED", "expression": "source()"})
            self.errors.append("source() without schema and table")
            return
        schema = self._value(node.args[0], bindings)
        table = self._value(node.args[1], bindings)
        if isinstance(schema, str) and isinstance(table, str):
            self.sources.append({"source": schema, "table": table, "resolution": "STATIC_RESOLVED", "expression": f"{schema}.{table}"})
        else:
            expression = _expr(node)
            self.sources.append({"source": schema or "", "table": table or "", "resolution": "UNRESOLVED", "expression": expression})
            self.errors.append(f"unresolved source {expression}")

    def _config(self, node, bindings):
        for key in node.kwargs:
            value = self._value(key.value, bindings)
            if value is None:
                self.config_unparsed.append(key.key)
            else:
                self.config[key.key] = value

    def _value(self, node, bindings):
        if isinstance(node, nodes.Const):
            if isinstance(node.value, (str, int, float, bool)) or node.value is None:
                return node.value
            return None
        if isinstance(node, nodes.Name):
            return bindings.get(node.name)
        if isinstance(node, nodes.Concat):
            parts = [self._value(part, bindings) for part in node.nodes]
            if all(isinstance(part, str) for part in parts):
                return "".join(parts)
            return None
        if isinstance(node, nodes.Add):
            left, right = self._value(node.left, bindings), self._value(node.right, bindings)
            if isinstance(left, str) and isinstance(right, str):
                return left + right
            return None
        if isinstance(node, nodes.List):
            items = [self._value(item, bindings) for item in node.items]
            if all(isinstance(item, str) for item in items):
                return items
            return None
        if isinstance(node, nodes.Filter) and node.name == "join":
            values = self._value(node.node, bindings)
            separator = self._value(node.args[0], bindings) if node.args else ""
            if isinstance(values, list) and all(isinstance(item, str) for item in values) and isinstance(separator, str):
                return separator.join(values)
            return None
        if isinstance(node, nodes.Call) and isinstance(node.node, nodes.Name):
            if node.node.name in self.list_macros and not node.args and not node.kwargs:
                return list(self.list_macros[node.node.name])
            if node.node.name == "return" and node.args:
                return self._value(node.args[0], bindings)
        return None

    def _control_predicate(self, node) -> bool:
        expression = _expr(node)
        return any(token in expression for token in ("'loop'", "is_incremental", "'target'"))

    def _bool(self, node, bindings):
        if isinstance(node, nodes.Compare) and len(node.ops) == 1:
            left = self._value(node.expr, bindings)
            op, right_node = node.ops[0].op, node.ops[0].expr
            right = self._value(right_node, bindings)
            if left is None or right is None:
                return None
            if op == "eq":
                return left == right
            if op == "ne":
                return left != right
        if isinstance(node, nodes.Name) and node.name in bindings:
            return bool(bindings[node.name])
        return None

    def _string_list(self, node, bindings):
        value = self._value(node, bindings)
        if isinstance(value, list) and all(isinstance(item, str) for item in value):
            return value
        return None


def literal_list_macros(text: str) -> dict[str, list[str]]:
    """Macros whose body returns a list of string literals."""
    try:
        ast = ENV.parse(preprocess_dbt(text))
    except Exception:
        return {}
    found = {}

    def lists_in(node, into):
        if isinstance(node, nodes.Macro):
            evaluator = StaticTemplate()
            returned = None
            for child in node.body:
                evaluator._walk(child, {})
                value = _returned(child)
                if value is not None:
                    returned = value
            if returned is not None:
                into[node.name] = returned
            return
        for child in node.iter_child_nodes():
            lists_in(child, into)

    def _returned(node):
        calls = []
        if isinstance(node, nodes.Call) and isinstance(node.node, nodes.Name) and node.node.name == "return" and node.args:
            value = StaticTemplate()._value(node.args[0], {})
            if isinstance(value, list) and all(isinstance(item, str) for item in value):
                return value
        if isinstance(node, nodes.Output):
            for child in node.nodes:
                value = _returned(child)
                if value is not None:
                    calls.append(value)
        for child in getattr(node, "body", []) if isinstance(node, nodes.Node) else []:
            value = _returned(child)
            if value is not None:
                return value
        return calls[0] if len(calls) == 1 else None

    lists_in(ast, found)
    return found
