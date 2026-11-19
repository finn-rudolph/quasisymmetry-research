"""M50: exact comparison of e50's SYMBOLIC conditions (runs/line_sym.json.out from `e50line.py sym`) with qexp's symbolic
export (swarm/M31/runs/i3_L10.json), stage by stage: which e50 rows are proportional over Q(h0, g0, s0) to a qexp row.
(Rows may legitimately differ by elements of I_{w-1} and by g0 factors; proportionality is the strongest exact match.)
usage: cmp_raw_sym.py
"""
import sys, os, json
from fractions import Fraction
import flint
from flint import Ordering

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PARS = ['h0', 'g0', 's0']


def load(path, key_names, key_conds):
    d = json.load(open(path))
    return d


def split(poly, names):
    """{jet monomial (tuple over non-parameter names): {par exps: Fraction}}"""
    ip = [names.index(p) for p in PARS]
    ij = [i for i in range(len(names)) if i not in ip]
    out = {}
    for ek, cs in poly.items():
        ex = [int(e) for e in ek.split(',')]
        jm = tuple((names[i], ex[i]) for i in ij if ex[i])
        pm = tuple(ex[i] for i in ip)
        out.setdefault(jm, {})[pm] = Fraction(cs)
    return out


def main():
    pctx = flint.fmpq_mpoly_ctx.get(PARS, ordering=Ordering.degrevlex)
    E = json.load(open(os.path.join(HERE, 'runs', 'line_sym.json.out')))
    Q = json.load(open(os.path.join(ROOT, 'swarm', 'M31', 'runs', 'i3_L10.json')))

    def conv(dct):
        return {jm: pctx.from_dict({pm: flint.fmpq(c.numerator, c.denominator) for pm, c in v.items()})
                for jm, v in dct.items()}
    Erows = [(st, lab, conv(split(p, E['names']))) for lab, st, p in zip(E['labels'], E['stages'], E['polys'])]
    Qrows = [(st, lab, conv(split(p, Q['names']))) for st, lab, p in Q['conds']]

    def prop(F, G):
        if set(F) != set(G):
            return False
        m0 = next(iter(F))
        return all(F[m] * G[m0] == G[m] * F[m0] for m in F)
    tot = 0
    for w in range(5, 11):
        es = [r for r in Erows if r[0] == w]
        qs = [r for r in Qrows if r[0] == w]
        hits = []
        for st, lab, F in es:
            m = [ql for qs_, ql, G in qs if prop(F, G)]
            hits.append((lab, m))
        n = sum(1 for lab, m in hits if m)
        tot += n
        print('stage %d: %d e50 rows, %d qexp rows; e50 rows proportional over Q(h0,g0,s0) to a qexp row: %d  %s' % (
            w, len(es), len(qs), n, [(l, m) for l, m in hits if m][:6]), flush=True)
    print('TOTAL proportional rows: %d of %d' % (tot, len(Erows)))


if __name__ == '__main__':
    main()
