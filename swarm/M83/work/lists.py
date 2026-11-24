# Last updated 2026-11-24 10:22 by M83 (Claude Fable 5.2)
"""M83 (extension): the exceptional values of t for the units of stratum (a) on the line g0 = 6, as irreducible
factors modulo P, and their union. For a unit (chart, theta, k) the exceptional values are the roots of
  (a) the leading coefficients of the Groebner basis G of J_k over Q(t) (Lemma G'; numerators, reduced modulo P),
  (b) the leading coefficients of the block-order family of J_k modulo P (equal leading ideals at t0),
  (c) D(t) of the certificate of (T1) (Lemma C), or the leading coefficients of the family of J_(k+1) (Remark 6),
and the guards t (4t + 3). Sources: files written or printed by trecon.py, tfam.py, t1cert.py.
usage: lists.py P [--load PARTS.json] NAME:K:SRC[,SRC...] [NAME:K:SRC...] [--save PARTS.json] [--at t0,t0,...]
  SRC = q=GT_Q_<name>_k<k>.json | ql=<trecon log> | f=<tfam pickle of J_k> | c=<tfam pickle of J_(k+1)> |
        fl=<log with tfam lines>:<k> | d=<t1cert log>
  (ql, fl, d parse the printed lines; fl takes the tfam line of the chart NAME with "k = <k>"; d takes the D lines of
  the chart NAME). In the parts: (a), (b), (c) as above; a source fl counts as (b/c)."""
import sys, json, pickle, re
from fractions import Fraction
from flint import nmod_poly, fmpz_poly
P = int(sys.argv[1])
def small(v):
    for b in range(1, 300):
        a_ = v * b % P
        if a_ > P // 2: a_ -= P
        if abs(a_) <= 300: return '%d/%d' % (a_, b) if b > 1 else str(a_)
    return str(v)
def unsmall(s_):
    s_ = s_.strip().strip("'")
    num, _, den = s_.partition('/')
    return int(num) * pow(int(den) if den else 1, -1, P) % P
def facs_mod(coeffs):
    """irreducible monic factors modulo P of the polynomial with integer (or mod P) coefficients, constant term first"""
    c = [int(x) % P for x in coeffs]
    while c and c[-1] == 0: c.pop()
    if len(c) <= 1: return set()
    return set(tuple(int(x) for x in f.coeffs()) for f, _ in nmod_poly(c, P).factor()[1])
def from_qjson(path):
    G = json.load(open(path)); out = set(); bits = 0
    for m, terms in G['G']:
        lc = {}
        for e, num, den in terms:
            if list(e[:-1]) == list(m): lc[e[-1]] = Fraction(int(num), int(den))
        assert lc, 'no leading term'
        L = 1
        for v in lc.values(): L = L * v.denominator // __import__('math').gcd(L, v.denominator)
        co = [int(lc.get(i, 0) * L) for i in range(max(lc) + 1)]
        assert L % P, 'P divides a denominator of G'
        out |= facs_mod(co); bits = max(bits, max(abs(x).bit_length() for x in co))
    return out
def from_qlog(path):
    from sympy import sympify, Poly, symbols
    t = symbols('t'); out = set(); on = False
    for l in open(path):
        if l.startswith('irreducible factors over Q'): on = True; continue
        if l.startswith('leading monomials of G'): on = False
        if on and l.startswith('   '):
            ex = l.strip().split(' ; root')[0]
            co = [int(x) for x in Poly(sympify(ex), t).all_coeffs()][::-1]
            out |= facs_mod(co)
    return out
def from_pickle(path):
    B = pickle.load(open(path, 'rb')); assert B['P'] == P
    return set((int(-r) % P, 1) for r in B['roots']) | set(tuple(int(x) for x in f) for f in B['nonlin'])
def from_famlog(path, name, k):
    out = set(); on = False; found = False
    for l in open(path):
        m = re.match(r'p = (\d+), line g6, toric chart (\S+), theta = [^,]*, k = (\d+): .*roots of the leading coefficients: \[(.*?)\]', l)
        if m:
            on = (int(m.group(1)) == P and m.group(2) == name and int(m.group(3)) == k)
            if on:
                found = True
                for r in [x for x in m.group(4).split(',') if x.strip()]: out.add((int(-unsmall(r)) % P, 1))
            continue
        m = re.match(r'\s+non-linear factor of a leading coefficient .*: \[(.*)\]', l)
        if m and on: out.add(tuple(int(x) for x in m.group(1).split(',')))
        elif not l.startswith('   variable order') and not m: on = on and l.startswith('   ')
    assert found, 'no tfam line for %s k = %d in %s' % (name, k, path)
    return out
def from_dlog(path, name=None):
    out = set(); n = 0; cur = None
    for l in open(path):
        m = re.match(r'p = \d+, line g6, chart (\S+?),', l)
        if m: cur = m.group(1)
        m = re.match(r'\s+D = (\S+)', l)
        if m and (name is None or cur == name):
            co = {}
            for term in m.group(1).split('+'):
                c, e = term.split('*t^'); co[int(e)] = int(c)
            out |= facs_mod([co.get(i, 0) for i in range(max(co) + 1)]); n += 1
    assert n, 'no D line in %s' % path
    return out
def show(fs):
    lin = sorted(small((-f[0] * pow(f[1], -1, P)) % P) for f in fs if len(f) == 2)
    non = sorted((len(f) - 1, f) for f in fs if len(f) > 2)
    return 'roots %s%s' % (lin, ('; irreducible factors of degree %s' % [d for d, _ in non]) if non else '')
guards = {(0, 1), ((3 * pow(4, -1, P)) % P, 1)}
units = {}; at = []; store = {}; save = None
args = sys.argv[2:]
if '--at' in args:
    i = args.index('--at'); at = args[i + 1].split(','); args = args[:i] + args[i + 2:]
if '--save' in args:
    i = args.index('--save'); save = args[i + 1]; args = args[:i] + args[i + 2:]
if '--load' in args:          # the parts stored by an earlier call (--save); new sources of the same unit are added to them
    i = args.index('--load'); store = json.load(open(args[i + 1])); args = args[:i] + args[i + 2:]
    assert store.pop('P') == P
todo = [a.split(':', 2) for a in args] + [[key.split(':')[0], key.split(':')[1], ''] for key in store if not any(a.startswith(key + ':') for a in args)]
for name, k, srcs in todo:
    k = int(k); parts = {kk: set(tuple(f) for f in v) for kk, v in store.get('%s:%d' % (name, k), {}).items()}
    for src in [x for x in srcs.split(',') if x]:
        kind, _, path = src.partition('=')
        if kind == 'q': fs = from_qjson(path)
        elif kind == 'ql': fs = from_qlog(path)
        elif kind in ('f', 'c'): fs = from_pickle(path)
        elif kind == 'fl':
            pth, _, kk = path.rpartition(':'); fs = from_famlog(pth, name, int(kk))
        elif kind == 'd': fs = from_dlog(path, name)
        else: raise SystemExit('unknown source ' + src)
        parts.setdefault({'q': '(a)', 'ql': '(a)', 'f': '(b)', 'c': '(c)', 'fl': '(b/c)', 'd': '(c)'}[kind], set()).update(fs)
    allf = set().union(*parts.values()) - guards
    units[(name, k)] = allf; store['%s:%d' % (name, k)] = {kk: sorted(list(f) for f in v) for kk, v in parts.items()}
    print('unit %s, k = %d: %d exceptional factors besides the guards: %s' % (name, k, len(allf), show(allf)))
    for key in sorted(parts): print('     %s %s' % (key, show(parts[key] - guards)))
    for f in sorted((f for f in allf if len(f) > 2), key=lambda f: (len(f), f)): print('     factor of degree %d: %s' % (len(f) - 1, list(f)))
U = set().union(*units.values()) if units else set()
print('UNION over %d units: %d irreducible factors modulo %d, %d values in the algebraic closure (the guards 0, -3/4 not counted): %s' %
      (len(units), len(U), P, sum(len(f) - 1 for f in U), show(U)))
for f in sorted((f for f in U if len(f) > 2), key=lambda f: (len(f), f)): print('   factor of degree %d (coefficients modulo P, constant term first): %s' % (len(f) - 1, list(f)))
for a in at:
    v = unsmall(a)
    hit = [n for (n, k), fs in units.items() if any(sum(c * pow(v, i, P) for i, c in enumerate(f)) % P == 0 for f in fs)]
    print('   t0 = %s: %s' % (a, ('exceptional for ' + ', '.join(hit)) if hit else ('not exceptional' if v not in (0, (-3 * pow(4, -1, P)) % P) else 'a guard')))
if save:
    json.dump(dict(store, P=P), open(save, 'w'), indent=0)
    print('parts saved in %s' % save)
