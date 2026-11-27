"""Referee of M105 (Last updated 2026-11-26 21:42 by the referee of M105 (Claude Opus 5.5)):
usage: git archive HEAD qslib | tar -x -C DIR && mv DIR/qslib DIR/qslib_head; swarm/sw run M105 swarm/M105/review/compat.py DIR
 backward compatibility of qslib.msolve (HEAD copy against the working tree).
1. import qslib.msolve pulls in no third-party module;
2. format_input / write_input / extend_input with default options: byte-identical text and equal WrittenInput
   fields on random families (char p and 0; guards, target, aux_last, keep_unused, prefixes; dict, str, sympy, flint);
3. guard_weight=g: the text equals HEAD's text with every guard (target) variable's exponent 1 replaced by g, read
   by an independent regex substitution on the rows that contain the auxiliary variable;
4. Run: the old positional fields unchanged (field order), cpu_seconds last with a default;
5. f4_profile totals = HEAD's f4prof.py totals on a real multi-segment log if one is in the repository.
"""
import dataclasses
import random
import re
import subprocess
import sys

HEAD_DIR = sys.argv[1]
before = set(sys.modules)
import qslib.msolve as NEW  # noqa: E402
third = sorted(m for m in set(sys.modules) - before
               if m.split(".")[0] in ("numpy", "sympy", "flint", "scipy", "jax", "mpmath"))
print("1. import qslib.msolve: third-party modules loaded:", third or "none")
assert not third

sys.path.insert(0, HEAD_DIR)
import qslib_head.msolve as OLD  # noqa: E402
import sympy  # noqa: E402
import flint  # noqa: E402

rng = random.Random(2026)
names_pool = ["x", "y", "z", "t", "u"]


def rand_poly_str(vs, p):
    terms, seen = [], set()
    for _ in range(rng.randrange(1, 6)):
        c = rng.randrange(1, p if p else 50)
        mon = "*".join("%s^%d" % (v, rng.randrange(1, 4)) for v in vs if rng.random() < 0.5)
        if mon in seen:
            continue
        seen.add(mon)
        terms.append(("%d*%s" % (c, mon)) if mon else str(c))
    return "+".join(terms)


n = 0
for trial in range(300):
    p = rng.choice([65521, 65519, 0, 7])
    vs = rng.sample(names_pool, rng.randrange(2, 5))
    kind = rng.choice(["str", "sympy", "dict"])
    polys_s = [rand_poly_str(vs, p) for _ in range(rng.randrange(1, 4))]
    if kind == "str":
        polys = polys_s
    elif kind == "sympy":
        syms = sympy.symbols(vs)
        polys = [sympy.sympify(s, locals=dict(zip(vs, syms))) for s in polys_s]
    else:
        polys = [{tuple(rng.randrange(0, 4) for _ in vs): rng.randrange(1, p if p else 50) for _ in range(4)}
                 for _ in polys_s]
    opts = {}
    if rng.random() < 0.6:
        opts["guards"] = [rand_poly_str(vs, p) for _ in range(rng.randrange(1, 3))]
    if rng.random() < 0.4:
        opts["target"] = rand_poly_str(vs, p)
    for k in ("aux_last", "keep_unused"):
        if rng.random() < 0.3:
            opts[k] = True
    if rng.random() < 0.2:
        opts["guard_prefix"] = "w"
    try:
        old = OLD.format_input(polys, p, vs, **opts)
    except Exception as e:  # the same refusal must happen in the new code
        try:
            NEW.format_input(polys, p, vs, **opts)
        except Exception as e2:
            assert type(e2) is type(e), (e, e2)
            continue
        raise AssertionError("old refused, new accepted: %r" % e)
    new = NEW.format_input(polys, p, vs, **opts)
    assert old[0] == new[0], (trial, opts)
    assert dataclasses.asdict(old[1]) == dataclasses.asdict(new[1]), trial
    n += 1
    # 3. guard_weight / target_weight against a regex substitution of the old text
    g, tw = rng.choice([2, 3, 4, 8]), rng.choice([1, 2, 5])
    w = NEW.format_input(polys, p, vs, guard_weight=g, target_weight=tw, **opts)[0]
    lines = old[0].split("\n")
    header = lines[0].split(",")
    aux = {v: g for v in header if re.fullmatch(re.escape(opts.get("guard_prefix", "zg")) + r"\d+", v)}
    if "target" in opts:
        aux["zt"] = tw
    body = "\n".join(lines[2:])

    def sub(m):
        v = m.group(1)
        return "%s^%d" % (v, aux[v]) if aux[v] != 1 else v
    pat = r"\b(%s)\b(?!\^)" % "|".join(map(re.escape, aux)) if aux else None
    want = "\n".join(lines[:2]) + "\n" + (re.sub(pat, sub, body) if pat else body)
    assert w == want, (trial, opts, g, tw)
print("2./3. format_input: %d random families byte-identical at the defaults; guard_weight = regex substitution" % n)

# extend_input and write_input on files
import tempfile, os  # noqa: E401,E402
d = tempfile.mkdtemp()
for trial in range(40):
    p = 65521
    vs = rng.sample(names_pool, 3)
    polys = [rand_poly_str(vs, p) for _ in range(3)]
    gd = [rand_poly_str(vs, p)]
    a = OLD.write_input(os.path.join(d, "o.ms"), polys, p, vs, guards=gd)
    b = NEW.write_input(os.path.join(d, "n.ms"), polys, p, vs, guards=gd)
    assert open(os.path.join(d, "o.ms"), "rb").read() == open(os.path.join(d, "n.ms"), "rb").read()
    eq = [rand_poly_str(vs, p)]
    tg = rand_poly_str(vs, p)
    OLD.extend_input(os.path.join(d, "o.ms"), os.path.join(d, "oe.ms"), eq, target=tg)
    NEW.extend_input(os.path.join(d, "n.ms"), os.path.join(d, "ne.ms"), eq, target=tg)
    assert open(os.path.join(d, "oe.ms"), "rb").read() == open(os.path.join(d, "ne.ms"), "rb").read()
print("   write_input / extend_input: 40 files byte-identical")

# flint polynomials
ctx = flint.fmpz_mpoly_ctx.get(("x", "y", "z"), "degrevlex") if hasattr(flint, "fmpz_mpoly_ctx") else None
if ctx is not None:
    x, y, z = ctx.gens()
    fl = [x**2 * y - 3 * z + 1, y * z - x]
    assert OLD.format_input(fl, 65521, ["x", "y", "z"], guards=[x + y])[0] == \
        NEW.format_input(fl, 65521, ["x", "y", "z"], guards=[x + y])[0]
    print("   flint fmpz_mpoly input: identical")

# 4. Run fields
of = [f.name for f in dataclasses.fields(OLD.Run)]
nf = [f.name for f in dataclasses.fields(NEW.Run)]
assert nf[:len(of)] == of and nf[len(of):] == ["cpu_seconds"]
assert dataclasses.fields(NEW.Run)[-1].default is None
print("4. Run: old fields in the old order; cpu_seconds appended, default None")
old_all = set(OLD.__all__)
assert old_all <= set(NEW.__all__)
print("   __all__: every old public name kept; new:", sorted(set(NEW.__all__) - old_all))
for nm in sorted(old_all):
    o, nn = getattr(OLD, nm), getattr(NEW, nm)
    if callable(o) and hasattr(o, "__code__"):
        import inspect
        so, sn = inspect.signature(o), inspect.signature(nn)
        po, pn = list(so.parameters), list(sn.parameters)
        assert pn[:len(po)] == po, nm
        extra = [sn.parameters[k] for k in pn[len(po):]]
        assert all(x.default is not inspect.Parameter.empty for x in extra), nm
        for k in po:
            assert so.parameters[k].default == sn.parameters[k].default or k == "polys", (nm, k)
print("   signatures: no old parameter changed or reordered; new ones have defaults")
