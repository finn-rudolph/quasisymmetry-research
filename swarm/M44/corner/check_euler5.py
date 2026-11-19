"""M44 corner: independent check of the ORDER-5 relation R by the Eulerian linearised equations (exact rationals).

At a random rational point (f0..f3, a1, c1, P1) of the order-3 flow:
  (a) random order-5 constants (a2, c2, P2): R(0) != 0;
  (b) (a2, c2, P2) solved from R^(0) = R^(1) = R^(2) = 0 (R = O(z^3)).
Build the displacement series (v0, w1, v2, w3, v4 = -c0/c1, w5 from (ir4)) as power series in z, insert it in the
Eulerian residuals of check_euler.py (force r^4, z r^5, phi r^4; linearised triple product r^6) and report the
z-valuation of each residual.  Expected: (a) valuation 0; (b) valuation >= 1 (the residuals are combinations of R and
R').  Also the order-3 residuals (must vanish identically in both cases)."""
import sympy as sp, pickle, random, sys
src_text = open('check_euler.py').read().split('# substitute the solution')[0]
exec(src_text)
import ord5_num as O
from flint import fmpq, fmpq_series, fmpq_mat, ctx as fctx

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
s2 = sp.sqrt(2)
# symbols of the Eulerian residuals
allsyms = {}
for nm, lst in J.syms.items():
    for k, s_ in enumerate(lst):
        allsyms[s_] = (nm, k)
cons = [P1, P2]
want = {'Fr0': Fr[0], 'Fr2': Fr[2], 'Fz1': Fz[1], 'Fz3': Fz[3], 'Fp0': Fp[0], 'Fp2': Fp[2], 'W2': W1[2], 'W4': W1[4],
        'Fr4': Fr[4], 'Fz5': Fz[5], 'Fp4': Fp[4], 'W6': W1[6]}
order_syms = sorted(set().union(*[sp.expand(e).free_symbols for e in want.values()]), key=str)
print('symbols in the Eulerian residuals:', len(order_syms))
funs = {}
for k_, e in want.items():
    e = sp.together(sp.expand(e))
    n, dnm = sp.fraction(e)
    pn = sp.Poly(sp.expand(n), *order_syms); pd = sp.Poly(sp.expand(dnm), *order_syms)
    l = sp.ilcm(1, 1, *[sp.fraction(c)[1] for c in pn.coeffs()] + [sp.fraction(c)[1] for c in pd.coeffs()])
    funs[k_] = (sp.lambdify(order_syms, sp.expand(n * l), modules=[{}]), sp.lambdify(order_syms, sp.expand(dnm * l), modules=[{}]))
# strain-solution formulas for w3 (ir2) and w5 (ir4)
sub0 = {A0: 1 / s2, C0: -2 / s2}
rep = {}
e = -2 / f
for s_ in J.syms['w1'][:10]:
    rep[s_] = e; e = D(e)
e = 4 / f
for s_ in J.syms['v0'][1:10]:
    rep[s_] = e; e = D(e)
Eq = {k_: sp.expand(sp.expand(val.subs(sub0)).subs(rep)) for k_, val in eqs.items()}
w3s, w5s = J.syms['w3'], J.syms['w5']
w3f = sp.solve(Eq['ir2'], w3s[0])[0]
w5f = sp.solve(Eq['ir4'], w5s[0])[0]
a1s, c1s, a2s, c2s = sp.symbols('a1 c1 a2 c2')
ratm = {A1: a1s / s2, C1: c1s / s2, A2: a2s / s2, C2: c2s / s2}


def lam(e, extra):
    e = sp.together(sp.expand(e.xreplace(ratm)))
    assert not e.has(s2)
    n, dnm = sp.fraction(e)
    sy = sorted(e.free_symbols, key=str)
    return sy, sp.lambdify(sy, n, modules=[{}]), sp.lambdify(sy, dnm, modules=[{}])


W3 = lam(w3f, None); W5 = lam(w5f, None)
N = 16
pt = [fmpq(random.randint(1, 9), random.randint(1, 9)) * random.choice([1, -1]) for _ in range(7)]
pt[0] = abs(pt[0])
print('point (f0,f1,f2,f3,a1,c1,P1) =', [str(x) for x in pt])
M = O.matrix(pt, 2)
A = fmpq_mat([row[1:] for row in M]); bvec = fmpq_mat([[-row[0]] for row in M])
solb = A.solve(bvec)
o5b = [solb[i, 0] for i in range(3)]
o5a = [fmpq(random.randint(1, 9), random.randint(1, 9)) for _ in range(3)]


def run(o5, label):
    fctx.cap = N + 2
    fs_ = O.solve_f(*pt, N)
    fjets = [fs_]
    for k in range(1, 12):
        fjets.append(fjets[-1].derivative())
    zero = fmpq(0)
    consv = [pt[4], pt[5], pt[6]] + list(o5)
    v2 = O.ev('V2', fjets[:9] + [zero] * 6 + consv)
    v2j = [v2]
    for k in range(1, 8):
        v2j.append(v2j[-1].derivative())
    args = fjets[:9] + v2j[:6] + consv
    v4 = -O.ev('c0', args) / O.ev('c1', args)
    v4j = [v4]
    for k in range(1, 6):
        v4j.append(v4j[-1].derivative())
    Rser = v4j[1] - 3 * fjets[1] / fjets[0] * v4 - O.ev('src', args)
    val = {}
    # jets as a dict symbol -> series
    table = {}
    w1 = -2 / fs_
    v0p = 4 / fs_
    v0 = v0p.integral()
    def jets(name, s0, n):
        cur = s0
        for k in range(n):
            table[(name, k)] = cur
            cur = cur.derivative()
    jets('f', fs_, 12); jets('w1', w1, 8); jets('v0', v0, 8); jets('v2', v2, 7); jets('v4', v4, 5)
    num = {'a1': pt[4], 'c1': pt[5], 'a2': o5[0], 'c2': o5[1], 'P1': pt[6], 'P2': o5[2]}

    def evl(L):
        sy, fn, fd = L
        vals = []
        for s_ in sy:
            if s_ in allsyms:
                vals.append(table[allsyms[s_]])
            else:
                vals.append(num[str(s_)])
        return fn(*vals) / fd(*vals)
    w3 = evl(W3); jets('w3', w3, 6)
    w5 = evl(W5); jets('w5', w5, 4)
    numE = {'P1': pt[6], 'P2': o5[2], 'P3': fmpq(5, 7)}
    out = {}
    for k_, (fn, fd) in funs.items():
        vals = []
        for s_ in order_syms:
            if s_ in allsyms:
                vals.append(table[allsyms[s_]])
            else:
                vals.append(numE[str(s_)])
        res = fn(*vals) / fd(*vals)
        cs = [res[i] for i in range(min(res.prec, 6))]
        v = next((i for i, c in enumerate(cs) if c != 0), None)
        out[k_] = ('zero to O(z^%d)' % len(cs)) if v is None else f'valuation {v}'
    rv = next((i for i in range(min(Rser.prec, 8)) if Rser[i] != 0), None)
    print(f'{label}: (a2,c2,P2) = {[str(x) for x in o5]}; valuation of R: {rv}')
    print('   ', out)


run(o5a, '(a) random order-5 constants')
run(o5b, '(b) constants with R = O(z^3)')
