# Last updated 2026-11-19 18:35 by M59
"""pointcert59.py: exact certificate over Q(i) that the (AX0_2)(i) system has no solution at the point
(h, s) = (h0, s0) in Q(i)^2 (default the non-real points of the quintic of C7 with 4 h^2 + 1 = 0: (i/2, -i/3)):
        1 = sum_j c_j(x) F_j(h0, s0, x)        in Q(i)[x],  x = (k3v1, k3v3, k4v2, k4v4, k5v1, k6v2, T2),
F_0..F_44 the equations of the export, F_45 = T2 gM - 1.  By complex conjugation (the F_j have rational coefficients)
the conjugate identity holds at the conjugate point (-i/2, i/3).
Steps: (1) Singular, ring (0, I), minpoly I^2 + 1: J = the F_j at the point; std(J) == 1; T = lift(J, 1); the
cofactors are written to OUT (text, one per line).  (2) Check A (Singular, same session, informational): sum T_j J_j.
(3) Check B (python-flint, independent of Singular's arithmetic): the cofactors are read with I as a variable;
sum_j c_j(I, x) F_j(h0(I), s0(I), x) - 1 is computed in Q[I, x] and must vanish modulo I^2 + 1.
usage: pointcert59.py OUT.txt [--h 1/2*I --s -1/3*I] [--fault]"""
import sys, os, json, re, subprocess, hashlib, time
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq, Ordering

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.join(HERE, 'work', 'm2iq_L10.json')
EXPORT_SHA = '63f35dc7202ed0df13837d4fdf48a924d07c3d35d2a8330355c2e0b01194387d'
UNK = ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2']
out = sys.argv[1]
H0 = sys.argv[sys.argv.index('--h') + 1] if '--h' in sys.argv else '1/2*I'
S0 = sys.argv[sys.argv.index('--s') + 1] if '--s' in sys.argv else '-1/3*I'
raw = open(EXP, 'rb').read()
assert hashlib.sha256(raw).hexdigest() == EXPORT_SHA
E = json.loads(raw)
names = E['names']
ih, is_ = names.index('h'), names.index('s')
ju = [names.index(x) for x in UNK]
rows = E['equations'] + [E['gM']]


def sing_row(d, guard):
    terms = []
    for es, c in d.items():
        e = [int(x) for x in es.split(',')]
        q = Fraction(c)
        mon = ['(%s)^%d' % ('hh', e[ih]) if e[ih] else '', '(%s)^%d' % ('ss', e[is_]) if e[is_] else '']
        mon += ['%s^%d' % (n, e[j]) for n, j in zip(UNK, ju) if e[j]]
        if guard:
            mon.append('T2')
        terms.append('(%d/%d)*%s' % (q.numerator, q.denominator, '*'.join(x for x in mon if x) or '1'))
    s = '+'.join(terms)
    return s + ('-1' if guard else '')


T0 = time.time()
sc = ['ring r = (0, I), (T2, %s), dp;' % ','.join(UNK), 'minpoly = I^2 + 1;', 'option(redSB);',
      'number hh = %s; number ss = %s;' % (H0, S0)]
sc.append('ideal J = ' + ',\n'.join(sing_row(rows[i], i == len(rows) - 1) for i in range(len(rows))) + ';')
sc += ['ideal G = std(J); print("STD " + string(G));',
       'matrix T = lift(J, ideal(1));',
       'poly chk = 0; int j; for (j = 1; j <= ncols(J); j++) { chk = chk + J[j] * T[j, 1]; }',
       'print("CHECK_A " + string(chk));',
       'for (j = 1; j <= nrows(T); j++) { print("COF " + string(j - 1) + " " + string(T[j, 1])); }',
       'print("END"); quit;']
sing = out + '.sing'
open(sing, 'w').write('\n'.join(sc) + '\n')
r = subprocess.run(['Singular', '-q', '--no-warn', sing], capture_output=True, text=True, timeout=3600,
                   stdin=subprocess.DEVNULL)
txt = r.stdout.split('\n')
errs = [l for l in txt if l.lstrip().startswith('?')]
assert not errs, errs[:3]
assert 'END' in txt, txt[-5:]
std = [l for l in txt if l.startswith('STD')][0]
chkA = [l for l in txt if l.startswith('CHECK_A')][0]
cofs = {}
for l in txt:
    if l.startswith('COF '):
        _, j, p = l.split(' ', 2)
        cofs[int(j)] = p
print('point (h, s) = (%s, %s): Singular %.1f s; %s; %s; %d cofactors, %d non-zero' % (
    H0, S0, time.time() - T0, std, chkA, len(cofs), sum(1 for p in cofs.values() if p != '0')), flush=True)
with open(out, 'w') as f:
    f.write('#M59POINTCERT ' + json.dumps(dict(h=H0, s=S0, export_sha256=EXPORT_SHA, vars=['T2'] + UNK,
                                                note='1 = sum_j COF_j * F_j(h, s, x) over Q(I), I^2 = -1')) + '\n')
    for j in sorted(cofs):
        f.write('COF %d %s\n' % (j, cofs[j]))
os.remove(sing)
# ---------------------------------------------------------------- check B: flint over Q[I, x] modulo I^2 + 1
ctx = fmpq_mpoly_ctx.get(['I', 'T2'] + UNK, Ordering.lex)
gens = dict(zip(['I', 'T2'] + UNK, ctx.gens()))


def parse_sing_poly(p):
    """Singular's printed polynomial over Q(I): terms like (1/2*I+3)*k3v1^2*T2, -I*k4v4, 5/7, ... -> fmpq_mpoly"""
    p = p.replace(' ', '')
    # tokenize at top-level + and - (not inside parentheses)
    terms, depth, cur = [], 0, ''
    for ch in p:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if ch in '+-' and depth == 0 and cur:
            terms.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        terms.append(cur)
    acc = ctx.from_dict({})
    for t in terms:
        sign = 1
        if t[0] in '+-':
            sign = -1 if t[0] == '-' else 1
            t = t[1:]
        coef = ctx.from_dict({(0,) * (2 + len(UNK)): fmpq(1)})
        if t.startswith('('):
            depth, k = 0, 0
            for k, ch in enumerate(t):
                depth += (ch == '(') - (ch == ')')
                if depth == 0:
                    break
            coef = parse_sing_poly(t[1:k])
            t = t[k + 1:].lstrip('*')
        factors = [x for x in t.split('*') if x]
        mon = ctx.from_dict({(0,) * (2 + len(UNK)): fmpq(1)})
        for x in factors:
            if '^' in x:
                v, e = x.split('^')
                mon = mon * gens[v] ** int(e)
            elif x in gens:
                mon = mon * gens[x]
            else:
                q = Fraction(x)
                mon = mon * fmpq(q.numerator, q.denominator)
        acc = acc + coef * mon * sign
    return acc


if '--fault' in sys.argv:                          # negative control: perturb the first non-zero cofactor by 1/7
    j0 = min(j for j, p in cofs.items() if p != '0')
    cofs[j0] = '(' + cofs[j0] + ')+1/7'
    print('FAULT injected in cofactor %d' % j0)
I = gens['I']
h0 = parse_sing_poly(H0)
s0 = parse_sing_poly(S0)
total = ctx.from_dict({})
for j, d in enumerate(rows):
    F = ctx.from_dict({})
    for es, c in d.items():
        e = [int(x) for x in es.split(',')]
        q = Fraction(c)
        m = h0 ** e[ih] * s0 ** e[is_] * fmpq(q.numerator, q.denominator)
        for n, jj in zip(UNK, ju):
            if e[jj]:
                m = m * gens[n] ** e[jj]
        if j == len(rows) - 1:
            m = m * gens['T2']
        F = F + m
    if j == len(rows) - 1:
        F = F - 1
    if cofs.get(j, '0') != '0':
        total = total + parse_sing_poly(cofs[j]) * F
total = total - 1
q, rmd = divmod(total, I ** 2 + 1)
print('RESULT (check B, flint over Q[I, x] mod I^2 + 1): %s (remainder %d terms)' % (
    'IDENTITY VERIFIED' if rmd.is_zero() else 'FAILED', len(rmd)))
