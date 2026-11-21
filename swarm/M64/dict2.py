"""M64: the row rule of the dictionary, and the K and X0 directions (exact over Q, (h0, g0, s0) symbolic).

Row rule (hand derivation in NOTES.md / result.md): for a direction whose jet-side stage-w column is the polynomial
Phi(x,y,z) (degree w-4; M40 frame, z = axis), let E (degree w-3) solve  Delta E = d_z Phi  with
  (a) E = 0 at the labels of the c-jet pivot rows (below), (b) E(x, 0, 0) = 0 (the dictionary matches u on the line).
Then, in M31's labels (M31's (x,y,z) = M40's (x,z,-y)):
  T[i,j,k] = (-1)^k (j+1) W0 [x^i y^k z^(j+1)] E,      D[i,j,k] = (-1)^k 2 W0 (k+1) [x^i y^(k+1) z^j] E,     W0 = 2 g0.
The harmonic freedom of E (dimension = #c-jets + 1 at every stage) is fixed by (a), (b).
Checks:
 (K) nr_(w-3) = -K - (n+1)(h+s)(d/dni - d/da) + (h+s) sig_n d/ds_(n-1), n = w-3, sig_n = C(n-1,2) - 1 + n(n+1)/2:
     w = 10: all 18 rows, with M63's K column (c = 1: (-1344 q + alpha) Re z^5 - 2688 h(h+2s) x^5 + 13440 h(h+2s) x y^4,
     c = 2: 1680 h Im z^4; q = 2 nr2);  w = 7..9: the T[.,0,.] and D[.,1,.] rows with the c = 2 pivot 8 h (w-3)(w-4)(w-5) Im z^(w-6).
 (X) X0 = (w-3) [ (w-4) s d/ds_(w-5) - 2h d/da_(w-4) - s d/dni_(w-4) ] on the rows T[.,1,.] and D[.,2,.]:
     E_2 from the c = 3 pivot (8/3) h s f_xxxy, f = Im z^(w-3)   (M63: CLAIM at two primes; here exact over Q).
usage (repository root): swarm/sw run M64 swarm/M64/dict2.py [L=10]
"""
import sys, os, time, re
from fractions import Fraction
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m64lib import QEngRaw, lshow, ladd, lscale, lmul

L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
NM = ('h', 'g', 's', 'nr2')
t0 = time.time()
E = QEngRaw(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
print('export built (%.1fs)' % (time.time() - t0), flush=True)

ONE = {(0, 0, 0, 0): Fraction(1)}
Hh, Gg, Ss, Q2 = {(1, 0, 0, 0): Fraction(1)}, {(0, 1, 0, 0): Fraction(1)}, {(0, 0, 1, 0): Fraction(1)}, {(0, 0, 0, 1): Fraction(2)}
W0 = lscale(Gg, 2)


def L4(d):
    """laurent dict with 3 exponents -> 4 exponents"""
    return {(k + (0,))[:4] if len(k) == 3 else k: v for k, v in (d or {}).items()}


# ---- polynomials in (x, y, z) with laurent coefficients: {(a,b,c): laurent}
def padd(p, q, cq=1):
    out = {k: dict(v) for k, v in p.items()}
    for k, v in q.items():
        out[k] = ladd(out.get(k, {}), v, cq)
    return {k: v for k, v in out.items() if v}


def pder(p, ax):
    out = {}
    for k, v in p.items():
        if k[ax]:
            kk = list(k); e = kk[ax]; kk[ax] -= 1
            out[tuple(kk)] = lscale(v, e)
    return out


def plap(p):
    out = {}
    for ax in range(3):
        out = padd(out, pder(pder(p, ax), ax))
    return out


def lap2(p):
    return padd(pder(pder(p, 0), 0), pder(pder(p, 1), 1))


def inv_lap2(p):
    """particular solution of Delta_2 q = p for p in (x, y) (per z-power), every term of q has y-exponent >= 2"""
    out = {}
    todo = {k: dict(v) for k, v in p.items()}
    while todo:
        (a, b, c), v = todo.popitem()
        f = Fraction(1, (b + 2) * (b + 1))
        key = (a, b + 2, c)
        out[key] = ladd(out.get(key, {}), v, f)
        if a >= 2:
            k2 = (a - 2, b + 2, c)
            todo[k2] = ladd(todo.get(k2, {}), v, -f * a * (a - 1))
            if not todo[k2]:
                del todo[k2]
    return {k: v for k, v in out.items() if v}


def particular(phi, w):
    """E_part with Delta E = d_z phi (degree w-3), built from the top z-power down"""
    rhs = pder(phi, 2)
    Ej = {}
    top = w - 3
    for j in range(top, -1, -1):
        r = {k: v for k, v in rhs.items() if k[2] == j}
        if j + 2 in Ej:
            # subtract (j+2)(j+1) E_(j+2) (as a polynomial with z-exponent j)
            sub = {(a, b, j): lscale(v, (j + 2) * (j + 1)) for (a, b, c), v in Ej[j + 2].items()}
            r = padd(r, sub, -1)
        Ej[j] = inv_lap2(r)
    out = {}
    for j in Ej:
        out = padd(out, Ej[j])
    return out


def harmonic_basis(d):
    """harmonic polynomials of degree d, even under (y,z) -> -(y,z), rational coefficients: list of {(a,b,c): Fraction}"""
    basis = []
    seeds = [(d - b, b, 0) for b in range(0, d + 1, 2)] + [(d - 1 - b, b, 1) for b in range(1, d, 2)]
    for sd in seeds:
        h = {sd: Fraction(1)}
        cur = {sd: Fraction(1)}
        j = sd[2]
        while True:
            # next: z^(j+2) part = -Delta_2(cur)/((j+2)(j+1))
            nxt = {}
            for (a, b, c), v in cur.items():
                if a >= 2:
                    nxt[(a - 2, b, c + 2)] = nxt.get((a - 2, b, c + 2), 0) - v * a * (a - 1) / ((j + 2) * (j + 1))
                if b >= 2:
                    nxt[(a, b - 2, c + 2)] = nxt.get((a, b - 2, c + 2), 0) - v * b * (b - 1) / ((j + 2) * (j + 1))
            nxt = {k: v for k, v in nxt.items() if v}
            if not nxt:
                break
            h.update(nxt)
            cur = nxt
            j += 2
        basis.append(h)
    return basis


def rowkey(lab):
    m = re.match(r'([TD])\[(\d+),(\d+),(\d+)\]', lab)
    return m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))


def functional(lab):
    """label -> (monomial (a,b,c) of E, rational factor) so that row value = factor * W0 * [mono] E"""
    kind, i, j, k = rowkey(lab)
    sg = Fraction(-1) ** k
    if kind == 'T':
        return (i, k, j + 1), sg * (j + 1)
    return (i, k + 1, j), sg * 2 * (k + 1)


def solve_E(phi, w, only=None):
    """E = particular + harmonic with the pivot-label and Dirichlet conditions; returns E.
    only: None, or a parity 0/1: use only the harmonic seeds with z-exponent parity `only` and the conditions on
    monomials of E with that z-parity (the two parities decouple)."""
    d = w - 3
    Ep = particular(phi, w)
    basis = harmonic_basis(d)
    conds = [functional(lab)[0] for u, lab, cf in E.cpiv[w]] + [(d, 0, 0)]
    if only is not None:
        basis = [b for b in basis if min(k[2] for k in b) % 2 == only]
        conds = [m for m in conds if m[2] % 2 == only]
    nb = len(basis)
    assert len(conds) == nb, (len(conds), nb)
    M = [[b.get(m, Fraction(0)) for b in basis] for m in conds]
    rhs = [lscale(Ep.get(m, {}), -1) for m in conds]
    # Gaussian elimination over Q with laurent right-hand sides
    for c in range(nb):
        p = next(r for r in range(c, nb) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]; rhs[c], rhs[p] = rhs[p], rhs[c]
        pv = M[c][c]
        M[c] = [v / pv for v in M[c]]; rhs[c] = lscale(rhs[c], 1 / pv)
        for r in range(nb):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
                rhs[r] = ladd(rhs[r], rhs[c], -f)
    out = Ep
    for t, b in zip(rhs, basis):
        out = padd(out, {m: lscale(t, v) for m, v in b.items()})
    return out


def predict(Efull, lab):
    m, f = functional(lab)
    return lmul(W0, lscale(Efull.get(m, {}), f))


def col(w, v, extra=('nr2',)):
    """un-normalised column of unknown v on the raw rows of stage w: {label: laurent4 or None (jet-dependent)}"""
    out = {}
    for lab, f in E.rawrows[w].items():
        if v not in E.ix or f.degrees()[E.ix[v]] == 0:
            out[lab] = {}
            continue
        if f.degrees()[E.ix[v]] > 1:
            out[lab] = None
            continue
        la = E.laurent(E.canon(E.coef(f, v)), extra=extra)
        out[lab] = la
    return out


def re_im(n):
    R, I = {}, {}
    for l in range(n + 1):
        cf = comb(n, l) * (1 if l % 4 in (0, 1) else -1)
        (R if l % 2 == 0 else I)[(n - l, l)] = Fraction(cf)
    return R, I


def poly2(d2, coef, c):
    """{(a,b): Fraction} times laurent coef, as z^c part"""
    return {(a, b, c): lscale(coef, v) for (a, b), v in d2.items()}


allok = True
# ------------------------------------------------------------------ (K)
print('\n(K) the nr_(w-3) column against -K + stream compensation')
for w in range(7, L + 1):
    n = w - 3
    sig = comb(n - 1, 2) - 1 + n * (n + 1) // 2
    hs = ladd(Hh, Ss)
    cnr, cni, ca, cs = col(w, 'nr%d' % n), col(w, 'ni%d' % n), col(w, 'a%dv' % n), col(w, 's%dv' % (n - 1))
    # jet-side K column: c = 2 pivot for every w; c = 1 part only for w = 10 (M63 result.md Sec. 4)
    _, I = re_im(w - 6)
    phi = poly2(I, lscale(Hh, 8 * (w - 3) * (w - 4) * (w - 5)), 2)
    full = (w == 10)
    if full:
        R5, _ = re_im(5)
        alpha = {(2, 0, 0, 0): Fraction(1344), (1, 1, 0, 0): Fraction(-504), (1, 0, 1, 0): Fraction(-6720),
                 (0, 1, 1, 0): Fraction(1344), (0, 0, 2, 0): Fraction(2688), (0, 0, 0, 0): Fraction(-168)}
        c1 = ladd(lscale(Q2, -1344), alpha)
        hh2s = lmul(Hh, ladd(Hh, lscale(Ss, 2)))
        phi = padd(phi, poly2(R5, c1, 1))
        phi = padd(phi, {(5, 0, 1): lscale(hh2s, -2688), (1, 4, 1): lscale(hh2s, 13440)})
    Ek = solve_E(phi, w) if full else solve_E(phi, w, only=1)
    nrows = nok = 0
    for lab in sorted(E.rawrows[w]):
        kind, i, j, k = rowkey(lab)
        if not full and not ((kind == 'T' and j == 0) or (kind == 'D' and j == 1)):
            continue
        if cnr[lab] is None:
            print('   %s: nr column of degree > 1' % lab); allok = False; continue
        pk = predict(Ek, lab)
        comp = ladd(lmul(hs, ladd(L4(cni[lab]), L4(ca[lab]), -1)), {}, 1)
        pred = ladd(lscale(pk, -1), lscale(comp, -(n + 1)))
        pred = ladd(pred, lmul(lscale(hs, sig), L4(cs[lab])))
        nrows += 1
        if pred == L4(cnr[lab]):
            nok += 1
        else:
            allok = False
            print('   MISMATCH %s: got %s | predicted %s' % (lab, lshow(L4(cnr[lab]), NM), lshow(pred, NM)))
    print('   stage %d (%s): %d of %d rows agree' % (w, 'all rows, full K column' if full else 'c = 2 rows only', nok, nrows))

# ------------------------------------------------------------------ (X)
print('\n(X) X0 = (w-3)[(w-4) s d/ds_(w-5) - 2h d/da_(w-4) - s d/dni_(w-4)] on the rows T[.,1,.], D[.,2,.]')
for w in range(7, L + 1):
    cs5, ca6, cni6 = col(w, 's%dv' % (w - 5)), col(w, 'a%dv' % (w - 4)), col(w, 'ni%d' % (w - 4))
    R, _ = re_im(w - 7)
    k3 = Fraction(8, 3) * (w - 3) * (w - 4) * (w - 5) * (w - 6)
    phi = poly2(R, lscale(lmul(Hh, Ss), k3), 3)
    Ex = solve_E(phi, w, only=0)
    nrows = nok = 0
    for lab in sorted(E.rawrows[w]):
        kind, i, j, k = rowkey(lab)
        if not ((kind == 'T' and j == 1) or (kind == 'D' and j == 2)):
            continue
        if cs5[lab] is None or ca6[lab] is None or cni6[lab] is None:
            print('   %s: a column is jet-dependent or of degree > 1: s %s, a %s, ni %s' % (
                lab, cs5[lab] is None, ca6[lab] is None, cni6[lab] is None)); allok = False; continue
        got = ladd(lmul(lscale(Ss, w - 4), L4(cs5[lab])), ladd(lmul(lscale(Hh, 2), L4(ca6[lab])), lmul(Ss, L4(cni6[lab]))), -1)
        got = lscale(got, w - 3)
        pred = predict(Ex, lab)
        nrows += 1
        if got == pred:
            nok += 1
        else:
            allok = False
        print('   stage %d %-9s s: %-36s a: %-18s ni: %-22s X0: %-22s predicted %-22s %s' % (
            w, lab, lshow(L4(cs5[lab]), NM), lshow(L4(ca6[lab]), NM), lshow(L4(cni6[lab]), NM), lshow(got, NM),
            lshow(pred, NM), 'OK' if got == pred else 'MISMATCH'))
    print('   stage %d: %d of %d rows agree' % (w, nok, nrows))
print('\nALL (K), (X): %s   (%.1fs)' % (allok, time.time() - t0))
