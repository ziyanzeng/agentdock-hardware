"""Small parser for inspecting and composing local KiCad S-expression files."""
import re
import json

class Atom(str):
    pass

def parse(text):
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+', text)
    root, stack = [], []
    out = root
    for tok in tokens:
        if tok == '(':
            item = []
            out.append(item)
            stack.append(out)
            out = item
        elif tok == ')':
            out = stack.pop()
        elif tok.startswith('"'):
            out.append(json.loads(tok))
        else:
            try:
                out.append(float(tok) if '.' in tok else int(tok))
            except ValueError:
                out.append(Atom(tok))
    return root[0]

def dump(obj):
    if isinstance(obj, list):
        return '(' + ' '.join(dump(x) for x in obj) + ')'
    if isinstance(obj, Atom):
        return str(obj)
    if isinstance(obj, str):
        return json.dumps(obj, ensure_ascii=False)
    return str(obj)

def fields(obj, name):
    return [x for x in obj if isinstance(x, list) and x and x[0] == name]

def field(obj, name, default=None):
    return next(iter(fields(obj, name)), default)
