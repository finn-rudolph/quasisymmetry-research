"""Verdict-5 reading referee: own recomputation of the polynomial-log jet certificates of X78 bounded_logs.py
(bounded_speed_divisor.md lines 51-67) and of their complement, X75's constant-coefficient jets (alt1_jets.py 1 3, 2 3).

Shares with the lane only the raw rows (swarm/X64/lane/polys/C3.txt, swarm/X73/brief/res_L45.json), read and
polarized by the continuation referee's loader (review/cont/wall/own_engine.py: load_raw, polarized). The Laurent
arithmetic, the Frenet dictionary and the row evaluation are written here. The dictionary was re-derived from
X64 polys/README (level 2: K' = g - 2 conj(K) Q, g' = hF K - 2 conj(g) Q, Q_j = d^jQ/ds^j) in the Frenet gauge:
  K0 = Kb0 = 1/T, u0 = ub0 = T, g0 = (x + b T^2)/T, gb0 = (x - b T^2)/T, S = x - l/2, Y = (z + b T^2)/2,
  i tau = b T^2 - Y, Q0 = (S+Y)/2, Qb0 = (S-Y)/2, Q_{j+1} = (D + 2 i tau) Q_j, Qb_{j+1} = (D - 2 i tau) Qb_j,
  D = -(l/2) E, E T = T, E v = 1 (v = log T + const; the lane's Lambda = 2v, same log degrees).
  (Check: these give D x = h_F - x^2 + 2 b t Y - b^2 t^2 = h_F - x^2 + b t z, the slope equation.)
Ansatz in u = T^2 (stationary centre X = h_F = 1, speed R = lim l):
  x = 1 + sum_{j=1..n} x_j(v) u^j, l = R + sum l_j(v) u^j, z = z_0(v) + sum z_j(v) u^j,
  every x_j, l_j, z_j a polynomial in v with free coefficients, of the degree the proof allows:
    log   : deg = floor(j / j*), j* = 2/R; z_0 = z00 constant; guard b * (v-coefficient of x_{j*}) * y = 1;
    affine: R = 2, z_0 = z00 + zlin v, deg = 2j (+1 for z); guard b * zlin * y = 1;
    const : all coefficients constant (X75's Puiseux complement); guard b * y = 1.
The slope D x = 1 - x^2 + b u z is imposed as equations (u^1..u^n, split by v-degree), not solved.
Rows C3, L4_W11, W30, W31, H30, H31, H40, H41: every T-coefficient from the generic face (free jets, computed here
with and without the slope substitution) through 2n above it, split by v-degree.
Truncation check: the window equations are recomputed with the ansatz extended to order n+1 and n+2; they must not
contain the new unknowns and must coincide with the order-n equations.
Then Singular std over Q: unit ideal, and the lift certificate I*A = 1 multiplied back.
"""
import os
import re
import sys
import time
import argparse
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
os.environ.setdefault('WT', str(REPO))
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / 'swarm/X78/review/cont/wall'))
from flint import fmpq, fmpq_mpoly_ctx  # noqa: E402
from own_engine import load_raw, polarized, PROF  # noqa: E402
from qslib import singular  # noqa: E402

ROWS = ("C3", "L4_W11", "W30", "W31", "H30", "H31", "H40", "H41")
NOMINAL = {"K0": -1, "Kb0": -1, "g0": -1, "gb0": -1, "u0": 1, "ub0": 1}


class Lau:
    """Laurent polynomials in T as {exponent: poly}, truncated above an absolute exponent cap."""

    def __init__(self, cap, zero):
        self.cap, self.zero = cap, zero

    def add(self, a, b, s=1):
        out = dict(a)
        for e, p in b.items():
            out[e] = out.get(e, self.zero) + (p if s == 1 else s * p)
        return {e: p for e, p in out.items() if p and e <= self.cap}

    def scal(self, a, s):
        return {e: s * p for e, p in a.items()}

    def mul(self, a, b, cap=None):
        cap = self.cap if cap is None else cap
        out = {}
        for ea, pa in a.items():
            for eb, pb in b.items():
                e = ea + eb
                if e <= cap:
                    out[e] = out.get(e, self.zero) + pa * pb
        return {e: p for e, p in out.items() if p}


def frenet(L, x, l, z, b, D, one):
    T, iT, T2 = {1: one}, {-1: one}, {2: one}
    S_ = L.add(x, L.scal(l, fmpq(1, 2)), -1)
    Y = L.scal(L.add(z, L.scal(T2, b)), fmpq(1, 2))
    itau = L.add(L.scal(T2, b), Y, -1)
    val = {"K0": iT, "Kb0": iT, "u0": T, "ub0": T,
           "g0": L.mul(L.add(x, L.scal(T2, b)), iT),
           "gb0": L.mul(L.add(x, L.scal(T2, b), -1), iT)}
    q = L.scal(L.add(S_, Y), fmpq(1, 2))
    qb = L.scal(L.add(S_, Y, -1), fmpq(1, 2))
    for j in range(7):
        val[f"Q{j}"], val[f"Qb{j}"] = q, qb
        if j < 6:
            q = L.add(D(q), L.scal(L.mul(itau, q), 2))
            qb = L.add(D(qb), L.scal(L.mul(itau, qb), -2))
    return val


def factor_rank(v):
    """Order of factors inside a product: exponent-lowering factors first."""
    return (0 if NOMINAL.get(v, 0) < 0 else (2 if NOMINAL.get(v, 0) > 0 else 1), v)


def row_info(raw, comb):
    groups = {}
    mrow, mneg = None, 0
    for rname, w in comb:
        for c, mon in raw[rname]:
            keys = []
            pref = []
            for v, e in mon:
                if v in PROF or v == "hF":
                    pref.append((v, e))
                else:
                    keys += [v] * e
            k = tuple(sorted(keys, key=factor_rank))
            groups.setdefault(k, []).append((c * w, tuple(pref)))
            m = sum(NOMINAL.get(v, 0) for v in k)
            mrow = m if mrow is None else min(mrow, m)
            mneg = max(mneg, sum(1 for v in k if NOMINAL.get(v, 0) < 0))
    return groups, mrow, mneg


def evaluate(L, val, prof, groups, one, top):
    """Sum over monomials, products formed along the sorted key list with a prefix stack (low memory).
    Factors inside a key come exponent-lowering first (K0, Kb0, g0, gb0, nominal -1), then Q's (0), then u0, ub0
    (+1). Values are exact through L.cap = top + (max number of lowering factors). A prefix that already contains
    all lowering factors of its key only meets factors of nominal >= 0 later, so it is truncated at top; this keeps
    every coefficient of the final products exact through top."""
    total = {}
    stack = [((), {0: one})]
    for k in sorted(groups):
        while len(stack) > 1 and stack[-1][0] != k[:len(stack[-1][0])]:
            stack.pop()
        while len(stack[-1][0]) < len(k):
            pk, pv = stack[-1]
            nk = k[:len(pk) + 1]
            cap = top if NOMINAL.get(nk[-1], 0) >= 0 else None
            stack.append((nk, L.mul(pv, val[nk[-1]], cap)))
        pref = L.zero
        for c, pr in groups[k]:
            t = one * fmpq(c.numerator, c.denominator)
            for v, e in pr:
                t = t * prof[v] ** e
            pref += t
        if pref:
            total = L.add(total, L.scal(stack[-1][1], pref))
    return total


def generic_faces(raw, pol, slope_sub):
    """First nonzero T-exponent of each row with free jets (D x = h - x^2 + b T^2 z0 if slope_sub, else free)."""
    names = ["b", "h"] + [f"{s}{k}" for s in "xlz" for k in range(9)] + PROF
    Rg = fmpq_mpoly_ctx.get(tuple(names))
    G = dict(zip(names, Rg.gens()))
    zero, one = Rg.constant(0), Rg.constant(1)
    stems = "lz" if slope_sub else "xlz"
    idx = {nm: i for i, nm in enumerate(names)}
    out = {}
    for key in ROWS:
        groups, mrow, mneg = row_info(raw, pol[key])
        L = Lau(mrow + 3 + mneg, zero)

        def D(s):
            res = {}
            for e, c in s.items():
                d0 = -e * c * G["l0"] / 2
                for k in range(8):
                    for st in stems:
                        dc = c.derivative(idx[f"{st}{k}"])
                        if dc:
                            d0 += dc * G[f"{st}{k+1}"]
                if slope_sub:
                    cx = c.derivative(idx["x0"])
                    d0 += cx * (G["h"] - G["x0"] ** 2)
                    if cx:
                        res = L.add(res, {e + 2: cx * G["b"] * G["z0"]})
                res = L.add(res, {e: d0})
            return res
        x, l, z = ({0: G[f"{s}0"]} for s in "xlz")
        val = frenet(L, x, l, z, G["b"], D, one)
        prof = {p: G[p] for p in PROF}
        prof["hF"] = G["h"]
        s = evaluate(L, val, prof, groups, one, mrow + 3)
        assert min(s) >= mrow
        out[key] = (mrow, min(e for e in s if e <= mrow + 3) - mrow)
    return out


def build(R, n_ans, mode):
    jstar = 2 // R

    def deg(stem, j):
        if mode == 'affine':
            return 2 * j + (1 if stem == 'z' else 0)
        if mode == 'log':
            return j // jstar
        return 0
    names = ["b", "v", "y", "z00"] + (["zlin"] if mode == 'affine' else [])
    for j in range(1, n_ans + 1):
        for stem in "xlz":
            names += [f"{stem}{j}_{d}" for d in range(deg(stem, j) + 1)]
    names += PROF
    Rg = fmpq_mpoly_ctx.get(tuple(names))
    G = dict(zip(names, Rg.gens()))
    zero, one = Rg.constant(0), Rg.constant(1)

    def ser(c0, stem):
        s = {0: c0}
        for j in range(1, n_ans + 1):
            s[2 * j] = sum((G[f"{stem}{j}_{d}"] * G["v"] ** d for d in range(deg(stem, j) + 1)), zero)
        return s
    z0 = G["z00"] + (G["zlin"] * G["v"] if mode == 'affine' else zero)
    x, l, z = ser(one, "x"), ser(one * R, "l"), ser(z0, "z")
    if mode == 'log':
        guard = G["b"] * G[f"x{jstar}_1"]
    elif mode == 'affine':
        guard = G["b"] * G["zlin"]
    else:
        guard = G["b"]
    return dict(R=Rg, G=G, zero=zero, one=one, x=x, l=l, z=z, guard=guard, names=names, iv=names.index("v"))


def split(Rg, iv, c):
    out = {}
    for ex, q in c.to_dict().items():
        out.setdefault(ex[iv], {})[ex[:iv] + (0,) + ex[iv + 1:]] = q
    return {d: Rg.from_dict(t) for d, t in out.items()}


def window_equations(raw, pol, faces, R, n, n_ans, mode):
    ctx = build(R, n_ans, mode)
    Rg, G, zero, one, iv = ctx["R"], ctx["G"], ctx["zero"], ctx["one"], ctx["iv"]
    x, l, z = ctx["x"], ctx["l"], ctx["z"]
    b = G["b"]
    prof = {p: G[p] for p in PROF}
    prof["hF"] = one
    eqs = {}
    for key in ROWS:
        groups, mrow, mneg = row_info(raw, pol[key])
        m, k = faces[key]
        assert m == mrow
        top = mrow + k + 2 * n
        L = Lau(top + mneg, zero)

        def E(s):
            return {e: e * c + c.derivative(iv) for e, c in s.items() if (e * c + c.derivative(iv))}
        mhalf = L.scal(l, fmpq(-1, 2))

        def D(s):
            return L.mul(mhalf, E(s))
        val = frenet(L, x, l, z, b, D, one)
        s = evaluate(L, val, prof, groups, one, top)
        assert all(e >= mrow + k for e in s), (key, sorted(s))
        for e in range(mrow + k, top + 1):
            if e in s:
                for d, p in split(Rg, iv, s[e]).items():
                    if p:
                        eqs[key, e - mrow - k, d] = p
    L = Lau(2 * n, zero)

    def E(s):
        return {e: e * c + c.derivative(iv) for e, c in s.items() if (e * c + c.derivative(iv))}
    Dx = L.mul(L.scal(l, fmpq(-1, 2)), E(x))
    slope = L.add(Dx, L.add(L.add({0: one}, L.mul(x, x), -1), L.scal(L.mul({2: one}, z), b)), -1)
    assert 0 not in slope
    for e in range(1, 2 * n + 1):
        if e in slope:
            for d, p in split(Rg, iv, slope[e]).items():
                if p:
                    eqs['slope', e, d] = p
    return ctx, eqs


def pivot_eliminate(Rg, polys, keep):
    """Repeatedly take an equation c*v + r = 0 with c a nonzero rational, v not in keep and absent from r; substitute
    v = -r/c everywhere. Equivalent system (v is determined by the others)."""
    names = Rg.names()
    gens = Rg.gens()
    polys = [p for p in polys if p]
    done = []
    while True:
        best = None
        for k, p in enumerate(polys):
            deg = p.degrees()
            for i, nm in enumerate(names):
                if nm in keep or deg[i] != 1:
                    continue
                c = p.coefficient(p.monoms().index(tuple(1 if j == i else 0 for j in range(len(names)))))\
                    if tuple(1 if j == i else 0 for j in range(len(names))) in p.monoms() else None
                if c is None:
                    continue
                rest = p - c * gens[i]
                if rest.degrees()[i] == 0 and (best is None or len(p) < best[0]):
                    best = (len(p), k, i, c, rest)
        if best is None:
            break
        _, k, i, c, rest = best
        val = -rest / c
        done.append((names[i], len(polys[k])))
        polys.pop(k)
        sub = [gens[j] if j != i else val for j in range(len(names))]
        polys = [q for q in (p.compose(*sub) for p in polys) if q]
    print('pivots', done, flush=True)
    return polys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('R', type=int, choices=(1, 2))
    ap.add_argument('order', type=int)
    ap.add_argument('mode', choices=('log', 'affine', 'const'))
    ap.add_argument('--time', type=int, default=900)
    ap.add_argument('--nolift', action='store_true')
    ap.add_argument('--char', type=int, default=0)
    ap.add_argument('--pivot', action='store_true', help='exact substitution of variables that occur linearly with a '
                    'constant coefficient before Singular (the equations stay an equivalent system)')
    ap.add_argument('--trunc', type=int, default=0, help='also recompute the window with the ansatz extended by 1..k')
    a = ap.parse_args()
    t0 = time.time()
    raw = load_raw()
    pol = polarized(raw)
    f_sub = generic_faces(raw, pol, True)
    f_free = generic_faces(raw, pol, False)
    print('generic faces (nominal, offset), slope substituted:', f_sub, flush=True)
    print('generic faces (nominal, offset), x-jets free      :', f_free, flush=True)
    faces = {k: (f_sub[k][0], min(f_sub[k][1], f_free[k][1])) for k in ROWS}
    ctx, eqs = window_equations(raw, pol, faces, a.R, a.order, a.order, a.mode)
    print('window equations built, %.1f s' % (time.time() - t0), flush=True)
    ref = sorted(str(p) for p in eqs.values())
    for extra in range(1, a.trunc + 1):
        c2, e2 = window_equations(raw, pol, faces, a.R, a.order, a.order + extra, a.mode)
        new = {nm for nm in c2["names"] if re.fullmatch(r'[xlz](\d+)_\d+', nm)
               and int(re.fullmatch(r'[xlz](\d+)_\d+', nm).group(1)) > a.order}
        used = {nm for p in e2.values() for i, nm in enumerate(c2["names"]) if p.degrees()[i] > 0}
        assert not (used & new), sorted(used & new)
        assert sorted(str(p) for p in e2.values()) == ref
        print(f'truncation check: ansatz order {a.order + extra} gives the identical window equations '
              f'(new unknowns {sorted(new)} absent), %.1f s' % (time.time() - t0), flush=True)
        del c2, e2
    Rg = ctx["R"]
    polys = list(eqs.values())
    names = Rg.names()
    if a.pivot:
        polys = pivot_eliminate(Rg, polys, keep={'y', 'b'} | {names[i] for i in range(len(names))
                                                            if ctx["guard"].degrees()[i] > 0})
    used = [names[i] for i in range(len(names)) if any(p.degrees()[i] > 0 for p in polys)]
    guard = ctx["guard"]
    gvars = [names[i] for i in range(len(names)) if guard.degrees()[i] > 0]
    vs = [v for v in used if v != 'y'] + [v for v in gvars if v not in used] + ['y']
    rows_used = sorted({str(k[0]) for k in eqs})
    print(f'R={a.R} order={a.order} mode={a.mode} char={a.char}: {len(polys)} equations from {rows_used}', flush=True)
    print('window offsets per row:', {r: sorted({k[1] for k in eqs if k[0] == r}) for r in rows_used}, flush=True)
    print('variables', vs, 'guard', guard, flush=True)
    body = singular.ring(a.char, vs) + '\n'
    body += 'ideal I=' + ',\n'.join(str(p) for p in polys) + ',\n' + str(guard) + '*y-1;\n'
    body += 'option(redSB); ideal G=std(I);\n'
    body += singular.emit('dim', 'dim(G)') + '\n' + singular.emit('unit', 'reduce(1,G)==0') + '\n'
    if not a.nolift:
        body += ('if(reduce(1,G)==0){ideal one=1; matrix Lf=lift(I,one); matrix pr=matrix(I)*Lf;'
                 + singular.emit('unitlift', 'pr[1,1]==1') + '}\n')
    body += 'int i; for(i=1;i<=size(G) && i<=6;i++){print("BASIS "+string(G[i]));}\n'
    out = singular.run(body, timeout=a.time, max_rss_gb=1.5)
    print(out.summary(), out.values, flush=True)
    if not out.ok:
        print(out.error_lines[:6], getattr(out, 'reason', ''))
        raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith('BASIS'):
            print(line[:300], flush=True)
    if out.value('unit') != '1' or (not a.nolift and out.value('unitlift') != '1'):
        print('NOT the unit ideal (or no verified lift)')
        print('time %.1f s' % (time.time() - t0))
        raise SystemExit(3)
    print('UNIT ideal' + ('' if a.nolift else ', lift I*A = 1 verified'))
    print('time %.1f s' % (time.time() - t0))
    print('EXIT 0')


if __name__ == '__main__':
    main()
