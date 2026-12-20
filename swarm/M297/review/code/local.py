"""M297. Expansion and greedy triangular elimination at a divergent full-speed end.

expand(N, pairs) builds Riccati and the six P5 rows Q,C,M,N,A,B in the chart of series.py.
pairs: dict name -> (growth s, list of t-coefficients of (value * t^s)) using ring generators.
elim() solves, in order of t-order, each equation for an unknown with a unit coefficient.
"""
import sys, time
sys.path.insert(0, "swarm/M297/review/code")
from series import Series, build_chart, evaluate, table, WEIGHT
from flint import fmpq_mpoly_ctx, fmpq

PROF = "b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I2 I4 pp pp2".split()
OSC = "a b c d a3 b3 c3 d3".split()


def make_ring(N, extra=()):
    unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"]
    vars_ = ["j", "T", "n", "h"] + list(extra) + PROF + unk
    R = fmpq_mpoly_ctx.get(vars_)
    return R, dict(zip(vars_, R.gens()))


def expand(R, G, N, pairs=None, rows="QCMNAB", fixed=None, shift=0, verbose=True):
    """pairs: name -> (s, [coefficients]) ; fixed: name -> ring element replacing a profile."""
    pairs = pairs or {}
    fixed = fixed or {}
    j, T, n, h = G["j"], G["T"], G["n"], G["h"]
    S = Series(R, N, [j * j + 1, n * h - 1])
    X = [R.constant(1)] + [G[f"X{i}"] for i in range(1, N + 1)]
    U = [R.constant(0)] + [G[f"U{i}"] for i in range(1, N + 1)]
    V = [T] + [G[f"V{i}"] for i in range(1, N + 1)]
    Z, Ui, Vi, alpha = build_chart(S, X, U, V)
    H = S.shift(Z, 1)
    Zpow = [S.const(1)]
    for i in range(14):
        Zpow.append(S.mul(Zpow[-1], Z))
    H2 = S.mul(H, H)
    ric = S.add(S.add(S.d(X), S.scal(-1, S.mul(X, X))), S.const(1))
    ric = S.add(ric, S.scal(-1, S.mul(H2, H2)))
    ric = S.add(ric, S.scal(2 * h, S.mul(H, V)))
    mp = {"x": S.scal(j * n, X), "nu": S.const(n), "ni": S.const(h)}
    for i in range(8):
        mp[f"P{i}"] = S.scal((j * n) ** (i + 1), Ui[i])
        mp[f"T{i}"] = S.scal((j * n) ** i, Vi[i])
    for s in PROF:
        mp[s] = S.const(fixed.get(s, G[s]))
    growth = {}
    for s in OSC:
        if s in pairs:
            sg, co = pairs[s]
            growth[s] = sg
            mp[s] = [S.red(R.constant(0) + c) for c in co] + [S.zero] * (N + 1 - len(co))
            mp[s] = mp[s][: N + 1]
        else:
            mp[s] = None
    eqs = {"R": ric}
    tab = table()
    for s in rows:
        t0 = time.time()
        eqs[s] = evaluate(S, tab[s], WEIGHT[s], mp, Zpow, shift=shift, growth=growth)
        if verbose:
            print(s, "evaluated %.1fs" % (time.time() - t0), [len(c) for c in eqs[s]], flush=True)
    return S, eqs


def is_unit(c):
    """A single term in j,n,h only, with nonzero rational coefficient."""
    if len(c) != 1:
        return False
    names = c.context().names()
    for nm, d in zip(names, c.degrees()):
        if d and nm not in ("j", "n", "h"):
            return False
    return True


def inverse_unit(c, G):
    (mono, co), = c.to_dict().items()
    names = c.context().names()
    inv = c.context().constant(1 / co)
    for nm, d in zip(names, mono):
        if not d:
            continue
        if nm == "j":
            inv *= (-G["j"]) ** d
        elif nm == "n":
            inv *= G["h"] ** d
        elif nm == "h":
            inv *= G["n"] ** d
    return inv


def elim(R, G, eqlist, prefer, S, log=print, protect=()):
    """eqlist: list of (label, poly). prefer: function(label, poly) -> ordered candidate variable names.

    Returns (solutions dict name->poly, residual list of (label, poly))."""
    names = R.names()
    sol = {}
    residual = []
    work = [(lab, S.red(p)) for lab, p in eqlist]

    def substitute(p, var, val):
        args = [G[nm] for nm in names]
        args[names.index(var)] = val
        return S.red(p.compose(*args))

    pending = list(work)
    while pending:
        lab, p = pending.pop(0)
        if not p:
            continue
        done = False
        for var in prefer(lab, p):
            if var in protect:
                continue
            dg = p.degrees()[names.index(var)]
            if dg != 1:
                continue
            c = p.derivative(var)
            if not is_unit(c):
                continue
            val = S.red(-(p - c * G[var]) * inverse_unit(c, G))
            sol[var] = val
            log(f"  {lab}: solve {var} ({len(val)} terms)")
            pending = [(l2, substitute(q, var, val)) for l2, q in pending]
            residual = [(l2, substitute(q, var, val)) for l2, q in residual]
            for k in list(sol):
                if k != var:
                    sol[k] = substitute(sol[k], var, val)
            done = True
            break
        if not done:
            residual.append((lab, p))
            log(f"  {lab}: residual ({len(p)} terms) vars={[nm for nm,d in zip(names,p.degrees()) if d]}")
    residual = [(l, q) for l, q in residual if q]
    return sol, residual


def elim_guarded(R, G, eqlist, prefer, S, log=print, base=("j", "T", "n", "h"), maxterms=200000):
    """Greedy elimination over Q[j,T,n,h]: an equation linear in a variable whose coefficient c involves only
    the base variables is solved by pseudo-substitution (multiply by c^e).  Every non-unit c is recorded as a guard
    (c != 0 is assumed from then on).  Powers of guards are divided out of later equations (exactly)."""
    names = R.names()
    bidx = [names.index(b) for b in base]
    guards = []
    sol = {}
    residual = []

    def only_base(c):
        return all(d == 0 for i, d in enumerate(c.degrees()) if i not in bidx)

    def content(q):
        groups = {}
        for mono, co in q.to_dict().items():
            key = tuple(d if i not in bidx else 0 for i, d in enumerate(mono))
            m = tuple(d if i in bidx else 0 for i, d in enumerate(mono))
            groups.setdefault(key, {})[m] = co
        g = None
        for key, dct in groups.items():
            f = R.from_dict(dct)
            g = f if g is None else g.gcd(f)
            if g.is_one() if hasattr(g, "is_one") else (g == 1):
                break
        return g

    def strip(q):
        if not q:
            return q
        g = content(q)
        if g is not None and len(g) > 0 and not only_unitlike(g):
            q2, rr = divmod(q, g)
            if not rr:
                for fac, _ in g.factor()[1]:
                    if not only_unitlike(fac) and all(fac != h for h in guards):
                        guards.append(fac)
                        log(f"    content guard {str(fac)[:200]}")
                q = S.red(q2)
        return q

    def only_unitlike(c):
        return all(d == 0 or names[i] in ("n", "h") for i, d in enumerate(c.degrees())) or is_unit(c)

    def psub(q, var, r, c):
        i = names.index(var)
        e = q.degrees()[i]
        if e == 0:
            return q
        # coefficients of q in var
        coeffs = [R.constant(0)] * (e + 1)
        for mono, co in q.to_dict().items():
            k = mono[i]
            m = list(mono)
            m[i] = 0
            coeffs[k] += R.from_dict({tuple(m): co})
        out = R.constant(0)
        mr = S.red(-r)
        powr = [R.constant(1)]
        for k in range(e):
            powr.append(S.red(powr[-1] * mr))
        powc = [R.constant(1)]
        for k in range(e):
            powc.append(S.red(powc[-1] * c))
        for k in range(e + 1):
            if coeffs[k]:
                out += S.red(coeffs[k] * powr[k] * powc[e - k])
        return strip(S.red(out))

    pending = [(lab, strip(S.red(p))) for lab, p in eqlist]
    while pending:
        lab, p = pending.pop(0)
        if not p:
            continue
        if only_base(p):
            residual.append((lab, p))
            log(f"  {lab}: base-only condition ({len(p)} terms): {str(p)[:300]}")
            continue
        done = False
        for var in prefer(lab, p):
            i = names.index(var)
            if p.degrees()[i] != 1:
                continue
            c = p.derivative(var)
            if not only_base(c):
                continue
            r = S.red(p - c * G[var])
            if is_unit(c):
                val = S.red(-r * inverse_unit(c, G))
                sol[var] = (val, None)
                pending = [(l2, strip(S.red(q.compose(*[val if nm == var else G[nm] for nm in names]))))
                           for l2, q in pending]
                residual = [(l2, strip(S.red(q.compose(*[val if nm == var else G[nm] for nm in names]))))
                            for l2, q in residual]
                log(f"  {lab}: solve {var} (unit)")
            else:
                for fac, _ in c.factor()[1]:
                    if not only_unitlike(fac) and all(fac != h for h in guards):
                        guards.append(fac)
                sol[var] = (S.red(-r), c)
                log(f"  {lab}: solve {var} with guard {str(c)[:200]}")
                pending = [(l2, psub(q, var, r, c)) for l2, q in pending]
                residual = [(l2, psub(q, var, r, c)) for l2, q in residual]
            big = max([len(q) for _, q in pending] + [0])
            if big > maxterms:
                raise RuntimeError("expression swell %d" % big)
            done = True
            break
        if not done:
            residual.append((lab, p))
            log(f"  {lab}: residual ({len(p)} terms) vars={[nm for nm, d in zip(names, p.degrees()) if d]}")
    residual = [(l, q) for l, q in residual if q]
    return sol, residual, guards
