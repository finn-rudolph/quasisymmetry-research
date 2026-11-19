"""M43: local multiplicity of the stage-9 chart system at a boundary point (sigma = 0, z) (an isolated orbit of the
B-face zero set): chart nr2 = 1, Phi_j(sigma, S1, S2, N3, I2) = sigma^{d_j} f_j; shift to z; Singular local ordering
ds, vdim(std) = multiplicity of the isolated solution.  p rational, or 's0' symbolic (field Q(s0)) with h0, g0 given.
usage: mult_z.py h,g,s|h,g,sym  zS1,zS2,zN3,zI2"""
import sys, os
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'M42'))
from m42lib import load_sym, specialise, peval
from singrun import run_sing
B = (2, 4, 1, 3, 2)
ps = sys.argv[1].split(',')
z = [Fraction(v) for v in sys.argv[2].split(',')]
sym = load_sym()
symb = ps[2] == 'sym'


def coef_txt(cp):
    """parameter polynomial {(a,b,c): Fraction} -> Singular text; s0 symbolic if symb"""
    h, g = Fraction(ps[0]), Fraction(ps[1])
    if not symb:
        v = peval(cp, (h, g, Fraction(ps[2])))
        return '(%s)' % v if v.denominator == 1 else '(%d/%d)' % (v.numerator, v.denominator), v != 0
    by = {}
    for (a, b, c), v in cp.items():
        by[c] = by.get(c, 0) + v * h ** a * g ** b
    terms = ['(%d/%d)*s0^%d' % (v.numerator, v.denominator, c) for c, v in by.items() if v != 0]
    return '(' + ('+'.join(terms) if terms else '0') + ')', bool(terms)


polys = []
for q in sym:
    # B-degree from the symbolic support (generic)
    m = max(sum(w * e for w, e in zip(B, ee)) for ee in q)
    ts = []
    for e, cp in q.items():
        k = m - sum(w * x for w, x in zip(B, e))
        c, nz = coef_txt(cp)
        if not nz:
            continue
        mono = ['sg^%d' % k] if k else []
        for n, ex, zz in (('(S1+(%s))' % z[0], e[0], 0), ('(S2+(%s))' % z[1], e[1], 0), ('(N3+(%s))' % z[2], e[3], 0), ('(I2+(%s))' % z[4 - 1], e[4], 0)):
            if ex:
                mono.append('%s^%d' % (n, ex))
        ts.append(c + ('*' + '*'.join(mono) if mono else ''))
    polys.append('+'.join(ts))
ring = 'ring r = (0,s0), (sg,S1,S2,N3,I2), ds;' if symb else 'ring r = 0, (sg,S1,S2,N3,I2), ds;'
scr = ring + '\nideal I = %s;\n' % ',\n'.join(polys)
scr += 'print("at origin: " + string(subst(subst(subst(subst(subst(I, sg, 0), S1, 0), S2, 0), N3, 0), I2, 0)));\n'
scr += 'ideal G = std(I);\nprint("LOCAL vdim " + string(vdim(G)) + " dim " + string(dim(G)));\nquit;\n'
out, why, sec, peak = run_sing(scr.replace('(-', '(0-'), timeout=1200, cores='10')
print('p', ps, 'z', [str(v) for v in z], 'killed', why, '%.1fs %dMB' % (sec, peak), ' | '.join(l for l in out.splitlines() if 'LOCAL' in l or 'origin' in l or 'error' in l.lower())[:300])
