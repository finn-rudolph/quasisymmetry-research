"""Parse expanded polynomial text (Singular with short=0, or sympy/flint str with ^ or **) into a python-flint
fmpq_mpoly over Q in the variables VARS.  Independent of Singular: plain string handling and flint arithmetic."""
import re
import flint

VARS = ("u", "v", "z", "r")
CTX = flint.fmpq_mpoly_ctx.get(VARS, "degrevlex")
_TERM = re.compile(r"\s*([+-]?)\s*([^+-]+)")


def parse(text, ctx=CTX):
    """Expanded polynomial text -> fmpq_mpoly.  Terms are c*m1^e1*m2*...; c an integer or a fraction."""
    names = ctx.names()
    idx = {n: i for i, n in enumerate(names)}
    s = text.replace("**", "^").replace(" ", "").replace("\n", "")
    if s in ("", "0"):
        return ctx.from_dict({})
    # split into terms at top-level + and - (no parentheses or exponent signs occur in expanded output)
    terms = re.findall(r"[+-]?[^+-]+", s)
    d = {}
    for t in terms:
        sign = -1 if t.startswith("-") else 1
        t = t.lstrip("+-")
        coef = flint.fmpq(sign)
        exps = [0] * len(names)
        for f in t.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                num, _, den = f.partition("/")
                coef *= flint.fmpq(int(num), int(den) if den else 1)
            else:
                base, _, e = f.partition("^")
                if base not in idx:
                    raise ValueError("unknown factor %r in term %r" % (f, t))
                exps[idx[base]] += int(e) if e else 1
        key = tuple(exps)
        d[key] = d.get(key, flint.fmpq(0)) + coef
    return ctx.from_dict({k: c for k, c in d.items() if c != 0})
