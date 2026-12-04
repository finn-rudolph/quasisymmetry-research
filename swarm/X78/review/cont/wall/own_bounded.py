"""Continuation referee: own recomputation of the polynomial-log jet certificates of X78 bounded_logs.py
(bounded_speed_divisor.md, "Ordinary polynomial-log jets give the final contradiction").

Bounded spin, stationary centre X = h_F = 1, speed R = 1 or 2, from the raw rows with the referee's Frenet
dictionary (own_engine.py): K0=Kb0=1/T, u0=ub0=T, g0=(x+bT^2)/T, gb0=(x-bT^2)/T, Q0=(S+Y)/2, Qb0=(S-Y)/2,
S = x - l/2, Y = (z + bT^2)/2, Q_{j+1} = (D + 2(bT^2-Y))Q_j, Qb_{j+1} = (D - 2(bT^2-Y))Qb_j, D = -(l/2)E,
E T = T, E v = 1 (v = log T up to a constant; the lane's Lambda = 2v).
Ansatz (T^2 = u): x = 1 + sum_j X_j(v) T^{2j}, l = R + sum_j L_j(v) T^{2j}, z = Z_0(v) + sum_j Z_j(v) T^{2j}, all
coefficients free unknowns with the log degrees of the proof; the slope D x = 1 - x^2 + b T^2 z is imposed as
equations (not solved). Rows: C3, L4_W11, W30, W31, H30, H31, H40, H41; every coefficient of T from the nominal
minimum up to 2*order beyond it (exact for this ansatz), split by powers of v.
Guards: nonaffine: b * (log coefficient of x at the resonance j*=2/R) * y = 1 (nonzero resonant log force);
affine (R=2, order 1): Z_0 = z00 + zlin v with b * zlin * y = 1.
"""
import sys, time, argparse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, __import__('os').environ.get('WT', '.') + '')
from flint import fmpq, fmpq_mpoly_ctx
from own_engine import load_raw, polarized, Engine, Series as Series_, evaluate, PROF
from qslib import singular

ROWS = ("C3", "L4_W11", "W30", "W31", "H30", "H31", "H40", "H41")


def make_bounded(R, order, affine, extra=0):
    jstar = 2 // R

    def deg(stem, j):
        if affine:
            return 2 * j + (1 if stem == 'z' else 0)
        return j // jstar
    names = ["b", "v", "z00"] + (["zlin"] if affine else [])
    for j in range(1, order + 1):
        for stem in ("x", "l", "z"):
            names += [f"{stem}{j}_{d}" for d in range(deg(stem, j) + 1)]
    names += PROF
    Rg = fmpq_mpoly_ctx.get(tuple(names))
    G = dict(zip(names, Rg.gens()))
    zero, one = Rg.constant(0), Rg.constant(1)
    N = 2 * order + 1 + extra  # rows are read at face .. face + 2*order <= N (exact: see face_bounded)
    eng = Engine(names, N, zero, one)
    iv = names.index("v")

    def E(s):
        return Series_(s.m, [((s.m + i) * c + c.derivative(iv)) if c else zero for i, c in enumerate(s.c)])

    def ser(c0, stem):
        cs = [c0]
        for j in range(1, order + 1):
            cs += [zero, sum((G[f"{stem}{j}_{d}"] * G["v"]**d for d in range(deg(stem, j) + 1)), zero)]
        return eng.S(0, cs)
    z0 = G["z00"] + (G["zlin"] * G["v"] if affine else zero)
    x, l, z = ser(one, "x"), ser(one * R, "l"), ser(z0, "z")
    T, iT, T2 = eng.S(1, [one]), eng.S(-1, [one]), eng.S(2, [one])
    b = G["b"]
    mhalf_l = eng.scal(l, fmpq(-1, 2))

    def D(s):
        return eng.mul(mhalf_l, E(s))
    S_ = eng.add(x, eng.scal(l, fmpq(1, 2)), -1)
    Y = eng.scal(eng.add(z, eng.scal(T2, b)), fmpq(1, 2))
    spn = eng.add(eng.scal(T2, b), Y, -1)
    val = {"K0": iT, "Kb0": iT, "u0": T, "ub0": T,
           "g0": eng.mul(eng.add(x, eng.scal(T2, b)), iT), "gb0": eng.mul(eng.add(x, eng.scal(T2, b), -1), iT)}
    q = eng.scal(eng.add(S_, Y), fmpq(1, 2))
    qb = eng.scal(eng.add(S_, Y, -1), fmpq(1, 2))
    for j in range(8):
        val[f"Q{j}"], val[f"Qb{j}"] = q, qb
        q = eng.add(D(q), eng.scal(eng.mul(spn, q), 2))
        qb = eng.add(D(qb), eng.scal(eng.mul(spn, qb), -2))
    prof = {p: G[p] for p in PROF}
    prof["hF"] = one
    slope = eng.add(D(x), eng.add(eng.add(eng.S(0, [one]), eng.mul(x, x), -1), eng.scal(eng.mul(T2, z), b)), -1)
    if affine:
        guard = G["b"] * G["zlin"]
    else:
        guard = G["b"] * G[f"x{jstar}_1"]
    return dict(R=Rg, G=G, eng=eng, val=val, prof=prof, slope=slope, guard=guard, iv=iv, names=names)


def face_bounded(raw, pol, N=8):
    """Generic-jet face index of each row in the bounded-spin normalization: exact x, l-jets, z-jets,
    D x = h - x^2 + b T^2 z0, D l_k = l_{k+1}, D z_k = z_{k+1}, D T = -l0 T/2."""
    names = ["x", "b", "h"] + [f"l{k}" for k in range(9)] + [f"z{k}" for k in range(9)] + PROF
    Rg = fmpq_mpoly_ctx.get(tuple(names))
    G = dict(zip(names, Rg.gens()))
    zero, one = Rg.constant(0), Rg.constant(1)
    eng = Engine(names, N, zero, one)
    ix = names.index("x")
    x, b, h, l0 = G["x"], G["b"], G["h"], G["l0"]

    def Dc(c):
        d0 = zero
        for k in range(8):
            for st in ("l", "z"):
                dc = c.derivative(names.index(f"{st}{k}"))
                if dc:
                    d0 += dc * G[f"{st}{k+1}"]
        cx = c.derivative(ix)
        d0 += cx * (h - x * x)
        return eng.S(0, [d0, zero, cx * b * G["z0"]])

    def D(s):
        out = eng.S(s.m, [])
        for i, c in enumerate(s.c):
            if not c:
                continue
            dc = Dc(c)
            dc.m = s.m + i
            out = eng.add(out, dc)
            out = eng.add(out, eng.S(s.m + i, [-(s.m + i) * c * l0 / 2]))
        return out
    T, iT, T2 = eng.S(1, [one]), eng.S(-1, [one]), eng.S(2, [one])
    xs, ls, zs = eng.S(0, [x]), eng.S(0, [l0]), eng.S(0, [G["z0"]])
    S_ = eng.add(xs, eng.scal(ls, fmpq(1, 2)), -1)
    Y = eng.scal(eng.add(zs, eng.scal(T2, b)), fmpq(1, 2))
    spn = eng.add(eng.scal(T2, b), Y, -1)
    val = {"K0": iT, "Kb0": iT, "u0": T, "ub0": T,
           "g0": eng.mul(eng.add(xs, eng.scal(T2, b)), iT), "gb0": eng.mul(eng.add(xs, eng.scal(T2, b), -1), iT)}
    q = eng.scal(eng.add(S_, Y), fmpq(1, 2))
    qb = eng.scal(eng.add(S_, Y, -1), fmpq(1, 2))
    for j in range(8):
        val[f"Q{j}"], val[f"Qb{j}"] = q, qb
        q = eng.add(D(q), eng.scal(eng.mul(spn, q), 2))
        qb = eng.add(D(qb), eng.scal(eng.mul(spn, qb), -2))
    prof = {p: G[p] for p in PROF}
    prof["hF"] = h
    ctx = dict(eng=eng, val=val, prof=prof)
    out = {}
    for key in ROWS:
        s = evaluate(ctx, raw, pol[key])
        out[key] = (s.m, next(i for i, c in enumerate(s.c) if c))
    return out


def split(Rg, iv, c):
    out = {}
    for ex, q in c.to_dict().items():
        out.setdefault(ex[iv], {})[ex[:iv] + (0,) + ex[iv + 1:]] = q
    return {d: Rg.from_dict(t) for d, t in out.items()}


def run(R, order, affine, timeout):
    raw = load_raw()
    pol = polarized(raw)
    F = face_bounded(raw, pol)
    print('generic-jet faces (nominal, face index):', F, flush=True)
    ctx = make_bounded(R, order, affine, extra=max(k for _, k in F.values()))
    Rg, iv = ctx["R"], ctx["iv"]
    eqs = {}
    for key in ROWS:
        s = evaluate(ctx, raw, pol[key])
        m, k = F[key]
        assert s.m == m and all(not c for c in s.c[:k]), key
        first = next((i for i, c in enumerate(s.c) if c), None)
        nz = []
        for i in range(k, k + 2 * order + 1):
            c = s.c[i]
            if not c:
                continue
            nz.append(i)
            for d, p in split(Rg, iv, c).items():
                if p:
                    eqs[key, i, d] = p
        print(key, 'nominal', s.m, 'face', k, 'first nonzero on the ansatz', first, 'nonzero offsets used', nz, flush=True)
    sl = ctx["slope"]
    assert sl.m == 0 and not sl.c[0]
    for i in range(1, 2 * order + 1):
        c = sl.c[i]
        if c:
            for d, p in split(Rg, iv, c).items():
                if p:
                    eqs['slope', i, d] = p
    polys = list(eqs.values())
    names = Rg.names()
    used = [names[i] for i in range(len(names)) if any(p.degrees()[i] > 0 for p in polys)]
    gvars = [names[i] for i in range(len(names)) if ctx["guard"].degrees()[i] > 0]
    vs = used + [v for v in gvars if v not in used] + ['y']
    print('equations', len(polys), 'variables', vs, 'guard', ctx["guard"], flush=True)
    body = singular.ring(0, vs) + '\n'
    body += 'ideal I=' + ','.join(str(p) for p in polys) + ',' + str(ctx["guard"]) + '*y-1;\n'
    body += 'option(redSB); ideal G=std(I);\n'
    body += singular.emit('dim', 'dim(G)') + '\n' + singular.emit('size', 'size(G)') + '\n'
    body += 'if(reduce(1,G)==0){ideal one=1; matrix Lf=lift(I,one); matrix pr=matrix(I)*Lf;' + singular.emit('unitlift', 'pr[1,1]==1') + '}\n'
    body += 'short=0; int i; for(i=1;i<=size(G) && i<=8;i++){print("BASIS "+string(G[i]));}\n'
    out = singular.run(body, timeout=timeout, max_rss_gb=1.8)
    print(f'R={R} order={order} affine={affine}', out.summary(), out.values, flush=True)
    if not out.ok:
        print(out.error_lines[:6])
        raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith('BASIS'):
            print(line[:400], flush=True)


if __name__ == '__main__':
    t0 = time.time()
    ap = argparse.ArgumentParser()
    ap.add_argument('R', type=int, choices=(1, 2))
    ap.add_argument('order', type=int)
    ap.add_argument('--affine', action='store_true')
    ap.add_argument('--time', type=int, default=500)
    a = ap.parse_args()
    run(a.R, a.order, a.affine, a.time)
    print('time %.1f s' % (time.time() - t0))
    print('EXIT 0')
