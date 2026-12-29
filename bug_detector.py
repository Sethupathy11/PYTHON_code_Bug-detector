
import ast


def detect_bugs(code):
    bugs = []

    try:
        tree = ast.parse(code)
    except SyntaxError as error:
        return [{
            "line": error.lineno or 1,
            "type": "Syntax Error",
            "severity": "High",
            "message": error.msg
        }]

    for node in ast.walk(tree):

        # Division by zero
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                if (
                    isinstance(node.right, ast.Constant)
                    and node.right.value == 0
                ):
                    bugs.append({
                        "line": node.lineno,
                        "type": "Division by Zero",
                        "severity": "High",
                        "message": "Division by zero detected."
                    })

        # Risk of indexing an empty collection
        if isinstance(node, ast.Subscript):
            if (
                isinstance(node.value, ast.Name)
                and isinstance(node.slice, ast.Constant)
                and node.slice.value == 0
            ):
                bugs.append({
                    "line": node.lineno,
                    "type": "Indexing Risk",
                    "severity": "Medium",
                    "message": "Index 0 may fail if collection is empty."
                })

        # Mutable default arguments
        if isinstance(node, ast.FunctionDef):
            for default in node.args.defaults:
                if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                    bugs.append({
                        "line": node.lineno,
                        "type": "Mutable Default",
                        "severity": "Medium",
                        "message": "Mutable default argument detected."
                    })

        # Bare except
        if isinstance(node, ast.ExceptHandler):
            if node.type is None:
                bugs.append({
                    "line": node.lineno,
                    "type": "Bare Exception",
                    "severity": "Medium",
                    "message": "Bare except block detected."
                })

    return bugs
