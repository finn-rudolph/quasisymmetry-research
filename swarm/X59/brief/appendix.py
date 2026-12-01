"""
Write the appendix of the statement: P1 = kappa^-6 E1, P2 = 6 kappa^-3 exp(-3 i Theta) E2, P3 = E3 (w = 1), as
polynomials in u = kappa^-2, L1..L5 = (log kappa)', ..., (log kappa)^(5), T0..T4 = tau, ..., tau^(4), m and the constants
aF, aG, al0, dFG, dGG, eta, aFF, aFFF; real and imaginary parts separately.  Output: appendix.txt (plain text, one
polynomial per block, Python/sympy syntax).
Run: swarm/sw run X59 swarm/X59/brief/appendix.py
"""
import os
import sys
import pickle
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg  # noqa: E402
from dalg import P  # noqa: E402

G = {k: P(v) for k, v in pickle.load(open(os.path.join(HERE, 'limit_system_log.pkl'), 'rb')).items()}
REN = {'aF': 'aF', 'aG': 'aG', 'al0': 'a0', 'dFG': 'dFG', 'dGG': 'dGG', 'eta': 'eta', 'aFF': 'aFF', 'aFFF': 'aFFF', 'm': 'm'}
for j in range(10):
    REN[f'l{j}'] = f'L{j + 1}'
    REN[f't{j}'] = f'T{j}'


def convert(p, kpow, scale):
    """multiply by scale * kappa^kpow, set w = 1, kappa^(2e) -> u^(-e); returns dict mono -> coef"""
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        a = dd.pop('k', 0) - dd.pop('ki', 0) + kpow
        dd.pop('w', None)
        assert a % 2 == 0 and a <= 0, (a, mono)
        nd = {}
        if a:
            nd['u'] = -a // 2
        for v, e in dd.items():
            nd[REN.get(v, v)] = e
        key = tuple(sorted(nd.items()))
        out[key] = out.get(key, 0) + cf * scale
    return {k: v for k, v in out.items() if v != 0}


def fmt(d):
    order = ['u', 'm', 'aF', 'aG', 'a0', 'dFG', 'dGG', 'eta', 'aFF', 'aFFF'] + [f'L{j}' for j in range(1, 7)] + [f'T{j}' for j in range(6)]
    rank = {v: i for i, v in enumerate(order)}
    terms = []
    for mono, cf in sorted(d.items(), key=lambda kv: (sum(e for v, e in kv[0] if v[0] in 'LT'), [(rank.get(v, 99), -e) for v, e in kv[0]])):
        fac = '*'.join(v if e == 1 else f'{v}**{e}' for v, e in sorted(mono, key=lambda ve: rank.get(ve[0], 99)))
        c = Fr(cf)
        cs = str(abs(c)) if c.denominator == 1 else f'({abs(c)})'
        sgn = '-' if c < 0 else '+'
        if not fac:
            terms.append(f'{sgn} {cs}')
        elif abs(c) == 1:
            terms.append(f'{sgn} {fac}')
        else:
            terms.append(f'{sgn} {cs}*{fac}')
    s = ' '.join(terms)
    if s.startswith('+ '):
        s = s[2:]
    # wrap
    out, line = [], ''
    for tok in s.split(' '):
        if len(line) + len(tok) + 1 > 116:
            out.append(line)
            line = '    ' + tok
        else:
            line = (line + ' ' + tok) if line else tok
    out.append(line)
    return '\n'.join(out)


blocks = []
spec = (('P1', 'E1', -6, 1), ('P2', 'E2', -3, 6), ('P3', 'E3', 0, 1))
for name, src, kp, sc in spec:
    for part, lab in ((0, 'Re'), (1, 'Im')):
        q = G[src].coeff('I', part)
        if q.is_zero():
            continue
        d = convert(q, kp, sc)
        nm = name if src == 'E3' else f'{lab}{name}'
        blocks.append((nm, d))
with open(os.path.join(HERE, 'appendix.txt'), 'w') as f:
    for nm, d in blocks:
        f.write(f'{nm} = {fmt(d)}\n\n')
        print(nm, len(d), 'terms; denominators', sorted(set(Fr(c).denominator for c in d.values())))
pickle.dump({nm: d for nm, d in blocks}, open(os.path.join(HERE, 'appendix.pkl'), 'wb'))
print("wrote appendix.txt")
