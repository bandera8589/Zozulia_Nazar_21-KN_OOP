"""Перевірка обмежень «чистого коду» з README курсу."""
import ast
import pathlib
import sys

MAX_FILE, MAX_FUNC, MAX_LINE = 100, 20, 79
MAX_PARAMS, MAX_PUBLIC, MAX_DEPTH = 3, 10, 3
BLOCKS = (ast.If, ast.For, ast.While, ast.Try, ast.With)


def depth(node, level=0):
    """Максимальна глибина вкладеності блоків."""
    best = level
    for child in ast.iter_child_nodes(node):
        step = level + 1 if isinstance(child, BLOCKS) else level
        best = max(best, depth(child, step))
    return best


def check_function(fn, name):
    """Перевіряє довжину, параметри й вкладеність функції."""
    out = []
    length = fn.end_lineno - fn.lineno + 1
    args = [a.arg for a in fn.args.args + fn.args.kwonlyargs]
    args = [a for a in args if a not in ("self", "cls")]
    if length > MAX_FUNC:
        out.append(f"{name}:{fn.lineno} функція {fn.name}: {length} рядків")
    if len(args) > MAX_PARAMS:
        out.append(f"{name}:{fn.lineno} {fn.name}: {len(args)} параметрів")
    if depth(fn) > MAX_DEPTH:
        out.append(f"{name}:{fn.lineno} {fn.name}: вкладеність")
    return out


def check_class(cls, name):
    """Перевіряє кількість публічних методів і docstring."""
    out = []
    funcs = [n for n in cls.body if isinstance(n, ast.FunctionDef)]
    public = [f for f in funcs if not f.name.startswith("_")]
    if len(public) > MAX_PUBLIC:
        out.append(f"{name}:{cls.lineno} {cls.name}: {len(public)} методів")
    if not ast.get_docstring(cls):
        out.append(f"{name}:{cls.lineno} {cls.name}: немає docstring")
    return out


def check_file(path):
    """Перевіряє один файл."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    out = []
    if len(lines) > MAX_FILE:
        out.append(f"{path}: {len(lines)} рядків")
    for number, line in enumerate(lines, 1):
        if len(line) > MAX_LINE:
            out.append(f"{path}:{number} рядок {len(line)} символів")
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out += check_function(node, str(path))
        if isinstance(node, ast.ClassDef):
            out += check_class(node, str(path))
    return out


def main():
    """Точка входу."""
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    problems = []
    for path in sorted(root.rglob("*.py")):
        if "tools" not in path.parts:
            problems += check_file(path)
    print("\n".join(problems) or "Порушень немає")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
