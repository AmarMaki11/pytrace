import ast
from dataclasses import dataclass

@dataclass(frozen=True)
class Finding:
    line: int
    code: str
    message: str

class _Visitor(ast.NodeVisitor):
    def __init__(self):
        self.findings = []

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name) and node.func.id == "print":
            self.findings.append(Finding(node.lineno, "PT001", "print() call found; review whether this is leftover debugging output."))
        self.generic_visit(node)

    def visit_ExceptHandler(self, node):
        if node.type is None:
            self.findings.append(Finding(node.lineno, "PT002", "Bare except clause catches every exception."))
        self.generic_visit(node)

    def _check_defaults(self, node):
        defaults = list(node.args.defaults) + [x for x in node.args.kw_defaults if x is not None]
        for default in defaults:
            if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                self.findings.append(Finding(default.lineno, "PT003", f"Mutable literal default in function {node.name!r}."))

    def visit_FunctionDef(self, node):
        self._check_defaults(node)
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node):
        self._check_defaults(node)
        self.generic_visit(node)

def analyze(source):
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return [Finding(exc.lineno or 1, "PT000", f"Syntax error: {exc.msg}")]
    visitor = _Visitor()
    visitor.visit(tree)
    return sorted(visitor.findings, key=lambda item: (item.line, item.code))
