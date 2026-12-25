#!/usr/bin/env python3
"""Compare readme.md and docs/ with the source and the tests of quebra_frases.

    python3 docs/check_examples.py

The package is not imported: the source and the tests are read as syntax
trees. Exits 1 when a page differs.
"""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PAGES = [ROOT / "readme.md", *sorted(DOCS.glob("*.md"))]
MODULES = ["tokenization", "chunks", "tokens", "list_utils"]

errors = []


def parse(path):
    return ast.parse(path.read_text(encoding="utf-8"))


SOURCE = {name: parse(ROOT / "quebra_frases" / f"{name}.py") for name in MODULES}
FUNCTIONS = {node.name: node.args
             for tree in SOURCE.values() for node in tree.body
             if isinstance(node, ast.FunctionDef) and not node.name.startswith("_")}


class Call:
    def __init__(self, name, args, kwargs):
        params = [a.arg for a in FUNCTIONS[name].args]
        defaults = [ast.literal_eval(d) for d in FUNCTIONS[name].defaults]
        bound = dict(zip(params[len(params) - len(defaults):], defaults))
        bound.update(zip(params, args))
        bound.update(kwargs)
        self.key = name + canon([bound.get(p) for p in params])


class Unknown(Exception):
    pass


def canon(value):
    if isinstance(value, set):
        return "{" + ",".join(sorted(map(canon, value))) + "}"
    if isinstance(value, list):
        return "[" + ",".join(map(canon, value)) + "]"
    if isinstance(value, tuple):
        return "(" + ",".join(map(canon, value)) + ")"
    return repr(value)


def evaluate(node, env):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.List):
        return [evaluate(e, env) for e in node.elts]
    if isinstance(node, ast.Tuple):
        return tuple(evaluate(e, env) for e in node.elts)
    if isinstance(node, ast.Set):
        return {evaluate(e, env) for e in node.elts}
    if isinstance(node, ast.Dict):
        return {evaluate(k, env): evaluate(v, env) for k, v in zip(node.keys, node.values)}
    if isinstance(node, ast.Name) and node.id in env:
        return env[node.id]
    if isinstance(node, ast.JoinedStr):
        return "".join(str(evaluate(v.value if isinstance(v, ast.FormattedValue) else v, env))
                       for v in node.values)
    if isinstance(node, ast.Call):
        func = node.func
        if isinstance(func, ast.Name) and func.id in FUNCTIONS:
            return Call(func.id, [evaluate(a, env) for a in node.args],
                        {k.arg: evaluate(k.value, env) for k in node.keywords})
        if isinstance(func, ast.Name) and func.id == "iter":
            return evaluate(node.args[0], env)
        if isinstance(func, ast.Attribute) and func.attr == "items":
            return list(evaluate(func.value, env).items())
    raise Unknown


def walk_test(body, env, facts):
    """Collect each call and the result that an assertEqual states for it."""
    for stmt in body:
        if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name):
            try:
                env[stmt.targets[0].id] = evaluate(stmt.value, env)
            except Unknown:
                env.pop(stmt.targets[0].id, None)
        elif isinstance(stmt, ast.With):
            walk_test(stmt.body, env, facts)
        elif isinstance(stmt, ast.For):
            try:
                items = evaluate(stmt.iter, env)
            except Unknown:
                continue
            if isinstance(items, Call):
                continue
            for item in items:
                target = stmt.target
                if isinstance(target, ast.Name):
                    env[target.id] = item
                else:
                    env.update((t.id, v) for t, v in zip(target.elts, item))
                walk_test(stmt.body, env, facts)
        elif (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call)
              and getattr(stmt.value.func, "attr", "") == "assertEqual"):
            try:
                got, want = (evaluate(a, env) for a in stmt.value.args[:2])
            except Unknown:
                continue
            if isinstance(got, Call) and not isinstance(want, Call):
                facts[got.key] = want


def test_facts():
    facts = {}
    for path in sorted((ROOT / "test").glob("test_*.py")):
        tree = parse(path)
        module_env = {}
        walk_test([s for s in tree.body if isinstance(s, ast.Assign)], module_env, facts)
        for cls in (n for n in tree.body if isinstance(n, ast.ClassDef)):
            for func in (n for n in cls.body if isinstance(n, ast.FunctionDef)):
                walk_test(func.body, dict(module_env), facts)
    return facts


def examples(text):
    """Yield (source, printed output) for each `>>>` example of a page."""
    for block in re.findall(r"^```python\n(.*?)^```", text, re.M | re.S):
        source, output = [], []
        for line in block.split("\n") + [""]:
            if line.startswith("... "):
                source.append(line[4:])
                continue
            if source and (line.startswith(">>> ") or not line.strip()):
                yield "\n".join(source), "".join(output)
                source, output = [], []
            if line.startswith(">>> "):
                source.append(line[4:])
            elif line.strip():
                output.append(line)


def check_examples(page, text, facts):
    env, count = {}, 0
    for source, output in examples(text):
        stmt = ast.parse(source).body[0]
        if isinstance(stmt, ast.ImportFrom):
            for alias in stmt.names:
                if alias.name not in FUNCTIONS:
                    errors.append(f"{page}: import of unknown name {alias.name}")
            continue
        if isinstance(stmt, ast.Assign):
            env[stmt.targets[0].id] = evaluate(stmt.value, env)
            continue
        count += 1
        node, in_sorted = stmt.value, False
        if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "sorted":
            node, in_sorted = node.args[0], True
        try:
            want = facts[evaluate(node, env).key]
            printed = ast.literal_eval(output)
        except (Unknown, KeyError, AttributeError, SyntaxError, ValueError):
            errors.append(f"{page}: no test gives the result of {source}")
            continue
        if in_sorted:
            want = sorted(want)
        if canon(want) != canon(printed):
            errors.append(f"{page}: {source} shows {output}, the test says {want!r}")
        elif not isinstance(want, set) and "".join(output.split()) != "".join(repr(want).split()):
            errors.append(f"{page}: {source} does not print as {want!r}")
    return count


def signature(name):
    args = FUNCTIONS[name]
    first_default = len(args.args) - len(args.defaults)
    parts = [a.arg if i < first_default else
             f"{a.arg}={ast.literal_eval(args.defaults[i - first_default])!r}"
             for i, a in enumerate(args.args)]
    return f"{name}({', '.join(parts)})"


def assigned(tree, name):
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == name:
            return node.value
    raise KeyError(name)


def check_tables(pages):
    rows = 0
    for page, text in pages.items():
        for name, params in re.findall(r"^\| `(\w+)\((.*?)\)` \|", text, re.M):
            rows += 1
            if name not in FUNCTIONS or f"{name}({params})" != signature(name):
                errors.append(f"{page}: table row {name}({params}) differs from the source")
    listed = set(re.findall(r"^\| `(\w+)\(", pages["api.md"], re.M))
    for name in sorted(set(FUNCTIONS) - listed):
        errors.append(f"api.md: no row for {name}")
    print(f"compared {rows} function table rows with {len(FUNCTIONS)} public functions")

    page = pages["sentence-boundaries.md"]
    tokenization = SOURCE["tokenization"]
    for name in ("_CAPITAL_ABBREVIATIONS", "_ABBREVIATIONS", "_UNITS"):
        code = ast.literal_eval(assigned(tokenization, name))
        if name == "_UNITS":
            table = page.split("| Symbols | Source the code cites |")[1].split("\n\n")[0]
            doc = {s for row in re.findall(r"^\| ([^|-][^|]*) \|", table, re.M)
                   for s in row.split(", ")}
        else:
            found = re.search(rf"The list is `{name}`: (.*?)\.(?= |\n)", page)
            doc = set(found.group(1).split(", ")) if found else set()
        if doc != code:
            errors.append(f"sentence-boundaries.md: {name} differs: {sorted(doc ^ code)}")
        print(f"compared {len(code)} entries of {name}")

    pattern = "".join(n.value for n in ast.walk(assigned(tokenization, "_SENTENCE_SPLIT_CANDIDATE"))
                      if isinstance(n, ast.Constant) and isinstance(n.value, str))
    marks = re.search(r"\(\?<=\[([^\]]+)\]", pattern).group(1)
    if f"`{marks}`" not in page:
        errors.append(f"sentence-boundaries.md: the marks that need no space are {marks}")
    print(f"compared {len(marks)} sentence marks that need no space")


def check_timings(pages):
    lines = (DOCS / "figures" / "timings.tsv").read_text(encoding="utf-8").splitlines()[1:]
    data = {(name, int(length)): float(ms)
            for name, length, ms in (line.split("\t") for line in lines)}
    names = ["sentence", "word", "empty_space", "paragraph"]
    for length, digits in ((1_000, 2), (1_000_000, 3)):
        values = ", ".join(f"{n} {data[n + '_tokenize', length]:.{digits}g}" for n in names)
        wanted = f"At {length:,} characters: {values}."
        if wanted not in pages["performance.md"]:
            errors.append(f"performance.md: the figure text must say: {wanted}")
    steps = [data[name, length * 10] / data[name, length]
             for name, length in data if (name, length * 10) in data]
    grows = {n: data[n + "_tokenize", 1_000_000] / data[n + "_tokenize", 1_000] for n in names}
    wanted = f"the time rises by a factor of about {min(steps):.0f} to {max(steps):.0f}."
    if wanted not in pages["performance.md"]:
        errors.append(f"performance.md: the caption must say: {wanted}")
    wanted = f"the time of empty_space grows about {round(grows['empty_space'], -1):,.0f} times."
    if wanted not in pages["performance.md"]:
        errors.append(f"performance.md: the caption must say: {wanted}")
    for name in ("sentence", "word", "paragraph"):
        if not 900 <= grows[name] < 1000:
            errors.append(f"performance.md: {name} grows {grows[name]:.0f} times, not a little less than 1,000")
    headline = f"the sentence splitter takes {data['sentence_tokenize', 1_000_000]:.3g} ms"
    if headline not in pages["index.md"]:
        errors.append(f"index.md: the headline must say: {headline}")
    print(f"compared the figure text, the caption and the headline with {len(data)} timings")


def check_index(pages):
    listed = set(re.findall(r"^\| \[[^\]]*\]\(([\w-]+\.md)\)", pages["index.md"], re.M))
    present = set(pages) - {"index.md", "readme.md"}
    if listed != present:
        errors.append(f"index.md: page table differs: {sorted(listed ^ present)}")
    print(f"compared the index table with {len(present)} pages")


def main():
    pages = {p.name: p.read_text(encoding="utf-8") for p in PAGES}
    facts = test_facts()
    count = sum(check_examples(name, text, facts) for name, text in pages.items())
    print(f"compared {count} examples with {len(facts)} results that the tests assert")
    check_tables(pages)
    check_timings(pages)
    check_index(pages)
    for error in errors:
        print("DIFF", error)
    print(f"pages: {len(pages)}, differences: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
